
# Steam Workshop showcase generator

Simple Python script that converts a video or GIF into 5 evenly sliced GIF strips for Steam showcases

## Requirements

- Python 3.8+
- FFmpeg

## Usage
```bash
python main.py <input_file> --fps <frames_per_second> --height <height> --start <start_time> --end <end_time> --ffmpeg <ffmpeg_path>
```

## Arguments

| Argument       | Description                                                                 |
|----------------|-----------------------------------------------------------------------------|
| `input_file`   | Path to the video or GIF to process                                          |
| `--fps`        | Frames per second for the GIF strips (default: 15)                          |
| `--start`      | Start time of the clip in HH:MM:SS or seconds                                |
| `--end`        | End time of the clip in HH:MM:SS or seconds                                  |
| `--ffmpeg`     | Path to the FFmpeg executable (default: "ffmpeg")                           |
| `--height`     | Height of the GIF strips (default: 450)                                      |
| `--outroot`    | Root folder for output strips (default: "showcase")                          |
