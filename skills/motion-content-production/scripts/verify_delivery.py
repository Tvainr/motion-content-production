#!/usr/bin/env python3
"""Check deliverable formats with stdlib and ffprobe, not fidelity or synchronization."""
import argparse
import json
import shutil
import struct
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


def file_path(value):
    path = Path(value).expanduser().resolve()
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError('File is missing or empty: ' + str(path))
    return path


def check_cover(value):
    path = file_path(value)
    with path.open('rb') as stream:
        header = stream.read(33)
    if len(header) < 33 or header[:8] != b'\x89PNG\r\n\x1a\n' or header[12:16] != b'IHDR':
        raise ValueError('Cover must be a PNG with an IHDR header')
    size = struct.unpack('>II', header[16:24])
    if size != (1080, 1440):
        raise ValueError('Cover must be 1080x1440; got %sx%s' % size)
    return {'path': str(path), 'width': size[0], 'height': size[1]}


def check_video(value):
    path = file_path(value)
    probe = shutil.which('ffprobe')
    if not probe:
        raise ValueError('ffprobe is required for video checks')
    result = subprocess.run([probe, '-v', 'error', '-show_entries',
        'format=duration,format_name:stream=codec_type,codec_name,width,height,avg_frame_rate',
        '-of', 'json', str(path)], check=True, capture_output=True, text=True, timeout=30)
    data = json.loads(result.stdout)
    video = next((s for s in data.get('streams', []) if s.get('codec_type') == 'video'), None)
    if not video:
        raise ValueError('No video stream')
    if path.suffix.lower() != '.mp4' or 'mp4' not in data['format']['format_name'].split(','):
        raise ValueError('Final video must be MP4')
    if (video.get('width'), video.get('height')) != (1080, 1920):
        raise ValueError('Video must be 1080x1920')
    fps = float(Fraction(video.get('avg_frame_rate', '0/1')))
    if abs(fps - 30) > .01:
        raise ValueError('Video must be 30 fps; got ' + str(fps))
    duration = float(data['format']['duration'])
    if not 30 <= duration <= 40.05:
        raise ValueError('Video must be 30-40 seconds; got ' + str(duration))
    audio = [s.get('codec_name') for s in data['streams'] if s.get('codec_type') == 'audio']
    return {'path': str(path), 'duration_seconds': duration, 'fps': fps,
        'width': 1080, 'height': 1920, 'video_codec': video.get('codec_name'),
        'audio_codecs': audio, 'note': 'Audio presence does not prove narration or synchronization.'}


def check_text(value):
    path = file_path(value)
    content = path.read_text(encoding='utf-8')
    if not content.strip():
        raise ValueError('Text file has no content: ' + str(path))
    return {'path': str(path), 'characters': len(content),
        'note': 'Presence only; review content and article integration separately.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ['video', 'cover', 'article', 'narration']:
        parser.add_argument('--' + name)
    args = parser.parse_args()
    if not any(vars(args).values()):
        parser.error('provide at least one deliverable path')
    report = {'ok': True, 'checks': {}, 'limitations':
        'Format checks only. Review visuals, copy, synchronization and membership access separately.'}
    functions = {'video': check_video, 'cover': check_cover,
        'article': check_text, 'narration': check_text}
    for name, value in vars(args).items():
        if value is None:
            continue
        try:
            report['checks'][name] = functions[name](value)
        except (ValueError, OSError, subprocess.SubprocessError, KeyError, ZeroDivisionError) as error:
            report['ok'] = False
            report['checks'][name] = {'error': str(error)}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
