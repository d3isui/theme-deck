import QtQuick
import "../code/parse.js" as P

// A tall walnut wardrobe with its doors standing open: through the fur coats you can see a snowbound wood at dusk, a lone
// iron lamp burning among the firs and snow falling while idle. The four coats hanging inside are frosted up from the hem
// to their readings — processor, memory, graphics load and video memory used / total (disk and swap without a graphics
// card) — and the time, date, load and uptime are carved into the wardrobe's crest.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e282c"
    property color muted: "#68767e"
    property color accent: "#326454"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Prata"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var coats: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#6e4a32" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#8a6a4a" },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#4a3a2e" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#4a3a2e" },
                                   gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d), c: "#a08060" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#a08060" } ]
    onTChanged: wood.requestPaint()

    Rectangle { anchors.fill: parent; color: "#3c2a1e"; radius: 3 }
    Rectangle {   // crest
        x: 20; y: 10; width: 420; height: 84; radius: 6; color: "#5a3822"; border.color: "#2e1c10"; border.width: 2
        Text { x: 18; y: 4; text: Qt.formatTime(w.now, "HH:mm"); color: "#f0dcb0"; font.family: w.face; font.pixelSize: 54 }
        Text { x: 200; y: 16; text: Qt.formatDate(w.now, "dddd d MMMM"); color: "#e8d2a4"; font.family: w.face; font.pixelSize: 16 }
        Text { x: 200; y: 42; text: "load " + String(w.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(w.d.uptime) + " of winter"; color: "#c8b088"; font.family: w.face; font.pixelSize: 13 }
    }
    Canvas {   // the wood beyond
        id: wood; x: 60; y: 104; width: 340; height: 310
        onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height, t = w.t
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#5a6e8c"); sky.addColorStop(1, "#c8d4e2"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            for (var k = 0; k < 9; k++) { var x = (k * 47 + 10) % W, h = 120 + (k * 31) % 80, yb = H - 40
                g.fillStyle = "#2e4a42"; g.beginPath(); g.moveTo(x, yb - h); g.lineTo(x + h * 0.3, yb); g.lineTo(x - h * 0.3, yb); g.closePath(); g.fill()
                g.fillStyle = "#f4f8fc"; g.beginPath(); g.moveTo(x, yb - h); g.lineTo(x + h * 0.12, yb - h * 0.6); g.lineTo(x - h * 0.12, yb - h * 0.6); g.closePath(); g.fill() }
            g.fillStyle = "#f4f8fc"; g.fillRect(0, H - 44, W, 44)
            var lx = W / 2 + 10, gl = g.createRadialGradient(lx, 150, 4, lx, 150, 90); gl.addColorStop(0, "rgba(250,200,110,0.7)"); gl.addColorStop(1, "rgba(250,200,110,0)"); g.fillStyle = gl; g.fillRect(0, 0, W, H)
            g.fillStyle = "#1c1c20"; g.fillRect(lx - 3, 160, 6, H - 200); g.fillRect(lx - 12, 140, 24, 4); g.fillRect(lx - 8, 144, 16, 16)
            g.fillStyle = "#ffe0a0"; g.fillRect(lx - 6, 146, 12, 12)
            g.fillStyle = "rgba(255,255,255,0.9)"; for (var s = 0; s < 50; s++) { var sx = (s * 71 + Math.sin(t + s) * 10) % W, sy = (t * 14 * (1 + s % 3) + s * 37) % H; g.beginPath(); g.arc((sx + W) % W, sy, 1.2 + s % 2, 0, Math.PI * 2); g.fill() } }
    }
    Rectangle { x: 36; y: 100; width: 6; height: 320; color: "#2e1c10" }
    Rectangle { x: 418; y: 100; width: 6; height: 320; color: "#2e1c10" }
    Rectangle { x: 60; y: 112; width: 340; height: 4; color: "#a08050" }
    Row {   // coats
        x: 70; y: 116; spacing: 6
        Repeater { model: w.coats
            Item { width: 74; height: 200
                Canvas { anchors.fill: parent; property real f: modelData.f; property color c: modelData.c; onFChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); g.beginPath(); g.moveTo(37, 0); g.lineTo(37, 10); g.moveTo(26, 14); g.lineTo(48, 14); g.strokeStyle = "#a08050"; g.lineWidth = 2; g.stroke()
                        g.beginPath(); g.moveTo(24, 14); g.lineTo(50, 14); g.lineTo(66, 150); g.lineTo(8, 150); g.closePath(); g.fillStyle = c; g.fill()
                        g.save(); g.clip(); g.fillStyle = "rgba(240,246,252,0.85)"; var hh = 136 * f / 100; g.fillRect(0, 150 - hh, 74, hh); g.restore()
                        g.strokeStyle = "rgba(0,0,0,0.25)"; g.lineWidth = 1; for (var k = 0; k < 6; k++) { g.beginPath(); g.moveTo(16 + k * 8, 40); g.lineTo(14 + k * 9, 148); g.stroke() } } }
                Rectangle { y: 154; width: 74; height: 40; radius: 3; color: "#f4f8fc"; opacity: 0.9
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 2; text: modelData.n; color: "#1e282c"; font.family: w.face; font.pixelSize: 11 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 18; text: modelData.s; color: "#1e282c"; font.family: w.face; font.pixelSize: modelData.s.length > 6 ? 11 : 15 } } } }
    }
    Timer { interval: 80; running: w.motion; repeat: true; onTriggered: w.t += 0.08 }
}
