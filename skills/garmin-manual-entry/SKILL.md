---
name: garmin-manual-entry
description: Log a workout to Garmin Connect as a manual activity by driving the Garmin Connect website in a browser. It fills in name, activity type, date/time and duration, and for strength training adds every exercise set (exercise, reps, weight) to the same activity. Use this whenever the user wants to add, log, record, enter or save a workout, run, gym session, lift or any activity to Garmin or Garmin Connect, including shorthand like "log today's push day: bench 3x8 @60" or "add a 30 min yoga session to garmin yesterday 7am", even if they don't say "manual".
---

# Garmin Connect: manual activity entry

Create an activity at https://connect.garmin.com/app/activity/manual from what the
user describes. For strength training, attach every set to that same activity.

## Never delete activities

This skill only **creates** activities and edits the one it just created. Never
delete a Garmin activity, even if the user asks, the page suggests it, or it
looks like a duplicate or a mistake. Deletion is permanent, removes the data
from the user's devices too, and a wrong guess can destroy months-old records.
Instead, give the user the activity link and tell them to delete it themselves
(gear icon → Delete on the activity page). If your own run created a wrong or
duplicate entry, fix it in the edit view, or report it with its link.

The only exception is evaluating this skill: activities created during a test
run, with names marked as test data (e.g. "EVAL … - delete me"), may be deleted
in that same session, and only when the person running the evaluation
explicitly asked for test cleanup. Confirm each one's name and id before
deleting.

