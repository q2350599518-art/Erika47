"""Recheck the actual occlusion, hull silhouettes and wing join, at 60 Hz.
    python -B src/sky_verify.py
No cached stills or metadata are required. Uses a small off-screen framebuffer.
"""
import itertools,json,math
import numpy as np
import skyward as sk

def intervals(seq):
    result=[]
    for _,group in itertools.groupby(enumerate(seq),lambda p:p[1]-p[0]):
        g=[p[1] for p in group]
        result.append([g[0],g[-1]])
    return result

def build(d):
    mesh={}
    for jet in sk.NOSES:
        d.begin(0)
        sk.body(d,jet)
        q=d.data(('model',('sky_airframe',jet)))
        a=np.unique(q[:,:3],axis=0)
        mesh[jet]=np.column_stack((a,np.ones(len(a))))
    return mesh

def project(d,mesh,plane,points=False):
    jet,p,m=plane
    eye=(d.vp@sk.mat(p,m))
    v=mesh[jet]@eye.T
    v=v[v[:,3]>.022]
    if not len(v):return np.array([-1e4,-1e4,-1e4,-1e4])
    xy=v[:,:2]/v[:,3:4]*(960,-540)+(960,540)
    return xy if points else np.r_[xy.min(axis=0),xy.max(axis=0)]

def safe(bounds):
    return min(min(x,y,1920-X,1080-Y) for x,y,X,Y in bounds)

def silhouette_gap(d,mesh,planes):
    # Project onto 24 unit axes. Any positive gap is a guaranteed lower
    # bound on the distance between the two aircraft (not their trails).
    a=np.arange(24)*math.pi/24
    spans=[]
    for p in planes:
        xy=project(d,mesh,p,True)
        bands=[xy[:,0]*c+xy[:,1]*s for c,s in zip(np.cos(a),np.sin(a))]
        spans.append((np.array([q.min() for q in bands]),np.array([q.max() for q in bands])))
    return min(np.maximum(a-bb,b-aa).max() for (a,aa),(b,bb) in itertools.combinations(spans,2))

def geometry(d,mesh):
    wide=[];pair=[];aligned=[];aligned_jets=[];margin=[];past=[]
    world_noses=[]
    for i in range(90,1560):
        t=i/60
        marks,planes=sk.arrange(t)
        sk.camera_for(d,t,marks)
        assert np.all(np.isfinite(d.vp))
        boxes=[project(d,mesh,p) for p in planes]
        assert all(np.isfinite(box).all() for box in boxes)
        if 4.9<=t<sk.INSIDE:
            assert [a[0] for a in planes]==['f22']+['j10']*8
            edge=safe(boxes)
            spacing=silhouette_gap(d,mesh,planes)
            if edge>0 and spacing>0:wide.append(i)
            pair.append((edge,spacing,i))
        if sk.PARALLEL<=t<=sk.BREAK:
            dx=boxes[1][2]-boxes[0][2]
            aligned.append(dx)
            positions=[p[0]+sk.NOSES[jet] for jet,p,m in planes]
            world_noses.append(abs(positions[1]-positions[0]))
            if abs(dx)<.5 and world_noses[-1]<1e-6:aligned_jets.append(i)
        if 22.329<=t<24.655:
            dx=boxes[1][2]-boxes[0][2]
            margin.append((safe(boxes),i,dx))
            if boxes[1][0]>boxes[0][2]:past.append(i)
    return dict(
        wide_clear=intervals(wide),
        wide_margin_px=round(float(min(t[0] for t in pair)),3),
        wide_silhouette_separation_min_px=round(float(min(t[1] for t in pair)),3),
        parallel_world_gap=max(world_noses),
        aligned=intervals(aligned_jets),
        nose_difference_px=round(float(max(map(abs,aligned))),4),
        pass_margin_px=round(float(min(margin)[0]),3),
        pass_start_dx_px=round(float(margin[0][2]),3),
        pass_end_dx_px=round(float(margin[-1][2]),3),
        pass_ahead=intervals(past))

def masks(d):
    # Reserve nine inks absent in the clouds for instance IDs. Occluders keep
    # exactly their original locations and depth test. Exclude all exhausts.
    codes=[sk.FIRE,sk.A,sk.R,sk.MELT,sk.WINE,sk.BLEED,sk.SOOT,sk.WHITE,sk.CNSTAR]
    palette=np.zeros_like(sk.palette)
    palette[codes,0]=np.arange(1,10)/255.
    d.s['colors'].write(palette.tobytes())
    wide=[];areas=[]
    bits={j:[] for j in range(8)}
    new_visible=[];cloud_empty=[]
    for f in itertools.chain(range(294,417),range(612,961)):
        t=f/60;d.begin(t)
        marks,planes=sk.arrange(t)
        cam=sk.camera_for(d,t,marks)
        sk.sky(d,t,cam,marks)
        sk.passing(d,t,cam)
        if sk.ENTER<=t<16.32:sk.ledge(d,t)
        d.sky(sk.SOOT)
        for i,(jet,p,m) in enumerate(planes):
            key=('model',('id',jet,i))
            if key not in d.models:
                vertices=d.data(('model',('sky_airframe',jet))).copy()
                vertices[:,6:9]=codes[i]
                d.models[key]=(vertices,[])
            d.add(key,sk.mat(p,m),sk.K)
        d.render()
        raw=d.frame.read(components=1,alignment=1)
        counts=np.bincount(np.frombuffer(raw,dtype='u1'),minlength=10)
        assert len(counts)==10,(f,np.flatnonzero(counts))
        if f<417:
            if np.all(counts[1:10]>0):wide.append(f)
            areas.append(min(counts[1:10]))
        else:
            if not np.any(counts[1:]):cloud_empty.append(f)
            for i,(jet,p,m) in enumerate(planes):
                if counts[i+1]==0:continue
                if jet=='j10':bits[i].append(f)
                if jet=='j20':new_visible.append(f)

    d.s['colors'].write(sk.palette.tobytes())
    return dict(mask_width=d.w,all_nine=intervals(wide),min_aircraft_area_px=int(min(areas)),
        last_in_cloud=[intervals(x) for x in bits.values()],
        cloud_only=intervals(cloud_empty),j20=intervals(new_visible))

