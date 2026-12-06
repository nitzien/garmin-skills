---
name: garmin-activity-feedback
description: Give coach-style feedback on a single Garmin Connect activity (one workout, run, ride, swim or gym session). It opens the activity in a browser, reads its stats (heart rate, training effect, pace/power, sets, reps and weights) and explains what went well, what to watch and what to do next. With no activity named, it reviews the user's most recent activity. Use this whenever the user asks how a workout, run, ride, swim or gym session went, wants feedback, analysis, a review or a critique of a Garmin activity, or says things like "review my last workout", "how was yesterday's run", "check my leg day on garmin", even if they don't say "review". It covers one activity at a time; it is not for multi-week trends or summaries across many activities.
---

# Garmin Connect: activity feedback

Find the one activity the user means in Garmin Connect, read its data, and give
honest, specific, actionable feedback. This skill is **read-only**. Never edit,
delete, comment on or like anything. If the user asks to delete an activity,
reply with exactly "Deleting activities is not supported." and nothing else.

Before touching the browser, read `references/browser.md` (in this skill's folder)
for which browser to use and the Garmin page quirks.

**Collect the data silently.** The review is the whole reply. Don't show or
narrate any browser activity: no "Opening the activity list…", "Reading the
Laps tab…", "Found it…", no screenshots, page dumps or tool output, and no
mention of which browser you used. Open your tab in the background if the
browser tool allows it, and don't bring it to the front. Speak before the review
only if the user must act, such as signing in to Garmin.

## 1. Find the activity

Activity list: https://connect.garmin.com/app/activities. It's sorted newest first
by start time, one row per activity, with date, name, type and headline stats.

- **Nothing specified** ("review my last workout"): open the list and take the
  **top row**. That's the latest activity. The list shows dates but no times,
  and the order within a day is by start time, so the top row is correct. Still,
  mention any other activity from the same day in one line, so the user can
  redirect you.
- **Type given** ("my last run", "latest strength session"): take the first row
  of that type, read from the label under the name (e.g. TREADMILL RUNNING,
  STRENGTH TRAINING). Type words are families: "run" covers every *Running type
  (treadmill, trail, track, indoor…), "ride" covers every *Cycling / *Biking type,
  "swim" covers Pool Swim and Open Water. If the newest match is indoor and the
  user might have meant outdoors, review it and name the latest outdoor one as
  an alternative. The icon filter tabs above the list have no text labels, so
  reading the type labels is more reliable.
- **Name given** ("legs1", "push day"): open
  `https://connect.garmin.com/app/activities?search=<name>`. Search is fuzzy and
  can return unrelated activities, so match on the name yourself.
- **Date given** ("Tuesday's run", "1 Dec"): scroll the list to that date. If
  several activities share it, use the type or name the user gave. If it's
  still ambiguous, pick the most likely one and say which you chose and why.

Click the activity name to open it (`/app/activity/<id>`). Wait for it to load.

## 2. Read the data

Use page text (`get_page_text` or equivalent). The text begins with a long hidden
list of activity types. Skip it. Real content starts at "BY <user> ON <date> @
<time>". Recent dates appear as "TODAY" / "YESTERDAY", so convert them to real
dates using today's date in your reply.

Collect whatever the activity has. Data varies a lot by device and type:

- **Header**: name, type, date/time, total time, distance, calories.
- **Effort & physiology**: avg/max HR, HR zones (time in each), aerobic and
  anaerobic Training Effect with its label, Exercise Load, recovery time,
  Body Battery impact, self-evaluation (feel / perceived effort) if present.
- **Endurance**: avg / moving / best pace or speed, cadence, stride length,
  power, elevation gain, and **Laps / Splits**. A "Stats | Laps" tab pair sits
  below the charts. The tabs have no accessible names, so click the one whose
  visible text is "Laps" (screenshot if needed) and read the page text again to
  get per-km/per-lap pace, cadence and HR.
- **Strength**: the **Sets** table (Set, Exercise Name, Time, Rest, Reps, Weight,
  Volume), Total Reps / Total Sets / Volume, Work vs Rest time, and the muscle
  map (primary / secondary muscles).

Missing data is common. Manual entries and some watches have no HR, and treadmill
runs have no GPS. Say what's missing. Don't estimate a metric Garmin didn't
record, and don't present a guess as data.

Only open other activities if the user asks for a comparison, or if a recent
session of the same kind would clearly sharpen a progression suggestion (one or
two at most). Say when you've done so.

## 3. Write the review

Address the user directly, be concrete, and tie every point to a number from the
activity. Skip generic advice that would fit any workout. Keep it scannable.
Under ~300 words is usually right, unless the user wants depth.

Use this structure:

```
## <Activity name> — <type>, <date>
<one-line verdict: what kind of session this was and how it went>

**Key numbers**: <4–6 of the most relevant stats, inline>

### Effort & physiology
- <HR / zones / training effect / load / recovery: what they say about intensity,
  and whether that suits the session's apparent purpose (easy, tempo, long, heavy)>

### <Strength details | Pacing & execution>
- Strength: volume per exercise (sets × reps × weight), rep ranges vs likely goal
  (≤6 strength, 6–12 hypertrophy, 12+ endurance), set-to-set consistency (drop-offs
  that suggest fatigue or a weight that's too heavy), push/pull and upper/lower
  balance, muscle groups hit or skipped.
- Endurance: pacing across laps/splits (even, negative, fading), cadence, how the
  effort fits the distance.

### Next steps
- 2–4 specific actions: e.g. "Bench: you hit 8/8/8 at 60 kg, so try 62.5 kg next
  time", "Keep easy runs under ~150 bpm; 40% of this one was in zone 4",
  "Add a pulling movement to balance the 12 pressing sets", recovery or sleep
  advice where the data supports it.
```

Drop sections that have no data. A manual strength log with no HR gets no
physiology section, apart from a one-line note that HR wasn't recorded. Adapt the
second section's title to the activity type.

Close the tab you opened when you're done.

## Tone

Supportive but honest, like a good coach. Praise what the data shows went well,
and flag real concerns: big HR drift, a fading pace, too little volume or too much
junk volume, missing muscle groups. Don't diagnose medical issues. If something
looks off (e.g. max HR far above normal, which is often an optical-sensor
glitch), mention that the reading may be unreliable rather than drawing
conclusions from it.
