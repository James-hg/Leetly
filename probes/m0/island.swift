import AppKit
import SwiftUI

// Keep interactive content below the unsafe top strip; coordinates are in points.
func placement(_ screen: NSRect, top: CGFloat, expanded: Bool) -> NSRect {
    let width = min(screen.width, expanded ? 410 : 300)
    let height = min(screen.height, max(0, top) + (expanded ? 112 : 32))
    return NSRect(x: screen.midX - width / 2, y: screen.maxY - height,
                  width: width, height: height)
}

func testPlacement() {
    let external = NSRect(x: -1920, y: 100, width: 1920, height: 1080)
    let compact = placement(external, top: 0, expanded: false)
    precondition(compact == NSRect(x: -1110, y: 1148, width: 300, height: 32))
    let notched = NSRect(x: 0, y: 0, width: 1512, height: 982)
    let collapsed = placement(notched, top: 38, expanded: false)
    let expanded = placement(notched, top: 38, expanded: true)
    precondition(collapsed.midX == notched.midX && collapsed.maxY == notched.maxY)
    precondition(collapsed.height == 70 && expanded.height == 150)
    precondition(expanded.maxY == collapsed.maxY && expanded.minY < collapsed.minY)
    let small = placement(NSRect(x: 10, y: 20, width: 200, height: 60), top: 0, expanded: true)
    precondition(small == NSRect(x: 10, y: 20, width: 200, height: 60))
    print("placement fixtures passed")
}

if CommandLine.arguments.contains("--self-test") {
    testPlacement()
    exit(0)
}
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
var before: pid_t?
var panels = [NSPanel]()
func check(_ expanded: Bool) {
    for (screen, panel) in zip(NSScreen.screens, panels) {
        let frame = placement(screen.frame, top: screen.safeAreaInsets.top, expanded: expanded)
        panel.setFrame(frame, display: true)
        panel.contentView = NSHostingView(rootView:
            VStack(spacing: 0) {
                Color.clear.frame(height: max(0, screen.safeAreaInsets.top))
                HStack {
                    Text("M0")
                    Spacer()
                    Text("Test")
                }
                .padding(.horizontal, 24)
                .frame(height: 32)
                if expanded {
                    Text("Leetly · M0 connectivity test").frame(height: 80)
                }
            }.frame(width: frame.width, height: frame.height)
             .foregroundStyle(.white).background(.black).clipShape(RoundedRectangle(cornerRadius: 16)))
        panel.orderFrontRegardless()
        print("screen", screen.frame, "safe top", screen.safeAreaInsets.top,
              "left auxiliary", String(describing: screen.auxiliaryTopLeftArea),
              "right auxiliary", String(describing: screen.auxiliaryTopRightArea), "frame", panel.frame,
              "aligned", panel.frame == frame, "visible", panel.isVisible,
              "key", panel.isKeyWindow)
    }
}
for _ in NSScreen.screens {
    let panel = NSPanel(contentRect: .zero, styleMask: [.borderless, .nonactivatingPanel],
                        backing: .buffered, defer: false)
    panel.level = .statusBar
    panel.isOpaque = false
    panel.backgroundColor = .clear
    panel.ignoresMouseEvents = true
    panels.append(panel)
}
precondition(!panels.isEmpty)
DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {
    before = NSWorkspace.shared.frontmostApplication?.processIdentifier
    check(false)
}
DispatchQueue.main.asyncAfter(deadline: .now() + 1) { check(true) }
DispatchQueue.main.asyncAfter(deadline: .now() + 3) {
    print("baseline available", before != nil, "app active", app.isActive, "frontmost unchanged", before != nil && before == NSWorkspace.shared.frontmostApplication?.processIdentifier,
          "non-key", panels.allSatisfy { !$0.isKeyWindow })
    app.terminate(nil)
}
app.run()
