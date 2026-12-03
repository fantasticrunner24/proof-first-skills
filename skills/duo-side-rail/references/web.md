# Web apps: nav in the Duo rail

Proven on two web apps (2026-11-22): a React/Vite PWA run as a Home Screen web app, and a React app in a Capacitor wrapper. iPhone Duo simulator, iOS 27.

## Who owns the rail

| Where the page runs | Folded (outer, 466 pt wide) | Unfolded landscape (951 pt) | Can the page use the rail? |
|---|---|---|---|
| Safari tab | Safari's own buttons sit in the rail | Safari shows a top toolbar, no rail inset | **No.** Keep the normal header nav |
| Home Screen web app (`display: standalone`) | Right inset ≈ 84 pt | Right inset ≈ 84 pt | **Yes** |
| Native wrapper (Capacitor, `contentInset: never`) | Right inset | Right inset | **Yes** |
| Unfolded portrait, any host | Top inset, no side rail | — | No rail; header nav returns |

So "no rail button" in Safari is correct, not a bug. Say so before building anything, and offer the Home Screen route.

## Detect the rail

1. `viewport-fit=cover` in the viewport meta, or every `env(safe-area-inset-*)` reads 0.
2. A hidden probe padded by the side insets; read it on `ResizeObserver` and `resize` (the bar can swap sides without changing the probe's width):

```ts
export function edgeFrom(left: number, right: number): "left" | "right" | null {
  return left >= 60 && !right ? "left" : right >= 60 && !left ? "right" : null;
}
// probe: position:fixed; width:0; height:0; visibility:hidden;
//        padding-left:env(safe-area-inset-left,0px); padding-right:env(safe-area-inset-right,0px)
```

60 px separates the rail (≈ 84) from a landscape notch or home-indicator inset (≈ 44–47, both sides). Unit-test `edgeFrom` with (0,84), (84,0), (0,0), (47,47), (0,44).

## Draw the nav in the rail

- Sticky full-height `<nav>` beside the content, `width: env(safe-area-inset-<edge>)`, `flex-direction: row-reverse` when the edge is left. Its own `aria-label`; hide the header nav while it shows, so there is one nav landmark.
- Content keeps `env()` padding on the non-rail sides only.
- Rows: icon + 11 px label, ≥ 44 pt tall, filled background on the current page. If `/` renders a page that also has its own route, light that link on `/` too.
- The rail column already holds the clock and Wi-Fi at its top; centre the nav vertically so it clears them.

## Gotcha: top-edge blur with zero top inset

In a Home Screen web app with a side rail, iOS reports `safe-area-inset-top: 0` yet still blurs the top ≈ 50 pt of the page. A header at the top gets a smeared title. `apple-mobile-web-app-status-bar-style: black-translucent` does not change it. Fix: while the rail shows, give the header a fixed top padding (3.5 rem worked); otherwise keep `max(0.75rem, env(safe-area-inset-top))`.

## Debug readout

When the layout looks wrong on the device, print the insets on screen before trying meta-tag or CSS guesses (each guess costs a rebuild and relaunch): a temporary footer span updated each second from a fixed probe padded by all four `env()` insets (`T… R… B… L… W<innerWidth>`). Remove it before any build the owner can see; the live server may serve the same `dist`.

## Proof

1. Safari: open the URL; folded and unfolded both keep the header nav.
2. Add to Home Screen (Share → Add to Home Screen), open the icon.
3. Reload after each build: `xcrun simctl terminate <UDID> com.apple.webapp`, then tap the icon again. The server log shows the new bundle hash when it has loaded.
4. Screenshot folded, unfolded landscape (tap a rail item: it navigates and lights), and unfolded portrait (`rotate`: rail gone, header nav back).
5. Desktop browser: one nav landmark, header unchanged.