def join(d):
    f=1559
    d.begin(f/60)
    sk.scene(d,f/60)
    d.render()
    pix=np.frombuffer(d.frame.read(components=3,alignment=1),'u1').reshape((d.h,d.w,3))[::-1]
    line=[]
    for j in [0,d.w//2,d.w-1]:
        red=pix[:,j,0].astype(float)
        frac=(red-red.min())/max(1.,red.max()-red.min())
        # Integrate partial coverage of the two antialiased edge pixels.
        y=np.average(np.arange(d.h)+.5,weights=frac)*1080/d.h
        line.append([round(float(y),2),
                     round(float(frac.sum()*1080/d.h*math.cos(math.atan2(376,1920))),2)])
    return dict(seam_y_and_width=line)

def formation_motion(d,visible):
    """Subpixel probes before grain and motion blur, bounded by the depth pass."""
    wing_y=.112-.042*(4.996-.78)
    throat=sk.THROATS['j10'][0]
    anchors=np.array([(8.52,-.126,0.),(-4.451,wing_y,4.996),
                      (-4.451,wing_y,-4.996),throat,(throat[0]-1.813,*throat[1:])])
    names=['nose','wing_near','wing_far','throat','plume_tip']
    last=np.array([runs[-1][-1] for runs in visible])
    first=round(sk.ENTER*60)
    times=np.arange(first,last.max()+1)
    imgs=[]
    station_error=0.
    # Test even the parts of the continuous track that are outside the frame.
    for f in range(round(sk.SINGLE*60),last.max()+1):
        for phase in (0.,.37):
            t=(f+phase)/60
            pack=sk.flight_path(t)
            centres=np.array([p for _,p,m in pack])
            drift=centres-centres[0]-(sk.STATIONS-sk.STATIONS[0])
            station_error=max(station_error,float(np.abs(drift).max()))
            assert all(np.array_equal(m,pack[0][2]) for _,_,m in pack)
        if f<first:continue
        t=f/60
        marks,pack=sk.arrange(t)
        sk.camera_for(d,t,marks)
        xyz=np.stack([anchors@m.T+p for _,p,m in pack])
        clip=xyz@d.vp[:,:3].T+d.vp[:,3]
        assert np.all(clip[:,:,3]>0)
        imgs.append(clip[:,:,:2]/clip[:,:,3:4]*(960,-540)+(960,540))
    xy=np.stack(imgs)
    valid=times[:,None]<=last
    vx=np.diff(xy,axis=0)[valid[1:]][:,:,0]
    jerk=np.linalg.norm(np.diff(xy,n=3,axis=0)[valid[3:]],axis=-1)
    assert station_error<1e-9 and vx.min()>0 and jerk.max()<.05
    return dict(first_frame=first,last_frame=int(times[-1]),probe_count=int(valid.sum()*len(names)),
                max_relative_drift=station_error,min_forward_px_per_frame=round(float(vx.min()),6),
                max_third_difference_px_per_frame3={k:round(float(v),6)
                                                    for k,v in zip(names,jerk.max(axis=0))})

def inspect():
    d=sk.Forge(480,0)
    mesh=build(d)
    report=dict(local_fps=60)
    report.update(geometry(d,mesh))
    report.update(masks(d))
    report.update(join(sk.Forge(960,4)))
    assert report['all_nine']==report['wide_clear']==[[294,416]]
    assert report['wide_silhouette_separation_min_px']>0
    assert report['parallel_world_gap']<1e-6
    assert report['aligned'][0][1]-report['aligned'][0][0]>=120
    assert len(report['cloud_only'])==1
    a,b=report['cloud_only'][0]
    assert 90<=b-a+1<=120
    assert all(len(run)==1 for run in report['last_in_cloud'])
    assert len(set(run[0][1] for run in report['last_in_cloud']))==8
    report['formation_motion']=formation_motion(d,report['last_in_cloud'])
    assert len(report['pass_ahead'])>0
    for (y,width),target in zip(report['seam_y_and_width'],[728,540,352]):
        assert abs(y-target)<1.5 and abs(width-26)<1.5
    return report

if __name__=='__main__':
    print(json.dumps(inspect(),ensure_ascii=False,indent=2))
