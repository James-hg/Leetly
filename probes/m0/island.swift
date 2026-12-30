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
    precondition(verificationPasses(screenCount: 1, configurationStable: true,
                                    baseline: 42, foreground: 42, panelChecks: [true]))
    precondition(!verificationPasses(screenCount: 0, configurationStable: true,
                                     baseline: 42, foreground: 42, panelChecks: []))
    precondition(!verificationPasses(screenCount: 1, configurationStable: false,
                                     baseline: 42, foreground: 42, panelChecks: [true]))
    precondition(!verificationPasses(screenCount: 1, configurationStable: true,
                                     baseline: nil, foreground: 42, panelChecks: [true]))
    precondition(!verificationPasses(screenCount: 1, configurationStable: true,
                                     baseline: 42, foreground: nil, panelChecks: [true]))
    precondition(!verificationPasses(screenCount: 1, configurationStable: true,
                                     baseline: 42, foreground: 43, panelChecks: [true]))
    precondition(!verificationPasses(screenCount: 2, configurationStable: true,
                                     baseline: 42, foreground: 42, panelChecks: [true]))
    precondition(!verificationPasses(screenCount: 1, configurationStable: true,
                                     baseline: 42, foreground: 42, panelChecks: [false]))
    print("placement and verification fixtures passed")
}

func verificationPasses(screenCount: Int, configurationStable: Bool, baseline: pid_t?,
                        foreground: pid_t?, panelChecks: [Bool]) -> Bool {
    guard screenCount > 0, configurationStable, let baseline, let foreground,
          baseline == foreground, panelChecks.count == screenCount else { return false }
    return panelChecks.allSatisfy { $0 }
}

if CommandLine.arguments.contains("--self-test") {
    testPlacement()
    exit(0)
}
// Capture before NSApplication initialization, then compare at each phase.
let baseline = NSWorkspace.shared.frontmostApplication?.processIdentifier
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
let initialScreens = NSScreen.screens
let initialConfiguration = initialScreens.map { screen in
    "\(String(describing: screen.deviceDescription[NSDeviceDescriptionKey("NSScreenNumber")])): \(screen.frame): \(screen.safeAreaInsets.top)"
}.sorted()
var configurationChanged = false
var foregroundChanged = false
let focusObserver = NSWorkspace.shared.notificationCenter.addObserver(
    forName: NSWorkspace.didActivateApplicationNotification, object: nil, queue: .main
) { notification in
    let activated = notification.userInfo?[NSWorkspace.applicationUserInfoKey] as? NSRunningApplication
    if activated?.processIdentifier != baseline { foregroundChanged = true }
}
let observer = NotificationCenter.default.addObserver(
    forName: NSApplication.didChangeScreenParametersNotification, object: nil, queue: .main
) { _ in configurationChanged = true }
var passed = baseline != nil && baseline != ProcessInfo.processInfo.processIdentifier
var expectedFrames = [NSRect]()
var panels = [NSPanel]()
func check(_ expanded: Bool) {
    expectedFrames = []
    for (screen, panel) in zip(initialScreens, panels) {
        let frame = placement(screen.frame, top: screen.safeAreaInsets.top, expanded: expanded)
        expectedFrames.append(frame)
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
func verify(_ phase: String) {
    let currentScreens = NSScreen.screens
    let currentConfiguration = currentScreens.map { screen in
        "\(String(describing: screen.deviceDescription[NSDeviceDescriptionKey("NSScreenNumber")])): \(screen.frame): \(screen.safeAreaInsets.top)"
    }.sorted()
    let ids = currentScreens.compactMap { $0.deviceDescription[NSDeviceDescriptionKey("NSScreenNumber")] as? NSNumber }
    let stable = !configurationChanged && currentConfiguration == initialConfiguration
        && ids.count == currentScreens.count && Set(ids).count == ids.count
    let foreground = NSWorkspace.shared.frontmostApplication?.processIdentifier
    let checks = zip(panels, expectedFrames).map { panel, expected in
        panel.isVisible && !panel.isKeyWindow && panel.frame == expected
    }
    let ok = verificationPasses(screenCount: currentScreens.count, configurationStable: stable,
                                baseline: baseline, foreground: foreground, panelChecks: checks)
        && !app.isActive && !foregroundChanged
    passed = passed && ok
    print("phase", phase, "pass", ok, "display stable", stable,
          "baseline available", baseline != nil, "foreground available", foreground != nil,
          "foreground unchanged", baseline != nil && baseline == foreground,
          "app active", app.isActive, "foreground changed", foregroundChanged, "panel checks", checks)
}
for _ in initialScreens {
    let panel = NSPanel(contentRect: .zero, styleMask: [.borderless, .nonactivatingPanel],
                        backing: .buffered, defer: false)
    panel.level = .statusBar
    panel.isOpaque = false
    panel.backgroundColor = .clear
    panel.ignoresMouseEvents = true
    panels.append(panel)
}
DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {
    check(false)
    verify("compact")
}
DispatchQueue.main.asyncAfter(deadline: .now() + 1) {
    check(true)
    verify("expanded")
}
DispatchQueue.main.asyncAfter(deadline: .now() + 3) {
    verify("final")
    NotificationCenter.default.removeObserver(observer)
    NSWorkspace.shared.notificationCenter.removeObserver(focusObserver)
    print("diagnostic result", passed ? "pass" : "fail")
    fflush(stdout)
    exit(passed ? 0 : 1)
}
app.run()
