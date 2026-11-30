# FFmpeg commands

The executable is resolved by `imageio_ffmpeg.get_ffmpeg_exe()` in every Python script. It does not need to be on PATH. Commands are executed as argument arrays, without a shell.

## Engine capture (`technical_showcase.rpy` inside the isolated game)

```text
ffmpeg -y -hide_banner -loglevel warning
  -f image2pipe -vcodec png -framerate 20 -i pipe:0
  -an -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p
  captures/<shot>.mp4
```

The Python 2.7 engine supplies complete PNG frames through `renpy.screenshot_to_bytes((1280,720))`. No desktop capture or soundtrack input is used.

## Final encode (`render.py`)

```text
ffmpeg -y -hide_banner -loglevel warning
  -f rawvideo -pixel_format rgb24 -video_size 1080x1920 -framerate 60 -i pipe:0
  -i output/sound_design.wav -map 0:v:0 -map 1:a:0
  -vf scale=out_color_matrix=bt709
  -c:v libx264 -preset fast -crf 18 -profile:v high -level:v 4.2
  -pix_fmt yuv420p -r 60
  -color_primaries bt709 -color_trc bt709 -colorspace bt709
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 40
  -metadata "title=NieR: Sovyonok - A Technical Experiment"
  output/trailer_9x16.mp4
```

Python supplies 2400 complete RGB frames. This command needs that pipe; invoke `render.py` to reproduce it. The actual command, with absolute paths and metadata, is saved as `reports/ffmpeg_commands.json` on each render.

The script then stream-copies the export with `-bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1` and Rec.709 stream tags to make all three VUI fields explicit. This does not re-encode or change frame timings. That exact command is saved as `metadata_finalize` in the same JSON report.

## Complete decode validation (`verify.py`)

```text
ffmpeg -hide_banner -v error -xerror -i output/trailer_9x16.mp4 -f null -
ffmpeg -hide_banner -i output/trailer_9x16.mp4
ffmpeg -v error -i output/trailer_9x16.mp4 -map 0:a:0 -f f32le -ac 2 pipe:1
```

The second command intentionally prints stream information and exits without writing a file; the other commands decode the video/audio for validation.
