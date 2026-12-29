---
name: silence-trim
description: >-
  Trim long low-energy pauses from 16-bit PCM WAV narration and produce an exact sample-based mapping from original audio time to edited audio time. Use before captioning, audio-led storyboards and voiceover video editing, preserving short natural pauses.
---

# Silence trim

1. Convert unsupported formats to PCM WAV: `ffmpeg -i narration.mp3 -c:a pcm_s16le narration.wav`. Keep the original.
2. Run `python scripts/trim.py narration.wav trimmed.wav timeline.json --threshold-db -40 --min-silence 0.45 --keep-edge 0.12` from the skill directory. This uses amplitude-based RMS, not semantic voice detection. It keeps up to 120 ms on each side of qualifying long gaps. A wholly quiet input is retained unchanged to prevent accidental empty audio.
3. Listen to the result; quiet speech can be mistaken for silence. Adjust threshold or minimum duration and rerun into new files if words or breaths are cut.
4. Use `timeline.json` retained sample intervals to remap captions and shot boundaries. A time removed by the edit has no direct output timestamp; do not silently assign it to a word. Regenerate speech timestamps if needed.
