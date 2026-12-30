const assert = require("node:assert/strict")
const fs = require("node:fs")
const vm = require("node:vm")

async function run(hostResult) {
    let listener, calls = []
    const runtime = {
        id: "extension-id",
        onMessage: { addListener: fn => { listener = fn } },
        sendNativeMessage: (name, payload) => {
            calls.push([name, JSON.stringify(payload)])
            return hostResult instanceof Error ? Promise.reject(hostResult) : Promise.resolve(hostResult)
        }
    }
    vm.runInNewContext(fs.readFileSync(`${__dirname}/build/worker.js`, "utf8"), { self: { chrome: { runtime } } })
    const sender = { id: "extension-id", frameId: 0, origin: "https://leetcode.com" }
    for (const [message, changed] of [
        ["other", {}], ["standalone", { id: "other" }],
        ["standalone", { frameId: 1 }], ["standalone", { origin: "https://example.com" }],
        ["standalone", { origin: undefined }]
    ]) {
        assert.equal(listener(message, { ...sender, ...changed }, () => assert.fail("unexpected reply")), false)
    }
    assert.equal(calls.length, 0)
    let reply
    assert.equal(listener("standalone", sender, value => { reply = value }), true)
    await new Promise(resolve => setImmediate(resolve))
    assert.equal(reply, hostResult?.ok === true)
    assert.deepEqual(calls, [["local.leetly.mzero", '{"event":"standalone"}']])
}
Promise.all([run({ ok: true }), run({ ok: false }), run(new Error("host unavailable"))])
    .then(() => console.log("Synthetic worker probe fixtures passed"))
    .catch(error => { console.error(error); process.exitCode = 1 })
