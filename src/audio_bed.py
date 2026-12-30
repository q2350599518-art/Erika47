"""Use a private local soundtrack or a frame-exact silent PCM bed.

No network access. Visual timing always comes from the checked-in animation
envelopes, even when a new audio file is selected.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
import wave
from contextlib import contextmanager

ROOT = Path(__file__).resolve().parents[1]
TIMING = json.loads((ROOT / "timeline.json").read_text(encoding="utf-8-sig"))
LOCAL = ROOT / TIMING["music"]["bed"]
SR = TIMING["sample_rate"]
SAMPLES = TIMING["frames"] * SR // TIMING["fps"]
SILENT = ROOT / "cache" / "sound" / f"silent-{SR}-{SAMPLES}.wav"

def valid(path):
    try:
        with wave.open(str(path)) as f:
            return (
                f.getnchannels() == 2 and f.getsampwidth() in (2, 3, 4)
                and f.getframerate() == SR and f.getnframes() == SAMPLES
                and path.stat().st_size >= SAMPLES * f.getsampwidth() * 2 + 44
            )
    except (EOFError, OSError, wave.Error):
        return False

@contextmanager
def atomic_output(target):
    target.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as folder:
        tmp = Path(folder) / "tmp.wav"
        yield tmp
        if not valid(tmp):
            raise ValueError("Unexpected length or PCM format. No audio was installed.")
        os.replace(tmp, target)

def bed():
    if LOCAL.is_file() and os.environ.get("CHASE_SILENT") != "1":
        if not valid(LOCAL):
            raise ValueError("Expected a 147.5 s stereo PCM WAV at 44.1 kHz in local/score.wav")
        return LOCAL
    if not valid(SILENT):
        with atomic_output(SILENT) as tmp:
            with wave.open(str(tmp), "wb") as out:
                out.setparams((2, 2, SR, SAMPLES, "NONE", "not compressed"))
                for start in range(0, SAMPLES, SR):
                    out.writeframesraw(bytes(4 * min(SR, SAMPLES-start)))
    return SILENT

def main():
    parser = argparse.ArgumentParser(description="Prepare audio you have permission to use, in local/ only.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--offset", type=float, default=0.)
    parser.add_argument("--replace", action="store_true")
    args = parser.parse_args()
    file = args.file.expanduser().resolve(strict=True)
    if not file.is_file() or file == LOCAL.resolve() or not 0 <= args.offset < 86400:
        parser.error("Pass an existing local media file and non-negative offset in seconds.")
    if LOCAL.exists() and not args.replace:
        parser.error("local/score.wav already exists. Pass --replace to replace your private copy.")
    start = round(args.offset * SR)
    filters = (
        f"aresample={SR},atrim=start_sample={start}:end_sample={start+SAMPLES},"
        f"asetpts=PTS-STARTPTS,apad=whole_len={SAMPLES},atrim=end_sample={SAMPLES}"
    )
    with atomic_output(LOCAL) as tmp:
        subprocess.run([
            "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file",
            "-i", str(file), "-map", "0:a:0", "-vn", "-af", filters, "-ac", "2",
            "-ar", str(SR), "-c:a", "pcm_s24le", "-map_metadata", "-1", str(tmp)
        ], check=True)
    print("Prepared local/score.wav. Render again to remux the cached video.")
if __name__ == "__main__":
    main()
