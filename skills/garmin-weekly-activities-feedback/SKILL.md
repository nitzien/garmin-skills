---
name: garmin-weekly-activities-feedback
description: Weekly training review from Garmin Connect. It reads every activity and the daily step counts for the last 7 days (including today) or for last week (Monday to Sunday), then gives sectioned, honest feedback on Strength training, Cardio, Other activities and Steps. Each section has a date-wise table, what went well, and what to improve, and the review congratulates any personal records. Use this whenever the user asks how their week went, wants a weekly summary, review, recap or report of their training, workouts, steps or activities on Garmin, or says things like "review my last 7 days", "how was last week on garmin", "weekly feedback", even if they don't say "weekly". For feedback on one single activity use garmin-activity-feedback instead.
---

# Garmin Connect: weekly activities feedback

Review all of the user's training in one period: daily steps plus every
activity. Give a sectioned report with tables and specific, honest feedback.
This skill is **read-only**. Never edit, delete, comment on or like anything, and
never click Accept / Discard on personal records. If the user asks to delete an
activity, reply with exactly "Deleting activities is not supported." and nothing
else.

Before touching the browser, read `references/browser.md` (in this skill's folder)
for which browser to use and the Garmin page quirks.

**Collect the data silently.** The report is the whole reply. Don't show or
narrate any browser activity: no progress messages, screenshots, page dumps or
tool output, and no mention of which browser you used. Open your tab in the
background if the browser tool allows it, and don't bring it to the front.
Speak before the report only if the user must act, such as signing in to Garmin.

## 1. Decide the period

Work out today's date and weekday, then:

| User says | Period |
|---|---|
| "last 7 days", "past week", "this past week" | Today and the 6 days before it (7 days, today included). |
| "last week", "previous week" | The most recent **completed** Monday–Sunday. If today is Sunday, that's the week ending today only if the user clearly means it. Otherwise use the week before. |
| "this week" | Monday of the current week up to today. |
| Unclear ("my week", "weekly review") | Last 7 days including today. |

State the period at the top of the report with real dates (e.g. "Sat 29 Nov – Fri
5 Dec 2026"). When today is included, note that today may still be in progress.

## 2. Collect the data

### Steps
1. Open `https://connect.garmin.com/app/steps/<last-day-of-period YYYY-MM-DD>/1`.
   This is the 7-day view ending on that date. Wait for it to load and check the
   date range shown ("29 Nov - 5 Dec") matches the period.
2. Page text gives **Total Steps**, **Total Distance**, **Avg Daily**, and per day
   "`<date> <percent>% of <goal>`". Two traps:
   - The percentage is rounded, so a miss can show as "100%" (8,533 of 8,569).
     Decide hit or miss by comparing actual steps with the goal, never from the
     percentage.
   - "Avg Daily" leaves out today when today is in the window. Compute your own
     average over the days in the period and use that.
3. Get the exact daily counts by hovering each of the 7 bars. The tooltip shows
   "Actual: 8,533 / Goal: 8,569". Hover low in each bar, just above its weekday
   label. The chart redraws after the first hover, so take a fresh screenshot
   before you aim at the others, and zoom into the chart to read the small
   tooltip. Batch the hovers if your tool allows it. If hovering isn't possible,
   use percent × goal, mark those values "≈", and don't call a day at 99–101% a
   hit or a miss.
4. For "this week" (fewer than 7 days), use the same view and keep only the
   days in the period.

### Activities
1. Open `https://connect.garmin.com/app/activities` (newest first). Read the page
   text. Each row is: date, name, TYPE, then headline stats (distance / time /
   pace / ascent / HR for cardio; sets / time / HR / calories for strength).
2. Collect every row whose date falls in the period. Scroll down until you pass
   the period's first day. The list loads more as you scroll.
3. Get each activity's id. The list's page text has no links, so read the row
   links instead: click the activity name, use `find "<name> link"`, or run the
   activity-links snippet in `references/browser.md` (one call for the whole
   list).
4. Open each **Strength Training** activity (`/app/activity/<id>`) and read its
   Sets table (exercise, reps, weight, volume) plus the totals. You need these for
   exercise mix and volume. Each page's text starts with a long activity-type
   menu, so use the Sets-table snippet in `references/browser.md` if you can run
   JavaScript, and read pages one at a time (batched reads get cut off). Sets
   with no weight logged show "--": count them, but note them. Don't open
   cardio activities. The list row has what the table needs.
5. Classify each activity:
   - **Strength**: Strength Training.
   - **Cardio**: every Running, Cycling/Biking and Swimming type, plus Walking,
     Hiking, Rucking, Elliptical, Indoor Rowing, Rowing, Stair Stepper, HIIT,
     Cardio, Jump Rope, Indoor Cross Country Skiing.
   - **Others**: anything else, e.g. Yoga, Pilates, Mobility, Breathwork,
     Meditation, team, racket and other sports.

### Personal records
1. Open `https://connect.garmin.com/app/personal-records`. Only one tab shows at
   a time, and it may not open on Steps. Click each of **Steps**, **Running**,
   **Cycling**, **Pool Swimming** and **Strength**, and read its text. Note
   every record whose date falls in the period, e.g. "Dumbbell Bench Press
   12.5kg · push 1 · Nov 30, 2026". The Steps tab's "Current Goal Streak" is
   also worth a line if it's long.
2. A record marked NEW with Accept / Discard is pending. Mention it only if its
   date is inside the period. Never click Accept or Discard.
3. Also count any "New Personal Record" banner you saw on the strength pages you
   opened. The PR medal in the activity list is an image without text, so don't
   rely on it.

## 3. Write the report

The report is the whole reply: no lead-in such as "Reading steps first…", "Got
all six sessions…" or "Opening the PR page…".

Use the four sections below, in this order: **Strength training**, **Cardio
training**, **Others**, then **Steps** last. **Strength training** and **Steps**
always appear. If there was no strength training, keep the section and say so,
because that's feedback in itself. **Cardio training** appears only if there were
cardio activities. **Others** appears only if there were other activities. Each
activity goes in exactly one section. Notes on recovery and load across the week
go as bullets in the section they affect most, or as one short **Recovery**
paragraph before Steps.

```
# Weekly feedback: <Ddd D Mon> – <Ddd D Mon YYYY> (<last 7 days | last week>)

<1–2 sentence verdict for the whole week, with the numbers that matter most:
e.g. "6 activities, 4h 10m: 3 strength, 3 runs; steps goal hit 6/7 days.">

## Strength training
| Date | Activity | Duration | Sets | Main exercises (top set) | Volume |
|---|---|---|---|---|---|
| Mon 30 Nov | push 1 | 35:00 | 18 | DB Bench Press 12.5 kg×10, ... | 2,340 kg |

**What went well**
- ...
**What could be improved**
- ...

## Cardio training
| Date | Activity | Type | Distance | Duration | Avg pace/speed | Avg HR |
|---|---|---|---|---|---|---|

**What went well** / **What could be improved** (same format)

## Others
| Date | Activity | Type | Duration | Key detail |
|---|---|---|---|---|

**What went well** / **What could be improved** (same format)

## Steps
| Date | Steps | Goal | % of goal |
|---|---|---|---|
| Mon 30 Nov | 8,533 | 8,569 | 99.6% ✗ |
...
**Total** 84,949 · **Avg** 12,136/day (your own average over the period) · **Distance** 67.7 km

**What went well** / **What could be improved** (same format)
```

Use `--` in a table cell when Garmin didn't record a value, such as HR on manual
entries. Never estimate a missing metric.

### Personal records
Congratulate every PR from the period inside its section, as the first bullet
of "What went well". Name the record, value, activity and date, e.g. "🏆 New PR:
Dumbbell Bench Press 12.5 kg in *push 1* (30 Nov). Congratulations!" If a PR
is pending (NEW, Accept / Discard), say it's waiting for the user to accept on
the Personal Records page.

### How to write the good / improve points

This is the part that matters. Every bullet must point to **specific data from
this week** and say what it means. Two or three bullets per list is normal, and
four is the maximum. Be critical and honest. A week with real problems should
read like it. Skip anything that would apply to any week ("stay consistent", "keep
hydrated", "listen to your body").

Look for things like:
- **Steps**: days under goal and their pattern (e.g. both weekend days at 11–19%),
  gaps between the highest and lowest day, whether activity days hide very
  sedentary days, the goal-streak state.
- **Strength**: muscle-group balance across sessions (push vs pull vs legs; a
  missing legs day; 12 pressing sets vs 4 pulling), weekly sets per muscle group,
  rep ranges vs likely goal, weight progression vs the earlier session of the
  same name within the week (or the PR page), sessions so short or low-volume
  they barely count, and exercises repeated without progression.
- **Cardio**: total distance/time, easy vs hard balance (pace and HR spread),
  a long session or not, pace trend across runs, back-to-back hard days, cadence,
  and missing HR making intensity impossible to judge.
- **Recovery and load across sections**: e.g. heavy legs the day before the
  longest run, 5 days in a row of training with no rest day, or the reverse:
  several empty days.

Good: "Pulling got 6 sets all week vs 22 pressing sets (push 1 + push 2). Add a
row or pulldown to every push day, or schedule pull 2 before Friday."
Bad: "Try to keep a good balance between muscle groups."

Keep the whole report scannable. Tables carry the data and bullets carry the
judgement. Don't repeat table numbers in prose unless the point needs them.

Close the tab you opened when you're done.
