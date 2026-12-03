import AppKit
import ObjectiveC
// usage: srv <mode>  modes: plain | setclass | nonact | full | native
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
let mode = CommandLine.arguments[1]
let cls: AnyClass = objc_allocateClassPair(NSPanel.self, "RawNSPanelX", 0)!
let blk: @convention(block) (AnyObject) -> Bool = { _ in true }
class_addMethod(cls, NSSelectorFromString("canBecomeKeyWindow"), imp_implementationWithBlock(blk), "c@:")
objc_registerClassPair(cls)
var w: NSWindow
if mode == "native" || mode == "nativeb" {
  w = NSPanel(contentRect: NSRect(x: 0, y: 0, width: 60, height: 60), styleMask: mode == "native" ? [.nonactivatingPanel] : [.borderless], backing: .buffered, defer: false)
} else {
  w = NSWindow(contentRect: NSRect(x: 0, y: 0, width: 60, height: 60), styleMask: [.borderless], backing: .buffered, defer: false)
}
w.isReleasedWhenClosed = false
w.backgroundColor = NSColor(white: 0.5, alpha: 0.05)
w.isOpaque = false
w.contentView = NSView()
let b = NSButton(title: "x", target: nil, action: nil)
b.frame = NSRect(x: 5, y: 5, width: 40, height: 30)
w.contentView!.addSubview(b)
w.level = .floating
if mode != "plain" && !mode.hasPrefix("native") { object_setClass(w, cls) }
if mode == "nonact" || mode.hasPrefix("full") {
  w.styleMask = NSWindow.StyleMask(rawValue: 1 << 7)
  w.level = .floating
  w.collectionBehavior = [.canJoinAllSpaces, .fullScreenAuxiliary]
  (w as! NSPanel).becomesKeyOnlyIfNeeded = true
}
if mode.hasPrefix("full") {
  let sel = NSSelectorFromString("_setPreventsActivation:")
  if w.responds(to: sel) {
    typealias F = @convention(c) (AnyObject, Selector, Bool) -> Void
    unsafeBitCast(w.method(for: sel), to: F.self)(w, sel, true)
  }
  w.sharingType = .none
}
if mode == "fullfix" {
  NSAccessibility.post(element: w, notification: .windowCreated)
}
w.orderFrontRegardless()
DispatchQueue.main.asyncAfter(deadline: .now() + 6) { exit(0) }
app.run()
