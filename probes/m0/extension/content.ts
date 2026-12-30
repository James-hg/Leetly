// Only a fixed connectivity signal leaves this page.

function sample() {
    const editor = document.querySelector(".monaco-editor")
    const lines = editor?.querySelectorAll(".view-lines .view-line").length ?? 0
    const scroll = editor?.querySelector(".monaco-scrollable-element")
    const overflow = scroll && scroll.scrollHeight > scroll.clientHeight
    const route = location.pathname.match(/^\/problems\/([a-z0-9-]+)/)?.[1]
    const label = document.querySelector('[data-e2e-locator="submission-result"]')
    const result = label instanceof HTMLElement && label.getClientRects().length
        ? label.innerText.trim() : ""
    return {
        route, lines, overflow, focused: document.hasFocus(),
        candidate: ["Accepted", "Wrong Answer", "Runtime Error", "Time Limit Exceeded"].includes(result)
            ? result : "unknown"
    }
}

// Fullscreen can also describe an ordinary browser tab, so it is not sufficient here.
const appModes = ["window-controls-overlay", "standalone", "minimal-ui"] as const
const displayMode = appModes.find(mode => matchMedia(`(display-mode: ${mode})`).matches)

if (displayMode) {
    const badge = document.createElement("button")
    badge.style.cssText = "position:fixed;bottom:8px;left:8px;z-index:2147483647;background:#171721;color:white;padding:8px"
    document.body.append(badge)
    let bridge = "pending"
    self.chrome.runtime.sendMessage("standalone").then(ok => bridge = ok ? "ok" : "failed")
        .catch(() => bridge = "offline")
    function refresh() {
        const s = sample()
        badge.textContent = ["M0", displayMode, bridge, s.route ?? "home", s.focused ? "focused" : "away",
            s.lines + " rendered lines", s.overflow ? "scrollable" : "",
            "result label: " + s.candidate + " (unverified; may be stale)", "× stop"].join(" · ")
    }
    refresh()
    const timer = setInterval(refresh, 750)
    badge.onclick = () => { clearInterval(timer); badge.remove() }
}
