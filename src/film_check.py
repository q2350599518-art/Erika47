"""Audit a finished film. Needs Python 3.9+, NumPy and FFmpeg with showinfo.
Run: python src/film_check.py film.mp4 -o audit.json
Exit 0 = no new flags, 1 = check failed to run, 2 = review indicated.
All ranges are inclusive, zero based. A cut or a repeated frame may be intentional.
"""
import argparse
import json
import re
import subprocess as sp
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 44100


def runs(mask):
    x = np.flatnonzero(mask)
    if not x.size:
        return []
    return [[int(v[0]), int(v[-1])] for v in np.split(x, np.where(np.diff(x) > 1)[0]+1)]


def pcm(tool, path):
    # Rebuild the presentation clock including any initial delay and timestamp gaps.
    data = sp.check_output([tool, '-nostdin', '-v', 'error', '-xerror', '-copyts', '-i', str(path),
                            '-map', '0:a:0', '-af', 'aresample=44100:async=1:first_pts=0',
                            '-ac', '2', '-ar', str(SR), '-f', 'f32le', 'pipe:1'])
    audio = np.frombuffer(data, '<f4').reshape(-1, 2)
    if len(audio) < 2 or not np.isfinite(audio).all():
        raise ValueError('No usable audio in ' + str(path))
    return audio


def soundtrack(tool, film, score):
    ref, out = pcm(tool, score), pcm(tool, film)
    if not np.any(ref):
        return dict(reference_samples=len(ref), decoded_samples=len(out),
                    sample_rate=SR, silent=True, review=bool(np.any(out) or not 0 <= len(out)-len(ref) < 1024))
    length, n, radius = min(len(out), len(ref)), SR//2, SR//30
    win = np.hanning(n)[:, None]
    lags, alerts, quiet = [], [], 0
    total = np.zeros(3)
    for start in range(0, length, n):
        stop = min(length, start+n)
        x, y = (a[start:stop].astype('f8') for a in (out, ref))
        xx, yy, xy = [(u*v).sum(0) for u, v in ((x, x), (y, y), (x, y))]
        total += [xx.sum(), yy.sum(), xy.sum()]
        corr = xy / np.maximum(np.sqrt(xx*yy), 1e-20)
        rms = np.sqrt(yy / len(y))
        w = win if len(y) == n else np.hanning(len(y))[:, None]
        a, b = [np.fft.rfft(v*w, 65536, axis=0) for v in (x, y)]
        c = np.fft.irfft(a * b.conj(), 65536, axis=0)
        lag = np.concatenate((c[-radius:], c[:radius+1])).argmax(0) - radius
        for ch in range(2):
            if rms[ch] < .001 or len(y) < 100:
                quiet += 1
                continue
            d = int(lag[ch])
            lags.append(d)
            if abs(d) > 1 or corr[ch] < .94 or not .72 < xx[ch]/yy[ch] < 1.38:
                alerts.append(dict(start_s=start / SR, channel='LR'[ch], lag_samples=d,
                                   correlation=round(float(corr[ch]), 6)))
    rho = float(total[2] / max(1e-20, np.sqrt(total[0]*total[1])))
    extra = len(out) - len(ref)  # AAC may decode part of one trailing frame.
    bad = bool(alerts or not lags or rho < .95 or not 0 <= extra < 1024)
    return dict(reference_samples=len(ref), decoded_samples=len(out), sample_rate=SR,
                correlation=round(rho, 8), quiet_or_short_channels=quiet,
                lag_samples_histogram={str(v): lags.count(v) for v in sorted(set(lags))},
                review_windows=alerts, review=bad)


