import QtQuick
import "../code/parse.js" as P

// A battered handheld electronic guidebook lying on a striped beach towel in deep space. Its glowing screen shows the time,
// the date and an entry for each meter — processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card) — with a cheerfully unhelpful rating from "fine" to "panicking a bit", while improbable things
// (a teacup, a flowerpot, a whale-shaped cloud) drift past the window behind it while idle.
Item {
    id: g
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ececE2"
    property color muted: "#968caa"
    property color accent: "#aae63c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Changa"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    function rate(f) { return f > 85 ? "panicking a bit" : (f > 60 ? "busy-ish" : (f > 25 ? "pottering" : "fine, mostly")) }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var entries: [ { n: "PROCESSOR", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                     gpu ? { n: "GRAPHICS", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "VIDEO MEMORY", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: space.requestPaint()

    Canvas {
        id: space; anchors.fill: parent
        onPaint: {
            var c = getContext("2d"); c.reset(); var W = width, H = height, t = g.t
            c.fillStyle = "#160f22"; c.fillRect(0, 0, W, H)
            c.fillStyle = "rgba(255,255,255,0.75)"; for (var s = 0; s < 80; s++) c.fillRect((s * 89 + t * (2 + s % 3)) % W, (s * 47) % H, 1.3, 1.3)
            var x1 = (t * 10) % (W + 120) - 60
            c.fillStyle = "#f4f0ff"; c.beginPath(); c.ellipse(x1, 40, 70, 26); c.fill(); c.beginPath(); c.moveTo(x1 + 66, 52); c.lineTo(x1 + 86, 40); c.lineTo(x1 + 86, 64); c.closePath(); c.fill()
            var x2 = W - ((t * 16) % (W + 60)) + 30; c.fillStyle = "#c86a3c"; c.beginPath(); c.moveTo(x2 - 10, 120); c.lineTo(x2 + 10, 120); c.lineTo(x2 + 7, 140); c.lineTo(x2 - 7, 140); c.closePath(); c.fill()
            c.fillStyle = "#f05a8c"; c.beginPath(); c.arc(x2 - 4, 114, 5, 0, Math.PI * 2); c.arc(x2 + 5, 112, 5, 0, Math.PI * 2); c.fill()
            var x3 = (t * 7 + 200) % (W + 40) - 20; c.fillStyle = "#ffffff"; c.beginPath(); c.arc(x3, 90, 8, 0, Math.PI); c.fill(); c.strokeStyle = "#ffffff"; c.lineWidth = 2; c.beginPath(); c.arc(x3 + 9, 92, 3, -1.5, 1.5); c.stroke()
            var cols = ["#f05a8c", "#faa032", "#aae63c", "#28b4be", "#46285a"]
            for (var k = 0; k < 10; k++) { c.fillStyle = cols[k % 5]; c.fillRect(0, 300 + k * 14, W, 14) }
        }
    }
    Rectangle {   // the guidebook
        x: 40; y: 120; width: 380; height: 300; radius: 22; color: "#46285a"; border.color: "#24142e"; border.width: 3; rotation: -3
        Rectangle { x: 18; y: 18; width: 344; height: 226; radius: 10; color: "#0c1a08"; border.color: "#2a3a1c"
            Rectangle { anchors.fill: parent; radius: 10; color: "#aae63c"; opacity: 0.06 }
            Text { x: 14; y: 2; text: Qt.formatTime(g.now, "HH:mm"); color: "#c8ff6e"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 46 }
            Text { x: 150; y: 14; text: Qt.formatDate(g.now, "dddd d MMMM"); color: "#8cc84a"; font.family: g.face; font.pixelSize: 14 }
            Text { x: 150; y: 32; text: "load " + String(g.d.load || "0").split(" ")[0] + " · on " + P.uptime(g.d.uptime); color: "#6ea03c"; font.family: g.face; font.pixelSize: 12 }
            Column { x: 14; y: 66; spacing: 6
                Repeater { model: g.entries
                    Item { width: 316; height: 34
                        Text { text: modelData.n; color: "#aae63c"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 13; font.letterSpacing: 1 }
                        Text { anchors.right: parent.right; text: modelData.s; color: "#e6ffc8"; font.family: g.face; font.pixelSize: 13 }
                        Text { y: 17; text: g.rate(modelData.f); color: modelData.f > 85 ? "#ff8cb4" : "#6ea03c"; font.family: g.face; font.italic: true; font.pixelSize: 12 }
                        Rectangle { x: 150; y: 24; width: 166; height: 4; color: "#1e3010"
                            Rectangle { width: parent.width * modelData.f / 100; height: 4; color: "#aae63c"; Behavior on width { enabled: g.motion; NumberAnimation { duration: 600 } } } } } } }
        }
        Row { x: 30; y: 256; spacing: 14
            Repeater { model: 6; Rectangle { width: 42; height: 26; radius: 9; color: ["#f05a8c", "#faa032", "#28b4be", "#aae63c", "#faa032", "#f05a8c"][index] } } }
    }
    Timer { interval: 70; running: g.motion; repeat: true; onTriggered: g.t += 0.07 }
}
