import QtQuick
import "../code/parse.js" as P

// A pond on a summer night: reeds at the edge, the moon on the water, and fireflies drifting and blinking over it while
// idle — more of them the harder the processor works. In the grass sits a small round red tin of fruit drops with its lid
// off; four drops in four colours — processor, memory, graphics load and video memory used / total (disk and swap without
// a graphics card) — are each lettered with their reading. The time and date are written softly in the sky, with load and
// uptime under the tin.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2ecd8"
    property color muted: "#829c92"
    property color accent: "#d2f06e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Coming Soon"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var drops: [ { n: "cpu", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#dc3c3c" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#f09632" },
                                   gpu ? { n: "gpu", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#6ebe5a" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#6ebe5a" },
                                   gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d), c: "#e6d24a" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#e6d24a" } ]
    onTChanged: night.requestPaint()

    Canvas {
        id: night; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = p.t
            var sky = g.createLinearGradient(0, 0, 0, 200); sky.addColorStop(0, "#0a141e"); sky.addColorStop(1, "#1a3a40"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(240,240,210,0.9)"; g.beginPath(); g.arc(380, 60, 18, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#102428"; g.beginPath(); g.moveTo(0, 190); g.quadraticCurveTo(140, 150, 300, 180); g.quadraticCurveTo(400, 170, W, 186); g.lineTo(W, 200); g.lineTo(0, 200); g.closePath(); g.fill()
            g.fillStyle = "#123238"; g.fillRect(0, 196, W, 120)
            g.fillStyle = "rgba(240,240,210,0.35)"; for (var m = 0; m < 6; m++) g.fillRect(366 + Math.sin(t + m) * 4, 210 + m * 12, 28 - m * 3, 2)
            g.fillStyle = "#1e3a2a"; g.fillRect(0, 300, W, H - 300)
            g.strokeStyle = "#2a5040"; g.lineWidth = 2
            for (var r = 0; r < 40; r++) { var rx = (r * 23) % W, rh = 40 + (r * 13) % 50, ln = Math.sin(t * 0.8 + r) * 4
                g.beginPath(); g.moveTo(rx, 310); g.quadraticCurveTo(rx + ln * 0.4, 310 - rh * 0.6, rx + ln, 310 - rh); g.stroke() }
            var n = 8 + Math.round(p.v(p.d.cpu) / 4)
            for (var i = 0; i < n; i++) { var fx = (i * 83 + Math.sin(t * 0.4 + i) * 40 + 600) % W, fy = 100 + (i * 47) % 200 + Math.cos(t * 0.5 + i * 2) * 20
                var bl = Math.max(0, Math.sin(t * 1.6 + i * 1.3))
                g.fillStyle = "rgba(210,240,110," + (bl * 0.25).toFixed(2) + ")"; g.beginPath(); g.arc(fx, fy, 8, 0, Math.PI * 2); g.fill()
                g.fillStyle = "rgba(230,255,150," + (0.2 + bl * 0.8).toFixed(2) + ")"; g.beginPath(); g.arc(fx, fy, 2, 0, Math.PI * 2); g.fill() }
        }
    }
    Text { x: 20; y: 14; text: Qt.formatTime(p.now, "H:mm"); color: "#e2ecd8"; font.family: p.face; font.pixelSize: 56 }
    Text { x: 22; y: 84; text: Qt.formatDate(p.now, "dddd, d MMMM"); color: "#a8c4b4"; font.family: p.face; font.pixelSize: 17 }
    Item {   // the tin
        x: 18; y: 318; width: 424; height: 112
        Rectangle { x: 0; y: 6; width: 424; height: 82; radius: 40; color: "#7a2a22" }
        Rectangle { x: 0; y: 0; width: 424; height: 82; radius: 40; color: "#be3c32"; border.color: "#e8d8a0"; border.width: 3 }
        Row { x: 22; y: 8; spacing: 12
            Repeater { model: p.drops
                Item { width: 86; height: 66
                    Rectangle { anchors.centerIn: parent; width: 60; height: 60; radius: 30; color: modelData.c; opacity: 0.45 + 0.55 * Math.max(0.15, modelData.f / 100)
                        Rectangle { x: 12; y: 10; width: 14; height: 10; radius: 5; color: "#ffffff"; opacity: 0.45 } }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 10; text: modelData.n; color: "#2a1410"; font.family: p.face; font.pixelSize: 12 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 28; text: modelData.s; color: "#2a1410"; font.family: p.face; font.pixelSize: modelData.s.length > 7 ? 12 : 17 } } } }
        Text { x: 22; y: 92; text: "load " + String(p.d.load || "0").split(" ")[0] + "   ·   awake " + P.uptime(p.d.uptime); color: "#c8dccc"; font.family: p.face; font.pixelSize: 13 }
    }
    Timer { interval: 70; running: p.motion; repeat: true; onTriggered: p.t += 0.07 }
}
