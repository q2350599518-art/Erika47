"""Rebuild only the two new articulated dies, using the existing vector compiler.

Run python src/lab/twin_dies.py from the project directory if changing an SVG.
The projection uses the saved triangles and does not import the build dependencies.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import json, hashlib
import numpy as np
import shapely as sh
if __package__:
    from .mech_forge import B, OUT, normsvg, bakedsolid, largest
else:
    from mech_forge import B, OUT, normsvg, bakedsolid, largest

RAW=B/'brand'/'source'
SVG=B/'brand'/'svg'

def sheets():
    hy=RAW/'tencent_hy.svg'
    (SVG/'hy_assembly.svg').write_bytes(hy.read_bytes())
    picture=ET.parse(RAW/'amazon_nova.svg')
    raw=picture.find('.//{*}mask[@id="mask1_24771_8948"]/{*}path').get('d')
    icon='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 59.3366 59.8209"><path fill="#fff" d="'+raw+'"/></svg>\n'
    (SVG/'nova.svg').write_text(icon,encoding='utf8')
    p,parts,r,groups=normsvg('hy_assembly')
    # The six HY spot-colour shapes overlap in the original SVG. Cut the
    # white crescent through the metal. Two cobalt fields become black ink.
    # Subtract knockout layers in paint order, so no coplanar faces compete.
    assert len(parts)==6
    visible=p-parts[-1]
    panels=[]
    for j in (0,1,2,3):
        region=parts[j]-sh.union_all(parts[j+1:])
        panels.append(max(largest(region),key=lambda g:g.area))
    # Tiny export slivers on the circular perimeter belong to the neighbouring
    # plate. Register boundaries to 10^-8 of the mark width, avoiding
    # extruded specks that would otherwise show edge-on as razor-thin flaps.
    panels=[sh.set_precision(panel,1e-8) for panel in panels]
    for minor in largest(sh.set_precision(visible,1e-8)-sh.union_all(panels)):
        if minor.area < 5e-11:continue
        index=max(range(4),key=lambda i:panels[i].boundary.intersection(minor.boundary).length)
        panels[index]=(panels[index]|minor).buffer(0)
    panels=[max(largest(panel),key=lambda item:item.area) for panel in panels]
    yield 'hunyuan',hy,r,visible,panels
    p,parts,r,groups=normsvg('nova')
    # Four separate official hooked arms form the star without a centre cap.
    assert len(groups)==1 and len(groups[0])==4
    yield 'nova',RAW/'amazon_nova.svg',r,p,groups[0]

def build():
    info={};dies={}
    for name,master,r,p,panels in sheets():
        w,h=min(1,r),min(1,1/r)
        outline=sh.union_all(panels)
        loss=float(p.symmetric_difference(outline).area/p.area)
        overlap=float(sum(x.area for x in panels)/outline.area-1)
        assert loss<1e-6 and abs(overlap)<1e-8
        meta=dict(ratio=r,loss=loss,overlap=overlap,parts=[],
                  original=master.name,sha256=hashlib.sha256(master.read_bytes()).hexdigest())
        for i,region in enumerate(panels+[p]):
            piece=name if i==len(panels) else name+'_'+str(i)
            tri,side=bakedsolid(region,w,h)
            dies[piece+'_F']=tri
            dies[piece+'_S']=side
            if i<len(panels):
                meta['parts'].append([round((region.centroid.x-.5)*w,7),round((region.centroid.y-.5)*h,7)])
        info[name]=meta
        print(name,'pieces',len(panels),'loss',loss,'overlap',overlap)
    (OUT/'twin_dies.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
    np.savez_compressed(OUT/'twin_dies.npz',**dies)

if __name__=='__main__':build()
