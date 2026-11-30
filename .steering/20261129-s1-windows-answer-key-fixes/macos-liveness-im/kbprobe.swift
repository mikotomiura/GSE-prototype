// 打鍵の中身は読まない。OS が持つ「最後の入力からの秒数」だけを 1 秒ごとに出す。
import Foundation
import CoreGraphics
let n = CommandLine.arguments.count > 1 ? Int(CommandLine.arguments[1]) ?? 60 : 60
let st = CGEventSourceStateID.combinedSessionState
print("listen_access=\(CGPreflightListenEventAccess()) post_access=\(CGPreflightPostEventAccess()) pid=\(getpid())")
for i in 0..<n {
  let d = CGEventSource.secondsSinceLastEventType(st, eventType: .keyDown)
  let u = CGEventSource.secondsSinceLastEventType(st, eventType: .keyUp)
  let m = CGEventSource.secondsSinceLastEventType(st, eventType: .mouseMoved)
  let a = CGEventSource.secondsSinceLastEventType(st, eventType: CGEventType(rawValue: ~0)!)
  print(String(format: "%@ t=%03d keyDown=%.2f keyUp=%.2f mouse=%.2f any=%.2f", ISO8601DateFormatter().string(from: Date()), i, d, u, m, a))
  fflush(stdout)
  sleep(1)
}
