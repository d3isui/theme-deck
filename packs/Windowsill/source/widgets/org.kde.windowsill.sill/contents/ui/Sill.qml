import QtQuick
import "../code/parse.js" as P

// A sunny window seat in a warm 70s living room: a tabby cat curled on a cushion flicks its tail while idle, a fern sways
// in a macramé hanger, and the light falls in a warm square. On the wall hangs a woven tapestry with four stripes —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — each woven as far
// across as its reading. The time and date are stitched on a little sampler beside it, with load and uptime.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#342418"
    property color muted: "#806c58"
    property color accent: "#b45a32"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Delius"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var weaves: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#b45a32" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#78783c" },
                                    gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#d2a03c" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#d2a03c" },
                                    gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d), c: "#50648c" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#50648c" } ]
    onTChanged: room.requestPaint()

    Canvas {
        id: room; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = s.t
            g.fillStyle = "#e8d6b8"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#c8dce4"; g.fillRect(250, 20, 180, 200); g.fillStyle = "#9ab87a"; g.beginPath(); g.ellipse(250, 140, 200, 120); g.fill()
            g.strokeStyle = "#f4ecdc"; g.lineWidth = 8; g.strokeRect(250, 20, 180, 200); g.lineWidth = 5; g.beginPath(); g.moveTo(340, 20); g.lineTo(340, 220); g.moveTo(250, 120); g.lineTo(430, 120); g.stroke()
            g.fillStyle = "rgba(255,240,200,0.35)"; g.beginPath(); g.moveTo(250, 220); g.lineTo(430, 220); g.lineTo(380, 420); g.lineTo(160, 420); g.closePath(); g.fill()
            g.fillStyle = "#96643a"; g.fillRect(230, 220, 220, 20); g.fillStyle = "#b45a32"; g.fillRect(240, 240, 200, 40)
            var cx = 340, cy = 232; g.fillStyle = "#c8945a"; g.beginPath(); g.ellipse(cx - 46, cy - 26, 92, 40); g.fill()
            g.beginPath(); g.arc(cx + 36, cy - 14, 18, 0, Math.PI * 2); g.fill()
            g.beginPath(); g.moveTo(cx + 24, cy - 28); g.lineTo(cx + 28, cy - 42); g.lineTo(cx + 34, cy - 30); g.fill(); g.beginPath(); g.moveTo(cx + 40, cy - 30); g.lineTo(cx + 46, cy - 42); g.lineTo(cx + 50, cy - 28); g.fill()
            g.strokeStyle = "#8a5a32"; g.lineWidth = 2; for (var st = 0; st < 5; st++) { g.beginPath(); g.moveTo(cx - 30 + st * 14, cy - 22); g.lineTo(cx - 34 + st * 14, cy - 2); g.stroke() }
            var tail = Math.sin(t * 1.4) * 14; g.strokeStyle = "#c8945a"; g.lineWidth = 8; g.beginPath(); g.moveTo(cx - 44, cy - 6); g.quadraticCurveTo(cx - 70, cy - 10, cx - 66 + tail * 0.4, cy - 34 + tail * 0.3); g.stroke()
            g.strokeStyle = "#e6d6b8"; g.lineWidth = 1.4; g.beginPath(); g.moveTo(430, 0); g.lineTo(410, 60); g.moveTo(430, 0); g.lineTo(450, 60); g.stroke()
            g.fillStyle = "#c89a6a"; g.beginPath(); g.ellipse(414, 58, 32, 22); g.fill()
            g.strokeStyle = "#4e7a3a"; g.lineWidth = 2; for (var f = 0; f < 9; f++) { var fa = -Math.PI * 0.9 + f * 0.25, sw = Math.sin(t + f) * 0.06; g.beginPath(); g.moveTo(430, 62); g.quadraticCurveTo(430 + Math.cos(fa + sw) * 30, 62 + Math.sin(fa + sw) * 10 + 20, 430 + Math.cos(fa + sw) * 46, 100 + f * 4); g.stroke() }
            g.fillStyle = "#a07050"; g.fillRect(0, 380, W, H - 380)
        }
    }
    Rectangle {   // tapestry
        x: 18; y: 20; width: 200; height: 210; color: "#efe2c8"; border.color: "#96643a"; border.width: 3
        Rectangle { x: -6; y: -6; width: 212; height: 6; radius: 3; color: "#96643a" }
        Column { x: 12; y: 12; spacing: 6
            Repeater { model: s.weaves
                Column { spacing: 1
                    Text { text: modelData.n + "  " + modelData.s; color: "#342418"; font.family: s.face; font.pixelSize: 12 }
                    Rectangle { width: 176; height: 24; color: "#e0d0b0"
                        Row { Repeater { id: woven; property real pf: modelData.f; property color pc: modelData.c; model: 22; Rectangle { width: 8; height: 24; color: index < Math.round(woven.pf / 100 * 22) ? woven.pc : "transparent"; opacity: index % 2 ? 0.85 : 1
                            Rectangle { y: 6; width: 8; height: 2; color: "#efe2c8"; opacity: 0.4 } } } } } } } }
        Repeater { model: 10; Rectangle { x: 8 + index * 19; y: 206; width: 3; height: 18; color: "#96643a" } }
    }
    Rectangle {   // sampler
        x: 26; y: 262; width: 180; height: 104; color: "#f6ecd8"; border.color: "#b45a32"; border.width: 4
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 2; text: Qt.formatTime(s.now, "h:mm"); color: "#b45a32"; font.family: s.face; font.pixelSize: 40 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 50; text: Qt.formatDate(s.now, "dddd, MMMM d"); color: "#342418"; font.family: s.face; font.pixelSize: 13 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 72; text: "load " + String(s.d.load || "0").split(" ")[0] + " · " + P.uptime(s.d.uptime); color: "#806c58"; font.family: s.face; font.pixelSize: 12 }
    }
    Timer { interval: 80; running: s.motion; repeat: true; onTriggered: s.t += 0.08 }
}
