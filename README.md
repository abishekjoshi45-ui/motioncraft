# MotionCraft — Video Editing & Motion Graphics Skills for Claude Code and Codex

Open-source Agent Skills for motion graphics, video editing workflows, animated subtitles, kinetic typography and voiceover silence trimming with FFmpeg and Python.

**v0.1.0 development preview** · MIT license · Local execution · No API key required for bundled demos

Create local vertical motion graphics, typing animations and word-timed subtitles. Trim long voiceover pauses and preserve an exact sample mapping for later caption synchronization.

## Real rendered example

[![Rendered vertical dark burgundy motion graphics with animated typography and prompt typing](examples/motion-preview.png)](examples/motion-preview.mp4)

[Watch or download the MP4 example](examples/motion-preview.mp4). Generated from the included scripts and scene manifest; not an externally generated mockup. The example is silent and original.

[Watch the separate word-highlight caption test](examples/caption-preview.mp4) (synthetic timings, no narration).

## Included AI agent skills

| Skill | Current capability |
|---|---|
| [`motion-graphics`](skills/motion-graphics/SKILL.md) | Render an original animated title sequence and prompt-typing scene. |
| [`animated-captions`](skills/animated-captions/SKILL.md) | Convert supplied word timestamps to highlighted ASS subtitles. |
| [`silence-trim`](skills/silence-trim/SKILL.md) | Trim long quiet PCM WAV intervals and export a sample-accurate edit map. |

## Install for Claude Code or Codex

Prerequisites: Python 3.10+ and FFmpeg with H.264 encoding. Use a local Python virtual environment. Install dependencies from `requirements.txt`.

After this repository is published:

```sh
git clone https://github.com/abishekjoshi45-ui/motioncraft.git
cd motioncraft
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

From the cloned repository, install the complete skills into an existing project (choose one or both commands):

```sh
python scripts/install.py --agent claude --project /path/to/your/project
python scripts/install.py --agent codex --project /path/to/your/project
```

Or use `--scope user` for user-level installation. Review [compatibility](docs/compatibility.md) before use. The installer refuses to overwrite skills already present. Start a new agent session and ask it to use the relevant skill by name.

## Run the local example

```sh
python skills/motion-graphics/scripts/render.py skills/motion-graphics/assets/sequence.json output/motion.mp4
python skills/animated-captions/scripts/captions.py skills/animated-captions/assets/words.json output/captions.ass
```

These are executable tools; the JSON inputs can be edited directly. See each skill for input format, prerequisites and limitations. Always choose new output paths.

## Tests

```sh
python -m unittest discover -s tests -v
```

See [benchmark notes](benchmarks/README.md) for locally tested cases and the scope of validation. GitHub Actions is configured for regression tests after the repository is published.

## What is not included yet?

This is not a full non-linear video editor or an automatic transcription service. Automatic footage editing, face tracking, speech recognition and verified multilingual font coverage are not implemented. No live Claude Code or Codex agent test was performed here. Output quality depends on the execution environment and inputs.

## FAQ

**Can MotionCraft render motion graphics locally?**

Yes. Its included Python/Pillow renderer writes an H.264 MP4 through FFmpeg.

**Does MotionCraft automatically transcribe speech?**

No. Provide real word timestamps from a transcription tool. The subtitle converter creates highlighted ASS events from those timestamps.

**Can I make Hindi or Nepali captions?**

The ASS converter accepts Unicode text and a font name. Install a suitable font and verify the output with your FFmpeg/libass build; multilingual shaping is not guaranteed.

## Documentation and contributions

- [Installation and compatibility](docs/compatibility.md)
- [Contribution guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [License](LICENSE)

Bug reports and reproducible examples are welcome. Please do not commit private media, personal data, credentials or assets you cannot redistribute. This is an independent project, not affiliated with Anthropic or OpenAI.
