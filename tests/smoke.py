"""Offline regression test for the public edition. No source edits or uploads."""
from pathlib import Path
import json
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from produce import CLOCK, FPS, FRAMES, Forge, frame, reset_models, chapter, stage
from audio_bed import bed, valid
from lab import assembly
from contact_rack import finger_pose, AXIS, ORIGIN, plunger, CONTACT, RELEASE

def main():
    if not __debug__:
        raise SystemExit("Tests require assertions. Run without -O.")
    assert len(CLOCK)==18 and FRAMES==8850 and FPS==60
    assert CLOCK[0]["start"]==0 and CLOCK[-1]["end"]==FRAMES
    assert len(assembly.DIES)==14
    assert valid(bed())
    count=0
    for name,die in assembly.DIES.items():
        assert die["ratio"]>0
        for j in range(len(die["parts"])):
            for kind in ("F","S"):
                points=assembly.MESH[f"{name}_{j}_{kind}"]
                assert np.isfinite(points).all() and points.shape[0]>0
            count+=1
    print("Validated",count,"independent solid pieces")
    for s in np.linspace(CONTACT, RELEASE, 120):
        palm,tip=finger_pose(float(s),1.)
        assert abs((AXIS.T@(tip-ORIGIN))[2]-plunger(s)-.018)<1e-9
    marks=[1140,1509,1884,2155,2612,2835,3660,4577,5778,6764,6868,6952,7038,7217,7695,7912,8060,8676]
    d=Forge(640,4)
    for shot,n in zip(CLOCK,marks,strict=True):
        assert shot["start"]<=n<shot["end"]
        assert chapter(n/FPS)==shot["module"] and callable(stage(shot["module"],shot["fn"]))
        pixels=frame(d,n/FPS,1,shot["module"])
        image=np.frombuffer(pixels,dtype=np.uint8).reshape(d.h,d.w,3)
        assert image.std()>7 and image.max()>50, (shot["id"],n)
        print(shot["id"],shot["module"],n,"OK")
        reset_models(d)
    print("PASS • 18 scenes, 14 assemblies, physical key contact and PCM duration")
if __name__=="__main__":
    main()
