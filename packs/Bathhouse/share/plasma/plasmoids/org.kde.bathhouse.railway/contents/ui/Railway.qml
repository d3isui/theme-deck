import QtQuick
import "../code/parse.js" as P

// A flooded sea at dusk with a railway running just under the water: a little two-car train glides across while idle,
// throwing ripples. On the far shore a towering bathhouse glows, more windows lit the more memory is in use, red lanterns
// along its balconies and steam curling from its chimney. A wooden token board hangs in front — processor, memory, graphics
// load and video memory used / total (disk and swap without a graphics card) — each tag painted up to its reading, with
// the time and date on a cloth sign above and load and uptime underneath.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0e6d6"
    property color muted: "#8ca0a0"
    property color accent: "#d23228"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Itim"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var tags: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: sea.requestPaint()

    Canvas {
        id: sea; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            var sky = g.createLinearGradient(0, 0, 0, 200); sky.addColorStop(0, "#1c3a52"); sky.addColorStop(1, "#e8a080"); g.fillStyle = sky; g.fillRect(0, 0, W, 200)
            g.fillStyle = "#2a1a1c"; g.fillRect(270, 60, 110, 130); g.fillRect(290, 30, 70, 30); g.beginPath(); g.moveTo(260, 64); g.lineTo(325, 40); g.lineTo(390, 64); g.closePath(); g.fill()
            g.beginPath(); g.moveTo(280, 34); g.lineTo(325, 14); g.lineTo(370, 34); g.closePath(); g.fill(); g.fillRect(380, 90, 12, 100)
            var lit = Math.round(r.v(r.d.mem) / 100 * 24)
            for (var i = 0; i < 24; i++) { g.fillStyle = i < lit ? "rgba(255,200,110,0.95)" : "rgba(60,40,40,0.9)"; g.fillRect(280 + (i % 6) * 16, 74 + Math.floor(i / 6) * 28, 8, 12) }
            g.fillStyle = "#d23228"; for (var l = 0; l < 7; l++) { g.beginPath(); g.ellipse(266 + l * 18, 64, 6, 8); g.fill() }
            g.fillStyle = "rgba(230,230,230,0.25)"; for (var s = 0; s < 4; s++) { var ph = (t * 0.2 + s * 0.25) % 1; g.beginPath(); g.arc(386 + Math.sin(t + s) * 6, 86 - ph * 70, 6 + ph * 14, 0, Math.PI * 2); g.fill() }
            var wg = g.createLinearGradient(0, 196, 0, H); wg.addColorStop(0, "#d89a88"); wg.addColorStop(0.3, "#3a6a7a"); wg.addColorStop(1, "#14303a"); g.fillStyle = wg; g.fillRect(0, 196, W, H - 196)
            g.fillStyle = "rgba(255,255,255,0.18)"; for (var k = 0; k < 30; k++) g.fillRect((k * 61 + t * 8) % W, 206 + (k * 17) % 60, 18, 1)
            g.strokeStyle = "rgba(255,255,255,0.25)"; g.lineWidth = 1; g.beginPath(); g.moveTo(0, 240); g.lineTo(W, 240); g.stroke()
            var tx = ((t * 14) % (W + 200)) - 160
            g.fillStyle = "#3c5a6a"; g.fillRect(tx, 214, 70, 24); g.fillRect(tx + 74, 214, 70, 24)
            g.fillStyle = "#e8d8b0"; for (var w = 0; w < 4; w++) { g.fillRect(tx + 6 + w * 16, 218, 10, 8); g.fillRect(tx + 80 + w * 16, 218, 10, 8) }
            g.fillStyle = "#2a3c46"; g.fillRect(tx, 210, 70, 4); g.fillRect(tx + 74, 210, 70, 4)
            g.strokeStyle = "rgba(255,255,255,0.4)"; g.beginPath(); g.moveTo(tx - 20, 240); g.lineTo(tx + 150, 240); g.stroke()
        }
    }
    Rectangle {   // cloth sign
        x: 14; y: 14; width: 230; height: 110; radius: 4; color: "#f0e6d0"; border.color: "#d23228"; border.width: 3
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 2; text: Qt.formatTime(r.now, "HH:mm"); color: "#2a1a1c"; font.family: r.face; font.pixelSize: 64 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 78; text: Qt.formatDate(r.now, "dddd d MMMM"); color: "#8a2a20"; font.family: r.face; font.pixelSize: 16 }
    }
    Rectangle {   // token board
        x: 14; y: 272; width: parent.width - 28; height: 156; radius: 4; color: "#82462a"; border.color: "#4a2a18"; border.width: 2
        Row { x: 14; y: 10; spacing: 14
            Repeater { model: r.tags
                Column { spacing: 2
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 6; height: 6; radius: 3; color: "#2a1a10" }
                    Rectangle { width: 88; height: 96; radius: 4; color: "#e8d4aa"; border.color: "#4a2a18"
                        Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 3; x: 3; width: 82; height: 90 * modelData.f / 100; radius: 2; color: modelData.f > 85 ? "#a01e18" : "#d23228"; opacity: 0.85
                            Behavior on height { enabled: r.motion; NumberAnimation { duration: 700 } } }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: modelData.n; color: "#2a1a10"; font.family: r.face; font.pixelSize: 18 }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 36; text: modelData.s; color: "#2a1a10"; font.family: r.face; font.pixelSize: modelData.s.length > 7 ? 14 : 22 } } } } }
        Text { x: 16; y: 124; text: "load " + String(r.d.load || "0").split(" ")[0] + "  ·  open " + P.uptime(r.d.uptime); color: "#f0e6d0"; font.family: r.face; font.pixelSize: 15 }
    }
    Timer { interval: 70; running: r.motion; repeat: true; onTriggered: r.t += 0.07 }
}
