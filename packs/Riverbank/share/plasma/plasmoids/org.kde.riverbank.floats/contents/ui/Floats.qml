import QtQuick
import "../code/parse.js" as P

// A slow English river on a spring afternoon: a willow trails its fronds in the current, a little rowing boat with a picnic
// hamper drifts across while idle, and the water ripples. Four red-and-white fishing floats bob on the river — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card) — each sinking lower the
// higher its reading. A luggage label tied to the hamper carries the time, date, load and uptime.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#20281e"
    property color muted: "#6a7460"
    property color accent: "#3c6e8c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Alice"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var floats: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: river.requestPaint()

    Canvas {
        id: river; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            g.fillStyle = "#dce8d0"; g.fillRect(0, 0, W, 150)
            g.fillStyle = "#8aa064"; g.fillRect(0, 130, W, 30)
            var wg = g.createLinearGradient(0, 160, 0, H); wg.addColorStop(0, "#7aa8c0"); wg.addColorStop(1, "#4a7896"); g.fillStyle = wg; g.fillRect(0, 160, W, H - 160)
            g.strokeStyle = "rgba(240,248,250,0.5)"; g.lineWidth = 1; for (var k = 0; k < 14; k++) { var y = 176 + k * 18, x = (k * 61 + t * 14) % (W + 60) - 30; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 15, y - 3, x + 30, y); g.stroke() }
            g.fillStyle = "#5a4630"; g.fillRect(330, 20, 14, 150)
            g.strokeStyle = "#7a9a52"; g.lineWidth = 2; for (var f = 0; f < 26; f++) { var fx = 300 + (f * 13) % 160, sw = Math.sin(t * 0.8 + f) * 8
                g.beginPath(); g.moveTo(fx, 30 + (f % 4) * 10); g.quadraticCurveTo(fx + 4, 120, fx + sw, 190 + (f % 5) * 8); g.stroke() }
            var bx = ((t * 8) % (W + 160)) - 80, by = 182 + Math.sin(t) * 2
            g.fillStyle = "#8a5a32"; g.beginPath(); g.moveTo(bx - 40, by); g.lineTo(bx + 40, by); g.quadraticCurveTo(bx + 34, by + 14, bx + 20, by + 14); g.lineTo(bx - 30, by + 14); g.closePath(); g.fill()
            g.fillStyle = "#be9658"; g.fillRect(bx - 8, by - 14, 22, 14); g.strokeStyle = "#8a6a3a"; g.lineWidth = 1; g.strokeRect(bx - 8, by - 14, 22, 14)
            g.strokeStyle = "#5a3a20"; g.lineWidth = 2; g.beginPath(); g.moveTo(bx - 20, by + 4); g.lineTo(bx - 50, by + 20); g.moveTo(bx + 20, by + 4); g.lineTo(bx + 50, by + 20); g.stroke()
        }
    }
    Row {
        x: 22; y: 250; spacing: 40
        Repeater { model: r.floats
            Column { spacing: 4; width: 70
                Item { width: 70; height: 80
                    Item { x: 26; y: 6 + 34 * modelData.f / 100 + (r.motion ? Math.sin(r.t * 2 + index) * 2 : 0); width: 18; height: 50
                        Behavior on y { enabled: r.motion; NumberAnimation { duration: 600 } }
                        Rectangle { x: 8; y: 0; width: 2; height: 10; color: "#2a2a2a" }
                        Rectangle { y: 10; width: 18; height: 14; radius: 7; color: "#dc3c32" }
                        Rectangle { y: 20; width: 18; height: 16; radius: 7; color: "#f6f0de" } }
                    Rectangle { y: 40; width: 70; height: 40; color: "#4a7896"; opacity: 0.75 }
                    Rectangle { x: 10; y: 40; width: 50; height: 2; radius: 1; color: "#e8f0f4"; opacity: 0.7 } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#f6f8f0"; font.family: r.face; font.pixelSize: 14 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f6f8f0"; font.family: r.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 } } }
    }
    Rectangle {   // luggage label
        x: 16; y: 14; width: 220; height: 108; radius: 6; color: "#f6f0de"; border.color: "#be9658"; border.width: 2; rotation: -3
        Rectangle { x: 12; y: 46; width: 12; height: 12; radius: 6; color: "transparent"; border.color: "#be9658"; border.width: 2 }
        Text { x: 34; y: 0; text: Qt.formatTime(r.now, "h:mm"); color: "#20281e"; font.family: r.face; font.pixelSize: 50 }
        Text { x: 34; y: 58; text: Qt.formatDate(r.now, "dddd d MMMM"); color: "#4a5640"; font.family: r.face; font.pixelSize: 15 }
        Text { x: 34; y: 80; text: "load " + String(r.d.load || "0").split(" ")[0] + "  ·  afloat " + P.uptime(r.d.uptime); color: "#6a7460"; font.family: r.face; font.pixelSize: 12 }
    }
    Timer { interval: 70; running: r.motion; repeat: true; onTriggered: r.t += 0.07 }
}
