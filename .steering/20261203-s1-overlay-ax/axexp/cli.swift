import AppKit
import ApplicationServices
let pid = pid_t(CommandLine.arguments[1])!
let a = AXUIElementCreateApplication(pid)
func attr(_ e: AXUIElement, _ n: String) -> AnyObject? { var v: AnyObject?; let r = AXUIElementCopyAttributeValue(e, n as CFString, &v); return r == .success ? v : nil }
func desc(_ e: AXUIElement, _ d: Int) {
  let role = attr(e, "AXRole") as? String ?? "?"
  let sub = attr(e, "AXSubrole") as? String ?? ""
  print(String(repeating: "  ", count: d) + role + " " + sub)
  if d < 4, let k = attr(e, "AXChildren") as? [AXUIElement] { for c in k { desc(c, d+1) } }
}
print("trusted=\(AXIsProcessTrusted())")
let ws = attr(a, "AXWindows") as? [AXUIElement]
print("AXWindows=\(ws?.count ?? -1)")
desc(a, 0)
var hit: AXUIElement?
let r = AXUIElementCopyElementAtPosition(a, 30, Float(NSScreen.screens[0].frame.height - 30), &hit)
if let h = hit { print("hit(\(r.rawValue))=" + ((attr(h, "AXRole") as? String) ?? "?")) } else { print("hit err \(r.rawValue)") }
