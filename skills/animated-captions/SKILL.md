---
name: animated-captions
description: >-
  Generate word-timed, highlighted ASS subtitle overlays for vertical videos, Hindi or Nepali captions and mixed-language clips. Use with an existing verified word-timestamp transcript and a suitable installed font to create captions without inventing speech timing.
---

# Animated captions

1. Obtain actual word timestamps from a transcript or a speech recognition tool; the bundled converter does not transcribe audio. Use `assets/words.json` as input schema. For precise synchronization, review timestamps against the waveform.
2. Run `python scripts/captions.py words.json captions.ass --width 1080 --height 1920 --font 'Noto Sans Devanagari'`. The name must refer to an installed font. Choose an appropriate font for the language; actual glyph shaping depends on the FFmpeg/libass build.
3. Burn captions using `ffmpeg -i input.mp4 -vf "ass=captions.ass" -c:a copy -c:v libx264 -pix_fmt yuv420p output.mp4` in a working directory containing the ASS file. Use a new output name. For nonmatching dimensions use the appropriate `--width`/`--height` first.
4. Active words are highlighted one at a time in short groups; verify text and positions, especially the face and bottom UI safe zone. Adjust `--margin` and `--words-per-line` if needed. Avoid making claims of perfect Hindi or Nepali rendering without inspecting real frames.
