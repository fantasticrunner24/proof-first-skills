# Simulator proof for rail work

The simulator Duo is 951 × 669 pt unfolded landscape and cannot fold. Run on invented data, dark and light. Also run app-resizability's Duo acceptance checks; this list adds the rail-specific ones.

## Driving the simulator

- Taps are in points. Screenshots display 2000 px wide: point = displayed px × 0.4755.
- The first tap after a screen change is often dropped. Screenshot again, then retry the tap.
- Wait 2 s after a tap that opens or closes a sheet.
- Drag and drop (SwiftUI `.draggable`, e.g. a task onto a day in a week strip): `touch_path` with a 1000 ms hold, a 500 ms small move, then 100 ms steps. A shorter hold snaps back. Before calling a drag broken, read the code for its drop targets: a row that is not a drop target looks the same as a failed gesture.
- Folded stand-in (narrow layout, tabs back): `xcrun simctl ui <UDID> content_size accessibility-extra-extra-extra-large`; back to wide: `content_size large`.
- Before the session, name one pushed page with a system Back that sample data can reach (the route the edge-swipe unit test pushes) and write down its tap path; with sample data most links open sheets, not pages.
- If `simctl io screenshot` stalls while another simulator runs a test suite, use the simulator tool's own screenshot and copy its saved PNG into evidence.

## Checks

1. Landscape closed: no tab buttons on the rail, toggle at the rail top. Open: sidebar 240 pt, content pushed beside it (push mode), rail unchanged. Toggle frame identical open and closed. `railInset` ≥ 44 with tabs hidden.
2. Every sidebar row lands on its screen; rows work in push mode (gesture mask). Open an item page that has bar buttons with the sidebar closed and pushed, and compare the status-bar strip against the pre-change build: the buttons must still show.
3. A destination page: no system Back, toggle alone at the rail top, pill under it, its actions work (menu opens).
4. Choosing another destination while one shows replaces it; the section header pops to root; the current row is highlighted.
5. Deeper page: header Back works, no rail tab buttons.
6. Sidebar state survives rotation and relaunch, with no animation on restore.
7. Folded stand-in: system Back, toolbar items and tab bar exactly as before; no sidebar, no toggle.
8. Reduce Motion: fades only (frame sheet below).
9. Unfolded portrait: no rail, so the old layout shows (unless the owner chose a sidebar there too).
10. Input-dependent mode (SKILL.md section 5). Tap toggle → screenshot shows content reflowed, no dim. Then a slow `touch_path` from x ≈ 6 pt to past halfway on a root page → mid-drag screenshot shows a partial sidebar; end screenshot shows content unmoved and dimmed, rail undimmed. Repeat releasing before halfway (springs shut) and with a fast short flick (opens). On a page with Back, the same swipe pops and the sidebar stays shut. Tap the toggle during a peek → dim gone, content reflowed. Relaunch after a peek → closed.
    Simulator limit: a drag starting within 4 pt of the edge is the system edge gesture, and synthetic drags do not reproduce finger velocity or the back-swipe conflict. Report commit feel, back-swipe conflict and VoiceOver as **unproven until tried on the real phone**.

## Reduce Motion frame sheet

A screenshot cannot show a slide. Record the open/close, drop duplicate frames, tile what is left: a fade shows only end states, a slide shows in-between offsets.

```bash
xcrun simctl io <UDID> recordVideo --display=3 --codec h264 --force rm.mp4 &   # the Duo has 2 displays: without --display, recordVideo fails "Cannot choose between 2 displays" and `simctl io screenshot` fails "Invalid argument"; 3 was the inner display here, check yours
# Run the recorder as one tracked background Bash task (a recorder started in a shell that ends dies): sleep inside the task, then `kill -INT`.
REC=$!
# open and close the sidebar a few times with Reduce Motion on
kill -INT $REC; wait $REC
ffmpeg -loglevel error -i rm.mp4 -vf "mpdecimate,scale=400:-1,tile=6x4" -frames:v 1 -fps_mode vfr rm-sheet.png
```

Raise the tile grid if there are more distinct frames than cells. Send the sheet with the screenshots.

## Evidence

Name files by round and check (`fix1-02-project-pill-push-dark.png`), save them in the repo's evidence folder before announcing them, and show the owner the screenshots themselves.
