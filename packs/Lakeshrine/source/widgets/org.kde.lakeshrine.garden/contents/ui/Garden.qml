import QtQuick
import "../code/parse.js" as P

// A summer evening in the countryside: a red shrine gate at the top of long stone steps on a green hill, a calm lake below
// reflecting the sky, cherry petals drifting and now and then a shooting star crossing while idle. In the vegetable garden
// at the front, four rows of carrots push their leafy tops up as tall as their readings — processor, memory, graphics load
// and video memory used / total (disk and swap without a graphics card). The time is written on a wooden wish plaque.
Item {
    id: l
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#242c1e"
    property color muted: "#6e7860"
    property color accent: "#c8382c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kalam"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: l.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: hill.requestPaint()

    Canvas {
        id: hill; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = l.t
            var sky = g.createLinearGradient(0, 0, 0, 220); sky.addColorStop(0, "#5a6ab4"); sky.addColorStop(0.6, "#e6a0a0"); sky.addColorStop(1, "#f6d29a"); g.fillStyle = sky; g.fillRect(0, 0, W, 220)
            var sp = (t * 0.25) % 6; if (l.motion && sp < 1) { g.strokeStyle = "rgba(255,255,255," + (1 - sp).toFixed(2) + ")"; g.lineWidth = 2; g.beginPath(); g.moveTo(80 + sp * 200, 20 + sp * 40); g.lineTo(40 + sp * 200, 12 + sp * 40); g.stroke() }
            g.fillStyle = "#4e8a3e"; g.beginPath(); g.moveTo(0, 200); g.quadraticCurveTo(140, 70, 300, 130); g.quadraticCurveTo(380, 160, W, 150); g.lineTo(W, 240); g.lineTo(0, 240); g.closePath(); g.fill()
            g.fillStyle = "#b4b0a0"; for (var s = 0; s < 9; s++) { var sy = 210 - s * 12, sw = 40 - s * 3; g.fillRect(150 - sw / 2 + s * 4, sy, sw, 6) }
            g.fillStyle = "#c8382c"; g.fillRect(170, 66, 6, 40); g.fillRect(206, 66, 6, 40); g.fillRect(160, 64, 62, 6); g.fillRect(166, 76, 50, 4)
            g.fillStyle = "#2a2a2a"; g.fillRect(156, 60, 70, 4)
            for (var c = 0; c < 3; c++) { g.fillStyle = "#f2b8c6"; g.beginPath(); g.arc(70 + c * 260 * (c % 2 ? 1 : 0.4), 150 - c * 6, 34, 0, Math.PI * 2); g.fill() }
            var lk = g.createLinearGradient(0, 220, 0, 300); lk.addColorStop(0, "#7ab0d8"); lk.addColorStop(1, "#3c78aa"); g.fillStyle = lk; g.fillRect(0, 220, W, 80)
            g.strokeStyle = "rgba(255,255,255,0.35)"; g.lineWidth = 1; for (var r = 0; r < 6; r++) { var rx = (r * 83 + t * 8) % W; g.beginPath(); g.moveTo(rx, 236 + r * 10); g.lineTo(rx + 30, 236 + r * 10); g.stroke() }
            g.fillStyle = "#6a4a2e"; g.fillRect(0, 300, W, H - 300)
            g.fillStyle = "rgba(246,190,204,0.9)"; for (var p = 0; p < 14; p++) { var px = (p * 61 + t * 14) % (W + 20) - 10, py = (p * 37 + t * 18 + Math.sin(t + p) * 6) % 300; g.beginPath(); g.ellipse(px, py, 5, 3); g.fill() }
        }
    }
    Repeater { model: l.rows
        Item { id: patch; property real pf: modelData.f; x: 16 + index * 110; y: 300; width: 100; height: 140
            Repeater { model: 4
                Item { x: 6 + index * 23; y: 0; width: 20; height: 140
                    Rectangle { x: 6; y: 56; width: 8; height: 18; radius: 4; color: "#f0822a" }
                    Repeater { model: 3; Rectangle { x: 9 + (index - 1) * 4; y: 56 - (12 + patch.pf * 0.42); width: 3; height: 12 + patch.pf * 0.42; radius: 2; color: "#5aa03a"; rotation: (index - 1) * 16; transformOrigin: Item.Bottom } } } }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 80; text: modelData.n; color: "#f4ead8"; font.family: l.face; font.pixelSize: 14 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 100; text: modelData.s; color: "#ffffff"; font.family: l.face; font.bold: true; font.pixelSize: modelData.s.length > 6 ? 16 : 20 } } }
    Rectangle { x: 290; y: 20; width: 156; height: 104; radius: 6; color: "#d8b07a"; border.color: "#8a6030"; border.width: 2
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: -10; width: 2; height: 12; color: "#c8382c" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatTime(l.now, "h:mm"); color: "#3a2412"; font.family: l.face; font.bold: true; font.pixelSize: 44 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 56; text: Qt.formatDate(l.now, "dddd, d MMMM"); color: "#3a2412"; font.family: l.face; font.pixelSize: 14 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 76; text: "load " + String(l.d.load || "0").split(" ")[0] + " · " + P.uptime(l.d.uptime); color: "#6a4a2a"; font.family: l.face; font.pixelSize: 12 } }
    Timer { interval: 70; running: l.motion; repeat: true; onTriggered: l.t += 0.07 }
}
