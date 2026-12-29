---
name: motion-graphics
description: >-
  Render animated motion graphics, kinetic typography, prompt typing scenes, vertical tutorials and short-form explainer title sequences from a structured scene manifest. Use for executable local video animation and branded motion design using Python, Pillow and FFmpeg.
---

# Motion graphics studio

- Extract the actual narrative beat or UI action from supplied content. Plan one readable idea per scene. Use a consistent color system, hierarchy and safe margins; keep typography away from faces and UI overlays.
- Run `python scripts/render.py assets/sequence.json output.mp4` from this skill directory with Pillow and FFmpeg installed. This is a local title-sequence renderer using original graphics, animated typography, a typing simulation and a progress reveal. Edit the manifest to customize scene durations and text. Supply `--font /path/to/font.ttf` for the desired installed typeface; font files are not bundled.
- Inspect at least first, middle and last frames. Use the animated-captions skill for timed speech captions; use silence-trim for PCM narration. For footage editing use explicit shot/cut timing and a separate compositor; this MVP does not automatically edit arbitrary footage or generate speech.
- Use user-provided sound only when permitted. Export actual MP4 and manifest, not just a prompt; label unrendered plans honestly.
