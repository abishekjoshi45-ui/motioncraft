# Agent installation and compatibility

The canonical sources are standard Agent Skills directories with SKILL.md plus self-contained resources. The local installer copies complete directories to `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex), either relative to a project or your home directory. The installer refuses to overwrite existing skills. Run it again only after reviewing and removing or backing up the existing copy. Agent sessions may need restarting.

Official references: https://code.claude.com/docs/en/skills and https://developers.openai.com/codex/skills/ . For ChatGPT, package one skill folder per ZIP using the platform's skill authoring/validation workflow, then upload if your account supports it. Do not upload a multi-skill source repository ZIP as a single skill. Python/FFmpeg must be installed on the host that actually runs scripts. Cloud agents may restrict execution or binaries.

Format and installer are checked locally; live Claude/Codex invocation is not verified here. No API tokens are required for local examples. No provider automatically grants a paid subscription through these skills.
