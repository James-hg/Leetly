self.chrome.runtime.onMessage.addListener((message, sender, reply) => {
    if (sender.id !== self.chrome.runtime.id || sender.frameId !== 0 ||
        sender.origin !== "https://leetcode.com" || message !== "standalone") return false
    self.chrome.runtime.sendNativeMessage("local.leetly.mzero", {event:"standalone"})
        .then(value => reply(value?.ok === true)).catch(() => reply(false))
    return true
})
interface Window {
    chrome: {runtime: {
        id: string
        sendMessage(value:string): Promise<boolean>
        onMessage: {addListener(fn: (msg: unknown, sender: {id:string, frameId:number, origin:string},
            reply: (ok:boolean) => void) => boolean): void}
        sendNativeMessage(name:string, body:object): Promise<{ok:boolean}>
    }}
}
