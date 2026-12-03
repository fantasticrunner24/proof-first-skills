---
name: duo-side-rail
description: "Use when a SwiftUI app on the foldable iPhone Duo puts its own controls in the unfolded right-hand side rail (siderail): a rail toggle, a Todoist-style nav sidebar on iPhone Duo, page actions next to the rail, or when vertical controls collide with Back, the system toolbar pill jumps when Back is hidden, or a second toolbar item opens a new top bar. Covers rail detection, overlay placement, route-based one-level navigation, the app-drawn rail pill, push vs over sidebar modes (tap the toggle to push, swipe from the left edge to peek over), motion and Reduce Motion, and simulator proof. Use it even when the request only says 'Duo side rail', 'rail toggle' or 'sidebar like Todoist on the Duo'. Also covers web apps: a nav drawn in the rail by a Home Screen web app (PWA) or Capacitor wrapper via env(safe-area-inset-*), why Safari shows no rail nav, and the zero-inset top blur. Not for general resizability or API migration (app-resizability), or iPad/Mac sidebars."
---

# Duo side rail: app controls, nav sidebar, rail pill

Proven on one shipping SwiftUI app (iOS 27 SDK, iPhone Duo simulator, 2026-11-22). Read first:
- Apple's `app-resizability` skill (exported from Xcode), `references/iphone-duo.md`, for Apple's Duo guidance (system bars, safe areas, poses, acceptance checks). This skill does not repeat it.
- Apple's default is to keep system bars and not draw a custom sidebar. This skill is for the case where the owner has **chosen** a Todoist-style layout on the unfolded Duo. If nobody chose that, use app-resizability and stop here.

## 1. Know the rail before you place anything

- Unfolded landscape, the right column is a **system safe-area column**: clock, Wi-Fi/sync ring, and the `TabView`'s tab buttons. It is not a view you own.
- Detect it: trailing `safeAreaInsets` ≥ 44 pt **while the layout is wide**. Measure on a background probe that ignores the keyboard:
  `Color.clear.onGeometryChange(for: CGFloat.self) { $0.safeAreaInsets.trailing } action: { railInset = $0 }.ignoresSafeArea(.keyboard)`; then `railToggle = wide && railInset >= 44`.
- `.toolbar(.hidden, for: .tabBar)` removes the tab buttons but **keeps the column**. That is how "rail holds controls only" works.
- Unfolded **portrait has no side rail** (horizontal bars, normal tab bar). Everything in this skill is off there.
- Folded / outer display, accessibility text sizes, Mac: keep the normal tabs and system bars. Gate every rail change on `railToggle`.

## 2. Put app controls in the rail

- Overlay on the root `TabView` (keep the `TabView` the whole body), `.overlay(alignment: .topTrailing)`, content `.padding(.trailing, 26).padding(.top, 108)`, `.frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topTrailing)`, `.ignoresSafeArea()`. Without `.ignoresSafeArea()` the overlay lands inside the content, not the rail.
- Keep the measured offsets in one place: `enum RailMetrics { trailing = 26, top = 108, pillTop = 160 }`. They were measured under the sync ring on the Duo; re-measure on any other device.
- 44 × 44 icon buttons, stacked 4 pt apart, no pill behind the root controls. The toggle uses the **same glyph open and closed** (`sidebar.left`) with a soft filled circle when open.
- **The toggle never moves.** Same frame on every screen, open or closed. A toggle that must stay put cannot live in a container that hides in one state.

## 3. Pushed pages: Back and toolbar items collide with the rail

On the unfolded Duo (iOS 27) a pushed `NavigationStack` page puts its **system Back** and its **`.primaryAction` toolbar pill** in the rail column too, right under your toggle. The obvious fixes fail:

| Attempt | What iOS does |
|---|---|
| Keep Back | Back sits under the rail toggle |
| Hide Back only | iOS moves the action pill **up** into Back's slot, under the toggle |
| Add a second toolbar item | A new top bar opens and pushes the header down |
| Move rail controls down | Toggle no longer in the same place on every screen |

