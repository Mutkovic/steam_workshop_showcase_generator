import argparse
import os
import subprocess
from pathlib import Path

def convert_to_gif(input_file, output_file, width, height, fps, start=None, end=None, ffmpeg_path="ffmpeg"):
    cmd = [ffmpeg_path, "-y"]
    if start:
        cmd.extend(["-ss", start])
    cmd.extend(["-i", input_file])
    if start and end:
        start_sec = sum(int(x) * 60 ** i for i, x in enumerate(reversed(start.split(":"))))
        end_sec = sum(int(x) * 60 ** i for i, x in enumerate(reversed(end.split(":"))))
        duration_sec = end_sec - start_sec
        cmd.extend(["-t", str(duration_sec)])
    elif end:
        cmd.extend(["-to", end])
    cmd.extend(["-vf", f"scale={width}:{height},fps={fps}", "-loop", "0", output_file])
    subprocess.run(cmd, check=True)

def get_gif_dimensions(input_gif, ffmpeg_path="ffmpeg"):
    ffmpeg_exe = Path(ffmpeg_path)
    if ffmpeg_exe.name.lower().startswith("ffmpeg"):
        ffprobe_path = ffmpeg_exe.with_name("ffprobe.exe")
    else:
        ffprobe_path = Path(ffmpeg_path) / "ffprobe.exe"
    cmd = [str(ffprobe_path), "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=width,height", "-of", "csv=p=0", input_gif]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    w, h = map(int, result.stdout.strip().split(","))
    return w, h

def slice_gif(input_gif, output_dir, ffmpeg_path="ffmpeg"):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    gif_w, gif_h = get_gif_dimensions(input_gif, ffmpeg_path)
    strip_width = gif_w // 5
    for i in range(5):
        x_offset = i * strip_width
        out_path = Path(output_dir) / f"strip_{i+1}.gif"
        cmd = [ffmpeg_path, "-y", "-i", input_gif,
               "-vf", f"crop={strip_width}:{gif_h}:{x_offset}:0",
               "-loop", "0", str(out_path)]
        subprocess.run(cmd, check=True)
        with open(out_path, "r+b") as f:
            f.seek(-1, 2)       
            f.write(bytes([0x21]))  


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("--fps", type=int, default=15)
    parser.add_argument("--start")
    parser.add_argument("--end")
    parser.add_argument("--ffmpeg", default=r"C:\Program Files\ffmpeg-master-latest-win64-gpl-shared\bin\ffmpeg.exe")
    parser.add_argument("--height", type=int, default=450)
    parser.add_argument("--outdir", default="showcase")
    args = parser.parse_args()

    input_file = args.input
    base_name = Path(input_file).stem
    output_dir = Path(args.outdir) / base_name
    temp_gif = output_dir / "temp_full.gif"
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    convert_to_gif(input_file, str(temp_gif), width=750, height=args.height,
                   fps=args.fps, start=args.start, end=args.end, ffmpeg_path=args.ffmpeg)
    slice_gif(str(temp_gif), output_dir, ffmpeg_path=args.ffmpeg)

if __name__ == "__main__":
    main()