def picture(tool, film, timeline, score_samples):
    # Full-resolution plane checksums precede scaling. No frame resampling.
    cmd = [tool, '-nostdin', '-nostats', '-hide_banner', '-v', 'info', '-xerror', '-copyts',
           '-threads', '4', '-filter_threads', '2', '-i', str(film), '-map', '0:v:0', '-an',
           '-vf', 'showinfo,scale=48:24:flags=area,format=gray', '-fps_mode', 'passthrough',
           '-threads', '1', '-f', 'rawvideo', 'pipe:1']
    p = sp.run(cmd, capture_output=True)
    log = p.stderr.decode('utf-8', 'replace')
    if p.returncode:
        raise RuntimeError(log[-800:])
    config = re.search(r'config in time_base:\s*(\S+), frame_rate:\s*(\S+)', log)
    rows = re.findall(r'\bn:\s*(\d+)\s+pts:\s*(-?\d+).*?plane_checksum:\[([^\]]+)\]', log)
    if not config or len(rows) < 2 or len(p.stdout) != len(rows)*48*24:
        raise ValueError('Cannot read FFmpeg showinfo frame metadata')
    tb, fps = [float(Fraction(value)) for value in config.groups()]
    frame = np.arange(len(rows))
    t = np.array([int(row[1]) for row in rows])*tb
    clock_error = np.abs(t - frame/fps) > max(tb*.51, .000001)
    hashes = np.array([row[2] for row in rows])
    duplicates = np.r_[False, hashes[1:] == hashes[:-1]]
    y = np.frombuffer(p.stdout, 'u1').reshape(len(rows), 24, 48).astype('f4')
    dy = np.diff(y.mean((1, 2)), prepend=y[0].mean())
    motion = np.abs(np.diff(y, axis=0, prepend=y[:1])).mean((1, 2))
    # Allow mild codec residuals on a repeated frame in an otherwise moving shot.
    near_repeat = (motion < .12) & (np.roll(motion, 1) > 2.5) & (np.roll(motion, -1) > 2.5)
    near_repeat[[0, -1]] = False
    next_dy = np.r_[dy[1:], 0.]
    flash = (dy*next_dy < 0) & (np.minimum(abs(dy), abs(next_dy)) > 18)
    jumps = np.abs(dy) > 26
    at_edit = np.zeros(len(t), bool)
    if timeline:
        edit = json.loads(timeline.read_text(encoding='utf-8-sig'))
        cuts = list(edit.get('cuts', [])) + [s['start']/edit['fps'] for s in edit.get('shots', [])]
        for sec in cuts:
            at_edit |= abs(t - sec) < .9999 / fps
    expected = round(score_samples * fps / SR)
    review = bool(len(t) != expected or clock_error.any() or duplicates.any() or near_repeat.any()
                  or flash.any() or (jumps & ~at_edit).any())
    return dict(fps=fps, frames=len(t), expected_frames=expected, timestamp_errors=runs(clock_error),
                repeated_frames=runs(duplicates), near_repeats_in_motion=runs(near_repeat & ~duplicates),
                one_frame_brightness_reversals=runs(flash), brightness_steps=runs(jumps & ~at_edit),
                brightness_steps_at_edit=runs(jumps & at_edit), review=review)


def main():
    cli = argparse.ArgumentParser(description='Check the encoded film against its music and edit points.',
                                  epilog='Frame numbers start at 0. Exit 2 means visual review is needed.')
    cli.add_argument('film', type=Path, help='encoded film, 30 or 60 fps')
    cli.add_argument('--score', type=Path, default=__import__('audio_bed').bed(), help='override private or silent score')
    chart = ROOT/'timeline.json'
    cli.add_argument('--timeline', type=Path, default=chart if chart.is_file() else None,
                     help='optional timeline.json to separate known cuts')
    cli.add_argument('--ffmpeg', default='ffmpeg', help='path to FFmpeg executable')
    cli.add_argument('-o', '--output', type=Path, help='JSON path, otherwise print to terminal')
    args = cli.parse_args()
    if args.output and args.output.resolve() in {p.resolve() for p in (args.film, args.score, args.timeline, Path(__file__)) if p}:
        cli.error('Output would overwrite an input or the script')
    audio = soundtrack(args.ffmpeg, args.film, args.score)
    video = picture(args.ffmpeg, args.film, args.timeline, audio['reference_samples'])
    review = audio['review'] or video['review']
    result = dict(film=args.film.name, score=args.score.name, audio=audio, video=video, review=review)
    text = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)
    if args.output:
        args.output.write_text(text+'\n', encoding='utf-8')
        print('Review flags' if review else 'No new flags', '-', args.output)
    else:
        print(text)
    return 2 if review else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, sp.CalledProcessError, ZeroDivisionError) as error:
        sys.exit('Audit error: ' + str(error))