**The fix ("Todoist way"), on the rail path only:**
1. Top-level destinations (lists, a project page) are **destinations, not pushes in spirit**: `.navigationBarBackButtonHidden(railTabsHidden)` and add no toolbar items; the sidebar is the way out.
2. Their page actions go in an app-drawn **`RailPill`** under the toggle (`RailMetrics.pillTop`): a vertical capsule of 44 × 44 icon buttons (edit, `Menu` for more, select/done). Hide it while selecting if the page swaps its actions then.
3. Pages **two levels deep** (e.g. settings under a list) hide the system Back and draw their own Back in the content header (`chevron.left` + "Back", `dismiss()`), via `.safeAreaInset(edge: .top)`.
4. Off the rail path, the same pages keep system Back and toolbar items unchanged.
5. Pass the rail state down with an environment value (`railTabsHidden`), and give every pushed page a tab-bar rule, or the rail tab buttons come back on pages that lack one: `.toolbar(railTabsHidden ? .hidden : .automatic, for: .tabBar)`. Use `.automatic`, not `.visible`, for the false branch on new sites.

## 4. Navigation: route-based, one level deep

- Replace `NavigationLink`s and per-page `isPresented` flags with one `@State var route: Route?` and one `.navigationDestination(item: $route)`. Rows become `Button { route = .project(p) }`. Works folded too (system Back pops it).
- Picking a sidebar destination **replaces** the current page (`route = .later` while a project shows), never stacks.
- A "go to root" trigger (an `Int` counter on the shared command object) sets `route = nil`, e.g. tapping the sidebar's section header.
- Publish the current page (`onChange(of: route, initial: true)`) so the sidebar **highlights the current destination** (filled row, semibold, `.isSelected` trait).

## 5. Push vs over: chosen by the input, then by width

