#!/usr/bin/env python3
"""Validate a 9:16 vertical short-video export against Shorts / TikTok / Reels specs."""
import argparse
import json
import subprocess


def check_dims(w, h, fps, dur):
    issues = []
    ratio = round(w / h, 4) if h else 0
    if abs(ratio - 9 / 16) > 0.02:
        issues.append(f'Aspect ratio {w}x{h} ({ratio}) is not 9:16 (0.5625)')
    if w < 720 or h < 1280:
        issues.append(f'Resolution {w}x{h} is below 720x1280 minimum HD vertical')
    if fps < 24 or fps > 60:
        issues.append(f'FPS {fps:.2f} outside standard 24-60 fps range')
    if dur <= 0 or dur > 180:
        issues.append(f'Duration {dur:.1f}s outside 1-180s vertical short range')
    return issues


def main():
    ap = argparse.ArgumentParser(description='Validate 9:16 vertical short-video specs.')
    ap.add_argument('video', nargs='?', help='Optional local MP4 path (inspected via ffprobe)')
    ap.add_argument('--width', type=int, default=1080)
    ap.add_argument('--height', type=int, default=1920)
    ap.add_argument('--fps', type=float, default=24.0)
    ap.add_argument('--duration', type=float, default=20.0)
    args = ap.parse_args()

    w, h, fps, dur = args.width, args.height, args.fps, args.duration
    if args.video:
        cmd = [
            'ffprobe', '-v', 'error', '-select_streams', 'v:0',
            '-show_entries', 'stream=width,height,r_frame_rate,duration',
            '-of', 'json', args.video,
        ]
        st = json.loads(subprocess.check_output(cmd, text=True))['streams'][0]
        w, h = int(st['width']), int(st['height'])
        parts = (st.get('r_frame_rate', '24/1').split('/') + ['1'])[:2]
        fps = float(parts[0]) / max(1.0, float(parts[1]))
        dur = float(st.get('duration', 0) or 0)

    issues = check_dims(w, h, fps, dur)
    print(json.dumps({
        'width': w, 'height': h, 'fps': round(fps, 2),
        'duration_s': round(dur, 2), 'pass': not issues, 'issues': issues,
    }, indent=2))


if __name__ == '__main__':
    main()
