import AppKit
import WebKit
import ObjectiveC
// flags: web ignore late key mask prevent share
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
let f = Set(CommandLine.arguments.dropFirst())
let cls: AnyClass = objc_allocateClassPair(NSPanel.self, "RawNSPanelX", 0)!
let blk: @convention(block) (AnyObject) -> Bool = { _ in true }
class_addMethod(cls, NSSelectorFromString("canBecomeKeyWindow"), imp_implementationWithBlock(blk), "c@:")
objc_registerClassPair(cls)
let w = NSWindow(contentRect: NSRect(x: 0, y: 0, width: 120, height: 80), styleMask: [.borderless], backing: .buffered, defer: false)
w.isReleasedWhenClosed = false
w.backgroundColor = .clear
w.isOpaque = false
if f.contains("web") {
  let wv = WKWebView(frame: NSRect(x: 0, y: 0, width: 120, height: 80))
  wv.setValue(false, forKey: "drawsBackground")
  wv.loadHTMLString("<html><body style='background:transparent'><button>hello</button></body></html>", baseURL: nil)
  w.contentView = wv
} else {
  w.contentView = NSView()
  let b = NSButton(title: "x", target: nil, action: nil); b.frame = NSRect(x: 5, y: 5, width: 40, height: 30)
  w.contentView!.addSubview(b)
}
w.level = .floating
if f.contains("share") { w.sharingType = .none }
if f.contains("cls") { object_setClass(w, cls) }
if f.contains("mask") {
  w.styleMask = NSWindow.StyleMask(rawValue: 1 << 7); w.level = .floating
  w.collectionBehavior = f.contains("cycle") ? [.canJoinAllSpaces, .stationary, .ignoresCycle, .fullScreenAuxiliary] : [.canJoinAllSpaces, .fullScreenAuxiliary]; if f.contains("excl") { w.isExcludedFromWindowsMenu = true }; if f.contains("hidden") { w.setFrame(NSRect(x: -20000, y: -20000, width: 1, height: 1), display: false) }
  (w as! NSPanel).becomesKeyOnlyIfNeeded = true
}
if f.contains("prevent") {
  let sel = NSSelectorFromString("_setPreventsActivation:")
  if w.responds(to: sel) { typealias F = @convention(c) (AnyObject, Selector, Bool) -> Void; unsafeBitCast(w.method(for: sel), to: F.self)(w, sel, true) }
}
func show() {
  if f.contains("key") { w.makeKeyAndOrderFront(nil); w.resignKey() } else { w.orderFrontRegardless() }
  if f.contains("ignore") { w.ignoresMouseEvents = true }
}
if f.contains("late") { DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) { show() } } else { show() }
DispatchQueue.main.asyncAfter(deadline: .now() + 7) { exit(0) }
app.run()