Reference: Todoist on the Duo (owner's screen recording, 2026-11-22). Observed on screen, not measured in code. A generic Todoist-style prompt is not a plan until it is mapped onto the target app: list every sidebar-like surface it already has (rail, drawer, list pane, slide-over) and grep the project record for earlier width, rail and drawer decisions. Say which surface the new sidebar replaces, and do not bring back a layout the owner rejected (for example a push layout that narrows the content).

| Input | Mode | What is seen |
|---|---|---|
| Tap the toggle | **Push** (docked) | Content reflows narrower beside the sidebar, no dim. Tap again closes. Done in ~0.3 s. |
| Swipe in from the left screen edge | **Over** (peek) | Sidebar slides over the content, which does not move or reflow; visible content dims; the rail column stays undimmed. Sidebar appears progressively, consistent with following the finger. Closes by sliding back left. |

- Same pairing in unfolded landscape (951 pt) and unfolded upright (~669 pt, toggle in the top bar there). Width alone does not pick the mode, and over mode **is** reachable on the Duo: an edge swipe reaches it at any width.
- **Inferred, not proven:** commit rule (release past halfway, or predicted end past halfway; otherwise spring back); closing by swipe back *and* by tapping the dim (the recording shows only the slide); exact durations and curve; VoiceOver behaviour; anything folded (466 pt).
- Width still matters as a **floor for push**: push only if the content left over stays usable (window width − sidebar width − `railInset`). Todoist still pushes at ~669 (about 430 pt left; rows wrap and truncate). Below your floor a tap opens over mode instead. Folded is unobserved; default to over or no sidebar there.
- Window width = content width **+ `railInset`**. Measuring the content alone is a real bug: Duo landscape content is ~867 pt.
- Reflow push content with padding inside each pane container, passed down as an environment value; never pad or wrap the root `TabView`. Even at 0 it makes iOS stop placing the open pane's bar buttons (Close, More) in the status-bar strip, and root pages without bar buttons hide it.
- State is one enum, not two booleans: `closed / pushed / peeking`. Toggle tap while `peeking` → `pushed` (promote: drop the dim, reflow); while `pushed` → `closed`. An edge swipe while `pushed` does nothing. Picking a row closes a peek and leaves a pushed sidebar open.
- Persist only `pushed` vs `closed`. A peek never survives launch, fold or rotation.
- **Edge swipe opens the sidebar on root destinations only.** Any page that shows a Back (system or app-drawn, section 3) keeps the left edge for back. Never attach the open gesture above a `NavigationStack` that can pop.
- The swipe needs a second route for VoiceOver and Switch Control: the toggle. Never make the swipe the only way to anything.

## 6. Motion

- Open `.spring(duration: 0.35, bounce: 0)`, close `.spring(duration: 0.25, bounce: 0)`, through `withAnimation` only. Restored state at launch or unfold is not animated.
- Reduce Motion: nothing slides; sidebar, dim and pane fade (`.easeOut(duration: 0.15)`).
- Scope transactions: `.transaction(value: push) { if reduceMotion { $0.animation = nil } }`. A blanket `.transaction { … }` kills every Reduce Motion fade inside the tab.
- Drag on the sidebar: `.simultaneousGesture(drag, including: dragOn ? .all : .subviews)`. **`.none` disables every row button** in the sidebar.
- Keep per-frame drag state in `@GestureState` inside the sidebar, and its rows in a child view so drag frames do not re-evaluate them.

- Edge-swipe open: a narrow leading strip (~20 pt, a default, not measured) on root pages, horizontal-dominant drags only; the sidebar offset and dim opacity track the finger with animation off during the drag (`transaction.animation = nil`), spring on release.
- Reduce Motion: the edge swipe does not track. Past the threshold the sidebar and dim fade in (`.easeOut(duration: 0.15)`); nothing slides.

## 7. Sheets and focus

- Keep sheets out of views that vanish when the rail appears or disappears (the sidebar, rail overlay). Own the `@State` and `.sheet` at the root, outside `if railToggle`, and pass a closure down. Otherwise a fold or resize drops an open editor.
- VoiceOver focus on open/close: set the `AccessibilityFocusState` one run loop later (`Task { @MainActor in await Task.yield(); focus = … }`).
- The keyboard covers the rail's tab buttons. Any screen that raises it on appear (an autofocused search tab) keeps an exit inside the content: Cancel beside the field, or a Back on the rail above the keyboard. Check it with the keyboard up.

## 8. Prove it on the simulator

Recipe and commands: [references/proof.md](references/proof.md). Code shapes for each section: [references/code-patterns.md](references/code-patterns.md). Check the result against `criteria.md` in this folder.

## 9. Owner rules for this kind of work

- Show **real simulator screenshots**, never diagrams or mockups, when asking the owner to choose. Send screenshots as files.
- Toggle in the same place on every screen.
- Unfolded follows Todoist (destinations in the sidebar, rail holds controls only); folded keeps the tabs.
- Use invented data in evidence (Garden, Mulch beds), never real task text.

## 10. Web apps (Home Screen / PWA / Capacitor)

A web page can use the rail only when it runs as a Home Screen web app or in a native wrapper; in Safari the rail belongs to Safari. Detection (`env(safe-area-inset-*)` probe, `viewport-fit=cover`), the rail nav, the top-blur gotcha, and proof steps: [references/web.md](references/web.md). Sections 2–7 are SwiftUI-only.

## Red flags

- A `.primaryAction` or second toolbar item on a pushed page while the rail is present.
- Hiding Back without also dropping toolbar items and adding a `RailPill`.
- A push/over threshold fed `size.width` alone.
- `.padding` or a wrapper on the root `TabView` to reflow push content.
- `.transaction { }` without `value:`, or `including: … : .none`.
- A `.sheet` declared inside the sidebar or rail overlay.
- Web: promising a rail nav in Safari, or a viewport meta without `viewport-fit=cover`.
- Saying over mode is unreachable on the Duo.
- An edge-swipe-to-open on a page that has a Back, or attached above the `NavigationStack`.
- Open-by-swipe with no tap route, or a peek that survives relaunch or fold.
- Two booleans (`shown`, `push`) once both modes are live: they allow impossible states.
- Dimming the rail column in over mode.
- Calling the commit threshold, close method or timings "Todoist's" when they are inferred.
