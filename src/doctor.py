"""Read-only setup check. No pip invocation or automatic downloads."""
import importlib.metadata as md
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    errors = []
    print("Python", sys.version.split()[0], " / tested on Windows x64 and Python 3.12")
    if sys.version_info < (3,11):
        errors.append("Please use Python 3.12.")
    for req in (ROOT/"requirements.txt").read_text("utf-8-sig").splitlines():
        if not req or req.startswith("#"):
            continue
        name,ver = req.split("==")
        try:
            got = md.version(name)
            print(name,got,"OK" if ver == got else f"(tested with {ver})")
        except md.PackageNotFoundError:
            errors.append("Missing package: "+name)
    for tool in ("ffmpeg","ffprobe"):
        if not shutil.which(tool):
            if tool == "ffprobe":
                print("ffprobe missing. Stream-level checks will be skipped.")
            else:
                errors.append("FFmpeg is required for video export. Still images do not need it.")
            continue
        print(subprocess.check_output([tool,"-version"], text=True, errors="replace").splitlines()[0][:105])
        if tool=="ffmpeg":
            codecs = subprocess.check_output(["ffmpeg","-hide_banner","-encoders"],text=True,errors="replace")
            if "libx264 " not in codecs or " aac " not in codecs:
                errors.append("Install an FFmpeg build with libx264 and AAC.")
    try:
        import moderngl
        gl = moderngl.create_standalone_context(require=330)
        print("OpenGL",gl.info["GL_VERSION"],"|",gl.info["GL_RENDERER"])
        gl.release()
    except Exception as exc:
        errors.append(f"OpenGL context failed. Check GPU driver and display session. {exc}")
    cfg = json.loads((ROOT/"timeline.json").read_text(encoding="utf-8"))
    print(f"{len(cfg['shots'])} shots; {cfg['frames']} frames at {cfg['fps']} fps")
    print("Local audio file present" if (ROOT/cfg["music"]["bed"]).exists() else "Silent edition")
    print("Disk free: %.2f GiB"%(shutil.disk_usage(ROOT).free/1024**3))
    if errors:
        for text in errors:
            print("!",text)
        sys.exit(1)
    print("Ready for python launcher.py demo")

if __name__=="__main__":
    main()
