# Microtool Discovery

A portable Agent Skills package for keyword-first, evidence-driven microtool research. Targets organic search and AdSense by default.

## Install

Unzip the archive and copy the entire `microtool-discovery` folder, including references and scripts, to your agent's skill directory. For a Codex project, for example:

```bash
mkdir -p .agents/skills
cp -R /path/to/microtool-discovery .agents/skills/
```

For Claude Code, use `.claude/skills/` in the project (or `~/.claude/skills/` for personal use). Other Agent Skills-compatible clients can use their documented import or skill directory. For agents with no native skills support, attach `SKILL.md` and the `references/` files and ask the agent to follow them. Research requires appropriate web/SEO tools or exports; this package does not include API keys or a paid service.

See the [Agent Skills specification](https://agentskills.io/specification), [ChatGPT/Codex skills guide](https://learn.chatgpt.com/docs/build-skills) and [VS Code skill reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference).

## Use

```text
Use microtool-discovery to find an AdSense microtool for industrial machinery manufacturers.
```

```text
Use microtool-discovery on this keyword list. Group by task, identify DO intent, and validate the shortlisted candidates against all nine checks.
```

## Tests

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_report.py path/to/assessment.json
```

The Python tests validate the deterministic nine-check verdict gate only. `tests/evaluation-cases.md` provides manual evaluation prompts for full agent behavior. No live agent benchmark or SEO validation is implied by the unit tests.
