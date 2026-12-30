import AppKit
import SwiftUI

func placement(_ screen: NSRect, top: CGFloat, expanded: Bool) -> NSRect {
    let width: CGFloat = expanded ? 410 : 300
    let height = max(32, top) + (expanded ? 80 : 0)
    return NSRect(x: screen.midX - width / 2, y: screen.maxY - height,
                  width: width, height: height)
}

let fallback = placement(NSRect(x: -1920, y: 100, width: 1920, height: 1080),
                         top: 0, expanded: false)
precondition(fallback.midX == -960 && fallback.maxY == 1180)
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
var before: pid_t?
var panels = [NSPanel]()
func check(_ expanded: Bool) {
    for (screen, panel) in zip(NSScreen.screens, panels) {
        let frame = placement(screen.frame, top: screen.safeAreaInsets.top, expanded: expanded)
        panel.setFrame(frame, display: true)
        panel.contentView = NSHostingView(rootView:
            VStack {
                HStack {
                    Text("M0")
                    Spacer()
                    Text("Test")
                }
                .padding(.horizontal, 24)
                .frame(height: max(32, screen.safeAreaInsets.top))
                if expanded {
                    Text("Leetly · M0 connectivity test").frame(height: 72)
                }
            }.frame(width: frame.width, height: frame.height)
             .foregroundStyle(.white).background(.black).clipShape(RoundedRectangle(cornerRadius: 16)))
        panel.orderFrontRegardless()
        print("safe top", screen.safeAreaInsets.top, "frame", panel.frame,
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