Before touching the browser, read `references/browser.md` (in this skill's folder).
It says which browser to use and covers Garmin-specific habits. The most
important one: **press Tab after typing in a field before clicking Save, or Garmin
drops the value.**

## 1. Collect the details

Required for every activity:

| Field | Notes |
|---|---|
| Activity name | Free text. |
| Activity type | Must match one of Garmin's types (see list below). Map loosely: "gym"/"weights"/"lifting"/"leg day"/"push day" or any list of lifts → Strength Training, "run" → Running, "treadmill" → Treadmill Running, "spin" → Indoor Cycling. |
| Date and time | Start time. Resolve relative dates ("yesterday", "this morning") against today's date. Garmin rejects future dates. |
| Duration | h:mm:ss. |

Also required **for Strength Training**: every set, as exercise name + reps + weight.
A bodyweight set has no weight. Leave weight empty.

Optional, if the user gives them: distance (with unit), calories (Garmin
auto-calculates calories from duration if left alone), avg/max HR, notes, privacy,
event type.

If a required item is missing, ask for all missing items in **one** message, then
continue. Don't invent a time or duration. If the user gave everything, go
straight through and save without asking for confirmation. The user's message
is the instruction, and the verify step (section 4) catches mistakes. Ask first
only if something is genuinely ambiguous (such as a weight with no clear
exercise), or if the user asked to see a summary before saving.

### Reading strength shorthand

Expand shorthand into one row per set, in the order performed:

- `bench 3x8 @60` → 3 sets × 8 reps × 60 kg
- `squat 60x10, 70x8, 80x6` → three sets with those weight × reps pairs
- `pull-ups 3x10` → 3 bodyweight sets of 10
- `DB curl 2x12 @12.5` → 2 sets × 12 reps × 12.5 kg

**Weights default to kg** when no unit is given. If the user says lbs/lb, convert to
kg (× 0.4536, round to 0.5) unless the Garmin form shows `lbs` as its unit, in which case
enter the pounds as given. Look at the unit label next to the weight box.
Decimals like 22.5 are accepted.

## 2. Create the activity

1. Open https://connect.garmin.com/app/activity/manual and wait for "Add a Manual
   Activity".
2. **Activity Name**: type it into "* Activity Name".
3. **Activity Type**: a custom dropdown (not a native `<select>`), with Running
   selected by default. Click it, then click the matching item in the
   "Select one ..." menu. Neither shows up in an "interactive only" element
   listing, so locate the item by its text (e.g. `find "Strength Training"`) or
   from a screenshot. Picking Strength Training swaps the form (Distance
   disappears; calories become auto-filled).
4. **Date**: already set to **today**, so skip this step for today's workouts.
   Otherwise click "Pick Date" to open a calendar. It's Monday-first, the current
   month shows, and future days are disabled. Use `<` to go back months, then
   click the day. The day cells also don't appear in an interactive-only
   listing, so use a screenshot. Read the field back to confirm. It shows the
   account's locale format (e.g. DD/MM/YYYY), so don't assume US order.
5. **Time**: click "Pick Time", select all (Ctrl/Cmd+A), type e.g. `6:40 PM`, then
   press Tab. Any minute works. The 15-minute dropdown is only a suggestion.
6. **Duration**: three boxes labelled hours / minutes / seconds. Select each and
   type the number, then Tab out.
7. Optional fields: Distance + unit select (km/mi/m/yd), Calories, Privacy select
   (leave the default unless asked), Event Type, Notes. "Add More Data" reveals
   Avg HR / Max HR.
8. Click **Save** at the bottom. On success the app navigates to
   `/app/activity/<id>`. Note the id. If it stays on the form, read the page for
   a validation message, fix it, and save again.

For non-strength activities you're done. Go to step 4. Some types show an empty
placeholder table after saving (Yoga shows "Choose a Pose", Strength shows
"Choose an Exercise"). Leave it alone unless the user gave poses or sets.

## 3. Add strength sets (Strength Training only)

The manual form has no exercise fields. Sets are added **after** saving, in the
activity's edit view.

1. Open `https://connect.garmin.com/app/activity/manual/<id>/edit`. Wait for the
   edit view: a sets table plus Save / Cancel at the top right. The activity page
   shows one placeholder "Choose an Exercise" row, but the edit view starts with
   **no rows**.
2. For each set, in order:
   1. Click **Add a Set**. A new blank row appears at the bottom. It doesn't
      copy the previous row, so fill everything.
   2. In that row, click the **Choose an Exercise** dropdown. A search box opens
      over a list of ~1,600 exercises.
   3. Type a specific search term ("bench press", "romanian deadlift", "lat
      pulldown"). The results show a "Recent" group first, then all matches A–Z,
      so the same exercise can appear twice. Either copy is fine.
      Pick the closest match. Prefer an exact name, and use the equipment the
      user mentioned (barbell / dumbbell / cable / machine). If the user just
      said "bench", choose "Barbell Bench Press". Garmin's names can differ from
      gym slang (e.g. "dips" is "Body-weight Dip"), so read the result list instead of
      expecting a fixed name.
      If nothing fits, choose the closest match and mention the substitution in
      your report.
   4. Click the row's **Reps** box, type the number, press Tab.
   5. Click the row's **Weight** box, type the number, press **Tab**. For
      bodyweight exercises Garmin fills in "Bodyweight" by itself, so leave it.
   Leave Time and Rest at 0:00 unless the user gave them.
   Rows shift as sets are added, so re-find each row's elements after every
   Add a Set.

   **Speed:** this is the slow part (about 2 round trips per set). If your
   browser tool can batch several actions in one call (e.g. `browser_batch`),
   group them per set: [Add a Set → open the new row's chooser → type the search]
   in one call, then [click the match → Reps + Tab → Weight + Tab] in the next.
   For a repeated set (3×8 @60), the search term is the same each time, so don't
   re-read the whole page between sets. Just confirm the row afterwards.
3. Before saving, read the table back and check it against the user's list:
   row count, exercise, reps and weight on every row.
4. Make sure focus is out of the last field (press Tab), then click **Save**
   (top right). The page returns to `/app/activity/<id>` and shows a muscle map.

For long workouts (15+ sets), work through one exercise at a time and check the
table every few rows, so a mistake doesn't spread.

## 4. Verify and report

1. On `/app/activity/<id>`, read the page text. Skip the long activity-type list
   at the top. Check the name, type, date/time, duration and, for strength, the
   **Sets** table (Set / Exercise Name / Reps / Weight / Volume) against what the
   user asked for. The header shows relative dates ("TODAY @ 7:15 AM",
   "YESTERDAY @ 6:00 PM"). Privacy isn't in the page text. The icon left of the
   gear at the top right shows it: a padlock means Only Me. Click it to see the
   selected level if you need to confirm.
2. If anything is wrong or missing, such as a weight showing `--`, open the edit
   view, fix it (remember Tab before Save), and verify again. Don't report
   success until the saved page matches.
3. Close the tab you opened.
4. Send the reply in the format below (section 5).

## 5. Reply format

Keep the reply short. Say the activity was created, then give the overview, and
for strength the exercise table. Leave out progress narration, the browser used,
step-by-step notes, totals and volume, PR banners, and offers of further help.
Use the values **as saved in Garmin** (from the verify step), not the user's
wording.

```
Activity created.

**Activity Overview**

* Name: <name>
* Activity Type: <Garmin activity type>
* Date: <Mon D, YYYY>[ (Today) | (Yesterday)]
* Time: <hh:mm AM/PM>
* Duration: <e.g. 40 minutes | 1 hour 5 minutes | 32 minutes 30 seconds>
* Activity Link: https://connect.garmin.com/app/activity/<id>
```

For **Strength Training**, add this table after the overview, with one row per
exercise in the order performed:

```
| Exercise | Garmin Match Exercise | Sets | Reps / Set | Weight |
|---|---|---|---|---|
| bench | Barbell Bench Press | 3 | 8 | 60 kg |
| goblet squat | Goblet Squat | 3 | 12 / 10 / 8 | 16 / 20 / 24 kg |
| dips | Body-weight Dip | 2 | 12 | Bodyweight |
```

- **Exercise**: the user's own name for it, as they wrote it.
- **Garmin Match Exercise**: the exercise chosen in Garmin. This column is how
  the user sees any substitution, so don't explain it anywhere else.
- **Reps / Set** and **Weight**: one value if every set is the same. Otherwise
  list the values per set, separated by " / ".
- If the user gave pounds, show the saved kg with the original in brackets,
  e.g. `27.5 kg (60 lb)`.

Add one line under the overview only if something still doesn't match the
request after you tried to fix it (e.g. "Set 3 weight could not be saved."). The
user needs to know. Otherwise add nothing.

## Activity types available in the manual form

Running: Running, Canicross, Indoor Running, Obstacle Course Racing, Street Running,
Track Running, Trail Running, Treadmill Running, Ultra Running, Virtual Running ·
Cycling: Cycling, BMX, Cyclocross, Downhill/Enduro/Mountain Biking, eBiking,
eMountain Biking, Gravel/Unpaved Cycling, Handcycling, Indoor Cycling, Recumbent,
Road, Track, Virtual Cycling · Gym: Gym & Fitness Equipment, Bouldering, Indoor
Cross Country Skiing, Dance Fitness, Elliptical, HIIT, Cardio, Indoor Climbing,
Indoor Rowing, Jump Rope, Mobility, Pilates, Stair Stepper, **Strength Training**,
Yoga · Swimming: Swimming, Pool Swim, Open Water Swimming · Walking: Walking, Casual
Walking, Speed Walking · Hiking, Rucking · Winter, water, team and racket sports
(e.g. Resort Skiing, Kayaking, Rowing, Surfing, Basketball, Cricket, Soccer/Football,
Badminton, Padel, Pickleball, Squash, Tennis) · Other: Boxing, Breathwork, Golf,
Meditation, Mixed Martial Arts, Rock Climbing, and more.

If the user's type isn't obviously in this list, open the dropdown and read it.
The list can change.

## Example

User: "log today's gym session to garmin, called Push A, 6:30pm, 50 min. bench 3x8 @60, OHP 70x... no wait OHP 3x10 @30, dips 2x12"

→ Name "Push A", Strength Training, today 6:30 PM, 0:50:00. Then 8 sets: Barbell
Bench Press 8×60 kg ×3, Overhead Press (barbell) 10×30 kg ×3, Body-weight Dip 12 ×
bodyweight ×2. The user corrected themselves mid-message, so use the last value they gave.
Save, verify, and reply in the section 5 format, with three table rows (bench,
OHP, dips).
