const assert = require("node:assert/strict")
const fs = require("node:fs")
const vm = require("node:vm")

// Synthetic DOM only: this does not establish that LeetCode uses these selectors.
async function fixture({ mode = "standalone", host = "ok" } = {}) {
    const state = { path: "/problems/first/", focused: true, visible: true, result: "Accepted", lines: 2 }
    const badge = { style: {}, remove() { this.removed = true } }
    class HTMLElement {
        get innerText() { return state.result }
        getClientRects() { return state.visible ? [1] : [] }
    }
    const label = new HTMLElement()
    const editor = {
        querySelectorAll: () => Array(state.lines).fill(1),
        querySelector: () => ({ scrollHeight: 100, clientHeight: 50 })
    }
    let refresh, stopped = false, sends = 0
    const context = {
        HTMLElement,
        document: {
            querySelector: selector => selector === ".monaco-editor" ? editor : label,
            hasFocus: () => state.focused,
            createElement: () => badge,
            body: { append() {} }
        },
        location: { get pathname() { return state.path } },
        matchMedia: query => ({ matches: query === `(display-mode: ${mode})` }),
        self: { chrome: { runtime: { sendMessage: message => {
            sends++
            assert.equal(message, "standalone")
            return host === "missing" ? Promise.reject(new Error("missing")) : Promise.resolve(true)
        } } } },
        setInterval: callback => { refresh = callback; return 1 },
        clearInterval: () => { stopped = true }
    }
    vm.runInNewContext(fs.readFileSync(`${__dirname}/build/content.js`, "utf8"), context)
    await new Promise(resolve => setImmediate(resolve))
    return { state, badge, refresh: () => refresh?.(), stopped: () => stopped, sends: () => sends }
}

async function main() {
    const shown = await fixture()
    assert.match(shown.badge.textContent, /first.*2 rendered lines.*result label: Accepted \(unverified; may be stale\)/)
    shown.state.path = "/problems/second/"
    shown.state.focused = false
    shown.state.lines = 4
    shown.refresh()
    assert.match(shown.badge.textContent, /second.*away.*4 rendered lines.*Accepted \(unverified; may be stale\)/)
    shown.state.visible = false
    shown.refresh()
    assert.match(shown.badge.textContent, /result label: unknown/)
    shown.state.visible = true
    shown.state.result = "unexpected"
    shown.refresh()
    assert.match(shown.badge.textContent, /result label: unknown/)
    shown.badge.onclick()
    assert.equal(shown.stopped(), true)
    assert.equal(shown.badge.removed, true)
    for (const mode of ["browser", "fullscreen", "unknown"]) {
        const browser = await fixture({ mode })
        assert.equal(browser.badge.textContent, undefined)
        assert.equal(browser.sends(), 0)
    }
    for (const mode of ["standalone", "minimal-ui", "window-controls-overlay"]) {
        const app = await fixture({ mode })
        assert.match(app.badge.textContent, new RegExp(`M0 · ${mode} ·`))
        assert.equal(app.sends(), 1)
    }
    const offline = await fixture({ host: "missing" })
    offline.refresh()
    assert.match(offline.badge.textContent, /M0 · standalone · offline/)
    console.log("Synthetic content probe fixtures passed")
}
main().catch(error => { console.error(error); process.exitCode = 1 })
