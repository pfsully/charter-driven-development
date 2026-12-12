// Before an unattended GUI test run on macOS: is a system dialog on screen that would cover the app under test?
// Run: swift scripts/gui-preflight.swift   (exit 1 if one is up: a person closes it; the test run never answers it).
// It reads only window owners and sizes, which need no screen-recording permission. Add your own entries to the lists.
import CoreGraphics

let blocking: Set<String> = ["UserNotificationCenter", "CoreServicesUIAgent", "SecurityAgent", "universalAccessAuthWarn"]
let worthKnowing: Set<String> = ["Problem Reporter"]
let windows = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []
var blocked = false
for window in windows {
    let owner = window[kCGWindowOwnerName as String] as? String ?? ""
    let layer = window[kCGWindowLayer as String] as? Int ?? 0
    let bounds = window[kCGWindowBounds as String] as? [String: Any] ?? [:]
    let size = "\(bounds["Width"] ?? 0)×\(bounds["Height"] ?? 0) at \(bounds["X"] ?? 0),\(bounds["Y"] ?? 0)"
    if blocking.contains(owner) {
        print("BLOCKING: a \(owner) dialog, \(size). Close it before the GUI tests.")
        blocked = true
    } else if worthKnowing.contains(owner) || (owner == "Notification Center" && layer > 0) {
        print("NOTE: a \(owner) window, \(size): it may cover the app.")
    }
}
print(blocked ? "Preflight: not clear." : "Preflight: clear.")
if blocked { exit(1) }
