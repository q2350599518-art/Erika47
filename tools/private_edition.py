"""Prepare an isolated personal copy from an existing authorized project.

Input files are limited to the manifest, verified by SHA-256. No program from
the donor folder is copied or run. Keep the result outside the public tree.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
def digest(file):
    h=sha256()
    with file.open("rb") as src:
        for block in iter(lambda:src.read(1024*1024),b""):
            h.update(block)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("donor",type=Path,help="Authorized project with the prepared original graphics")
    p.add_argument("output",type=Path,help="New project folder outside both projects")
    p.add_argument("--with-audio",action="store_true",help="Include authorized local PCM if its recorded checksum matches")
    opt=p.parse_args()
    donor=opt.donor.resolve(strict=True)
    out=opt.output.resolve()
    if out.exists() or out.is_relative_to(ROOT) or out.is_relative_to(donor):
        p.error("Specify a new path outside the two inputs. An existing directory will not be changed.")
    record=json.loads((ROOT/"docs/original-assets.json").read_text("utf8"))
    mapping={}
    for name,h in record.items():
        file=Path(name)
        if not (name=="assets/pressings.npz" or
                file.parent==Path("assets/logos") and file.suffix==".png" or
                file.parent==Path("assets/emblems") and file.suffix in (".json",".npz")):
            continue
        mapping[name]=(name,h)
    if len(mapping)!=50:
        p.error("Incomplete asset manifest.")
    if opt.with_audio:
        music=json.loads((ROOT/"data/music.json").read_text("utf8"))
        mapping["local/score.wav"]=("assets/score.wav",music["bed_sha256"])
    for target,(name,h) in mapping.items():
        f=(donor/name).resolve()
        if not f.is_relative_to(donor) or not f.is_file() or digest(f)!=h:
            p.error(f"Missing or changed: {name}")
    out.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as temp:
        stage=Path(temp)/"edition"
        allowed=(ROOT/"SHA256SUMS.txt").read_text("utf8").splitlines()
        for line in allowed:
            h,name=line.split("  ",1)
            f=(ROOT/name).resolve()
            if not f.is_relative_to(ROOT) or not (stage/name).resolve().is_relative_to(stage.resolve()):
                p.error("Invalid source manifest path.")
            if digest(f)!=h:
                p.error("Source manifest does not match. Restore a clean release before importing.")
            (stage/name).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(f,stage/name)
        for target,(name,h) in mapping.items():
            (stage/target).parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(donor/name,stage/target)
            if digest(stage/target)!=h:
                p.error("Input changed during copy.")
        (stage/"PRIVATE.txt").write_text("Local licensed inputs present. Never distribute this tree or add it to Git.\n",encoding="utf8")
        (stage/".gitignore").write_text("*\n",encoding="utf8")
        files=sorted(f for f in stage.rglob("*") if f.is_file())
        (stage/"SHA256SUMS.txt").write_text("".join(f"{digest(f)}  {f.relative_to(stage).as_posix()}\n" for f in files),encoding="utf8",newline="\n")
        if out.exists():p.error("The target path already exists.")
        stage.rename(out)
    print("Private project ready. Publication is disabled in the local copy.")

if __name__=="__main__":
    main()
