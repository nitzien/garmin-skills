# Choosing and using a browser for Garmin Connect

Garmin Connect has no public MCP server or simple API, so these skills drive the
Garmin Connect website in a browser. The user must already be signed in. Never
type their Garmin password yourself. If a sign-in page appears, ask them to sign
in and tell you when they're done.

## 1. Pick a browser (in this order)

Work out which browser tools exist in the current agent before doing anything
else. Tool names differ by host, so match on what the tools *are*, not on one
exact name.

1. **The user's real Chrome, through an extension or DevTools bridge.** Prefer
   this because it already has the user's Garmin sign-in.
   - Claude Code / Claude desktop: **Claude in Chrome**, tools named
     `mcp__claude-in-chrome__*` (`tabs_context_mcp`, `navigate`, `computer`,
     `find`, `read_page`, `get_page_text`, `form_input`). If they are deferred,
     load them all in one ToolSearch call first.
   - OpenCode and other MCP hosts: a Chrome MCP attached to the user's Chrome
     (for example `chrome-devtools` MCP tools such as `navigate_page`,
     `take_snapshot`, `click`, `fill`, or a Playwright MCP connected to an
     existing Chrome profile).
   If a call says the extension isn't connected or gets no reply, treat that browser as
   unavailable and move on. Don't keep retrying.
2. **Otherwise, the host's built-in browser.**
   - Claude desktop app: the built-in browser pane (`mcp__Claude_Browser__*`).
   - Antigravity: its built-in browser / browser subagent.
   - Any other agent: whatever browser or Playwright tool it ships with.
   A built-in browser may not be signed in to Garmin yet. Open the page, and if
   you see a Garmin sign-in page (host `sso.garmin.com`), ask the user to sign in
   there.
3. **No browser at all:** tell the user these skills need a browser tool and
   name the options above. Don't guess Garmin data.

Mention the browser only when you have to ask the user something about it (sign-in, connecting the extension). Otherwise keep it out of the reply.

## 2. Working habits that matter on Garmin Connect

- **Open your own tab.** Don't take over a tab the user is using. Close the tabs
  you opened when you're done.
- **Wait for the app to load.** Garmin Connect is a single-page app. After
  every navigation it shows a blank page or spinner for 2–5 seconds. Wait,
  then check again before concluding something is missing.
- **Prefer element references over pixel coordinates.** Use `find` / `read_page`
  / accessibility snapshots to get refs for inputs and buttons. Row positions
  shift as sets are added, so coordinates go stale fast.
- **Leave each input before saving.** Garmin only commits a typed value when
  the field loses focus. Press `Tab` after typing into any field (especially
  the last one you edit) before clicking Save. Otherwise the last value is
  silently dropped. This was observed for set weights.
- **Read with page text.** `get_page_text` (or equivalent) is the cheapest way
  to read an activity. On activity pages the text starts with a long list of
  every activity type (Running, Canicross, … Wingsuit Flying). That's a hidden
  menu, so skip past it to the real content, which starts after "BY <user> ON …".
- **Avoid native `alert`/`confirm` dialogs.** Garmin uses in-page modals, which
  are fine to click.
- **Never delete activities.** These skills only read or create. Deletion is
  permanent and also wipes the activity from the user's devices. Point the user
  to the gear icon → Delete instead. The one exception is cleaning up test
  activities made while evaluating these skills (see garmin-manual-entry).
- **Don't call Garmin's internal JSON endpoints.** They need auth tokens the
  page holds privately, and they return 403 or empty bodies. Read the
  page instead.

## 3. Useful URLs

| Purpose | URL |
|---|---|
| Home | https://connect.garmin.com/app/home |
| Activity list (newest first) | https://connect.garmin.com/app/activities |
| Activity list filtered by name | https://connect.garmin.com/app/activities?search=<url-encoded text> |
| New manual activity | https://connect.garmin.com/app/activity/manual |
| One activity | https://connect.garmin.com/app/activity/<id> |
| Edit a manual activity (sets, etc.) | https://connect.garmin.com/app/activity/manual/<id>/edit |
| Daily steps, 7 days ending on a date | https://connect.garmin.com/app/steps/<YYYY-MM-DD>/1 |
| Personal records (Steps, Running, Cycling, Pool Swimming, Strength tabs) | https://connect.garmin.com/app/personal-records |

## 4. Optional JavaScript helpers (read-only)

If your browser tool can run JavaScript in the page (e.g. `javascript_tool`,
`evaluate_script`), these one-liners save many page reads. They only read the
page. Without JavaScript, use page text and `find` instead.

**Activity names and ids on the activity list** (`/app/activities`):

```js
[...document.querySelectorAll('a[href*="/activity/"]')].map(a => a.innerText.trim() + ' | ' + a.getAttribute('href')).filter(s => /\/activity\/\d+/.test(s)).join('\n')
```

**Header and Sets table of one strength activity** (`/app/activity/<id>`), without
the activity-type menu:

```js
(() => { const t = document.body.innerText; const h = t.indexOf(' ON '); const i = t.indexOf('Set\tExercise Name'); const j = t.indexOf('Photos', i); return t.slice(h - 20, h + 120) + '\n---\n' + (i < 0 ? 'no sets table' : t.slice(i, j)).replace(/\n\s*\n/g, '\n').replace(/[ \t]+/g, ' '); })()
```
