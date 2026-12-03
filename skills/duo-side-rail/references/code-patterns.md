# Code patterns (SwiftUI, iOS only)

Shapes, not drop-ins. Wrap all of it in `#if os(iOS)`; the Mac stays as it was. `Theme`, `PressStyle` and `AppCommands` stand for the app's own colour tokens, press style and `@Observable` command object.

## Root: detection, state, overlays

```swift
@State private var size: CGSize = .zero
@State private var railInset: CGFloat = 0
@AppStorage("sidebarOpen") private var sidebarOpen = false   // never written on fold/resize
@State private var addingProject = false                      // sheet owned here, not in the sidebar

var body: some View {
    let wide = /* the app's own wide-layout rule */
    let railToggle = wide && railInset >= 44
    let sidebarShown = railToggle && sidebarOpen
    let pushWide = size.width + railInset >= 950       // window width, not content width
    let push = sidebarShown && pushWide

    TabView(selection: $tab) {
        Tab("Day", systemImage: "calendar", value: 0) {
            DayView()
                .padding(.leading, push ? 240 : 0)
                .transaction(value: push) { if reduceMotion { $0.animation = nil } }
                .toolbar(railToggle ? .hidden : .automatic, for: .tabBar)
        }
        // … every tab the same
    }
    .environment(\.railTabsHidden, railToggle)
    .overlay(alignment: .leading) {
        if railToggle {
            NavSidebar(shown: sidebarShown, push: pushWide,
                       addProject: { addingProject = true }, close: { setSidebar(false) })
        }
    }
    .overlay(alignment: .topTrailing) {
        if railToggle {
            VStack(spacing: 4) {
                Button { setSidebar(!sidebarOpen) } label: {
                    Image(systemName: "sidebar.left").font(.title3)
                        .frame(width: 44, height: 44)
                        .background(sidebarShown ? Theme.ink.opacity(0.16) : .clear, in: Circle())
                }
                .accessibilityLabel("Sidebar")
                .accessibilityValue(sidebarShown ? "Shown" : "Hidden")
                // more 44 × 44 rail buttons here
            }
            .padding(.trailing, RailMetrics.trailing)
            .padding(.top, RailMetrics.top)
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topTrailing)
            .ignoresSafeArea()
        }
    }
    .sheet(isPresented: $addingProject) { ProjectEditor(project: nil) }
    .background {
        Color.clear
            .onGeometryChange(for: CGSize.self) { $0.size } action: { size = $0 }
            .onGeometryChange(for: CGFloat.self) { $0.safeAreaInsets.trailing } action: { railInset = $0 }
            .ignoresSafeArea(.keyboard)
    }
}

private func setSidebar(_ open: Bool) {
    let anim: Animation = reduceMotion ? .easeOut(duration: 0.15)
                                       : .spring(duration: open ? 0.35 : 0.25, bounce: 0)
    withAnimation(anim) { sidebarOpen = open }
}
```

Never let the `TabView` selection point at a hidden tab (UIKit aborts); clamp it in the binding.

## RailMetrics and RailPill

```swift
enum RailMetrics {
    static let trailing: CGFloat = 26
    static let top: CGFloat = 108      // rail toggle
    static let pillTop: CGFloat = 160  // page pill, under the toggle
}

struct RailPill<Content: View>: View {
    @ViewBuilder let content: Content
    var body: some View {
        VStack(spacing: 0) { content }
            .font(.title3)
            .foregroundStyle(Theme.ink)
            .buttonStyle(PressStyle())
            .background(Theme.raised, in: Capsule())
            .overlay { Capsule().stroke(Theme.rule, lineWidth: 1).allowsHitTesting(false) }
            .padding(.trailing, RailMetrics.trailing)
            .padding(.top, RailMetrics.pillTop)
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topTrailing)
            .ignoresSafeArea()
    }
}
```

## A destination page on the rail path

```swift
.navigationBarBackButtonHidden(railTabsHidden)
.toolbar { if !railTabsHidden { pageToolbar } }          // system items off the rail only
.toolbar(railTabsHidden ? .hidden : .automatic, for: .tabBar)
.overlay(alignment: .topTrailing) {
    if railTabsHidden && !selecting {
        RailPill {
            Button { showEditor = true } label: { Image(systemName: "pencil").frame(width: 44, height: 44) }
                .accessibilityLabel("Edit project")
            Menu { Button("Delete project", systemImage: "trash", role: .destructive) { showDelete = true } }
                label: { Image(systemName: "ellipsis.circle").frame(width: 44, height: 44) }
                .accessibilityLabel("More")
        }
    }
}
```

## A deeper page: header Back

```swift
.navigationBarBackButtonHidden(railTabsHidden)
.safeAreaInset(edge: .top, alignment: .leading, spacing: 0) {
    if railTabsHidden {
        Button { dismiss() } label: {
            Label("Back", systemImage: "chevron.left").font(.body).frame(minHeight: 44)
        }
        .padding(.horizontal, 16)
    }
}
```

## Route-based list (one level deep)

```swift
enum ProjectsRoute: Hashable, Identifiable {
    case later, filed, areas, project(Project)
    var id: ProjectsPage { … }             // a UUID-based mirror the sidebar can compare
}

@State private var route: ProjectsRoute?

NavigationStack {
    list   // rows are Buttons: Button { route = .project(p) } label: { … }
        .navigationDestination(item: $route) { r in
            switch r {
            case .later: LaterView()
            case .filed: FiledView()
            case .areas: AreasView()
            case .project(let p): ProjectDetailView(project: p).id(p.id)
            }
        }
}
.onChange(of: commands.openProject) { if let p = lookup(commands.openProject) { route = .project(p) }; commands.openProject = nil }
.onChange(of: commands.projectsRoot) { route = nil }                    // trigger: pop to root
.onChange(of: route, initial: true) { commands.projectsPage = route?.id ?? .root }  // sidebar highlight
```

## Sidebar drag (over mode)

```swift
@GestureState(resetTransaction: Transaction(animation: .spring(duration: 0.25, bounce: 0)))
private var drag: CGFloat = 0

// dragging left follows the finger; right past open rubber-bands, limit 24
var dragOffset: CGFloat {
    guard shown, !push, !reduceMotion else { return 0 }
    return drag <= 0 ? max(-240, drag) : 24 * (1 - 1 / (drag * 0.55 / 24 + 1))
}

ScrollView { SidebarRows(…) }   // rows in a child view: drag frames do not rebuild them
    .offset(x: reduceMotion ? 0 : (shown ? 0 : -240) + dragOffset)
    .opacity(reduceMotion && !shown ? 0 : 1)
    .allowsHitTesting(shown)
    .accessibilityHidden(!shown)
    .simultaneousGesture(sidebarDrag, including: shown && !push ? .all : .subviews)  // never .none

DragGesture(minimumDistance: 12)
    .updating($drag) { v, s, t in
        guard abs(v.translation.width) > abs(v.translation.height) else { return }
        t.animation = nil; s = v.translation.width
    }
    .onEnded { v in if v.predictedEndTranslation.width < -80 { close() } }
```

Choosing a sidebar row closes a peek (`peeking`, over mode) and leaves a `pushed` sidebar open. Model the state as one enum `closed / pushed / peeking` (SKILL.md section 5), not `shown` + `push` booleans.
