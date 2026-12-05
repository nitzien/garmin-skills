# Garmin Connect skills

Agent skills that work with Garmin Connect through a browser, since Garmin has no
MCP server. They use the standard `SKILL.md` format, so they run in any agent that
supports Agent Skills (Claude Code, Claude desktop/claude.ai, Antigravity,
OpenCode, and others).

| Skill | What it does |
|---|---|
| [garmin-manual-entry](skills/garmin-manual-entry/SKILL.md) | Creates a manual activity (name, type, date/time, duration). For strength training it also adds every set (exercise, reps, weight) to the same activity. |
| [garmin-activity-feedback](skills/garmin-activity-feedback/SKILL.md) | Finds an activity (the latest one by default) and gives coach-style feedback on effort, strength or pacing details, and next steps. |
| [garmin-weekly-activities-feedback](skills/garmin-weekly-activities-feedback/SKILL.md) | Reviews the last 7 days or last week (Mon–Sun): strength, cardio, other activities and daily steps, each with a date-wise table, what went well, what to improve, and congratulations on any personal records. |

## Example prompts

Just ask in plain words. The agent picks the right skill.

**garmin-manual-entry** (strength training):

```text
Log today's gym session to Garmin: name "Push A", 6:30 PM, 50 min.
Bench press 3x8 @ 60 kg, incline dumbbell press 3x10 @ 22.5 kg,
dumbbell shoulder press 10 kg x 12, 10, 8, dips 2x12.
```

Name, type, date/time and duration are required. For strength training, give each
exercise with its sets, reps and weight (`3x8 @ 60` or `60x10, 70x8, 80x6`).
Weights default to kg. Leave the weight out for bodyweight exercises.

**garmin-activity-feedback**:

```text
Review my last run on Garmin.
```

Name the activity, its type or its date (e.g. "yesterday's leg day") to pick a
specific one. With nothing named, it reviews your most recent activity.

**garmin-weekly-activities-feedback**:

```text
Give me feedback on my last 7 days on Garmin.
```

Or "How did last week go on Garmin?" for the previous Monday–Sunday.

## Browser selection

All skills follow [references/browser.md](skills/garmin-manual-entry/references/browser.md):

1. The user's real Chrome via Claude in Chrome, or a Chrome MCP in OpenCode (it's already signed in to Garmin)
2. Otherwise the host's built-in browser (Claude desktop browser pane, Antigravity browser)
3. Otherwise, stop and say a browser tool is needed

You must be signed in to https://connect.garmin.com in whichever browser is used.
The skills never type your password.

## Install

The repo is a single plugin, `garmin-skills`, containing all three skills. Each agent
reads its own manifest (`.claude-plugin/`, `.agents/plugins/` + `plugin.json`,
`.antigravity-plugin/`), and they all point at the same `skills/` folder.

### Claude Code

```sh
claude plugin marketplace add nitzien/garmin-skills
claude plugin install garmin-skills@garmin-skills
```

You can also run these inside a Claude Code session as `/plugin marketplace add …` and `/plugin install …`.

### Antigravity

```sh
agy plugin install https://github.com/nitzien/garmin-skills
```

Check it with `agy plugin list`, and remove it with `agy plugin uninstall garmin-skills`.

### Codex

```sh
codex plugin marketplace add nitzien/garmin-skills
```

Then open `/plugins` in Codex (or the plugin directory in the ChatGPT desktop
app) and install **garmin-skills**. Run `codex plugin marketplace upgrade garmin-skills` to pull updates.

### Other agents (manual copy)

Copy each folder in `skills/` into your agent's skills directory, e.g.
`~/.claude/skills/`, `~/.config/opencode/skill/` or `~/.gemini/antigravity/skills/`.
For Claude.ai, zip a skill folder and upload it under Settings → Capabilities → Skills.

## Notes from mapping the live site (Dec 2026)

- The manual form has no exercise fields. Strength sets are added after saving,
  at `/app/activity/manual/<id>/edit`.
- Garmin only saves a typed value once the field loses focus, so the skills press Tab before Save.
- Activity search (`/app/activities?search=…`) is fuzzy.

## Safety

- The skills **never delete Garmin activities**. Deleting is permanent and also
  removes the activity from your devices, so you always do it yourself (gear icon
  → Delete). The only exception is cleaning up test activities named
  "EVAL … - delete me" that the skill created while being evaluated.
- `garmin-activity-feedback` and `garmin-weekly-activities-feedback` are read-only. They never accept or discard personal records.
- `garmin-manual-entry` saves directly when you've given all the required
  details, then re-reads the saved activity to confirm it matches. Say "show me
  a summary first" if you want to approve it before it's saved.
- Your Garmin password is never typed by the agent. You sign in yourself.

## Disclaimer

Unofficial and not affiliated with or endorsed by Garmin. "Garmin" and "Garmin
Connect" are trademarks of Garmin Ltd. These skills drive the Garmin Connect
website, so they can break when Garmin changes its pages. Please open an issue
if that happens.

## License

[MIT](LICENSE)
