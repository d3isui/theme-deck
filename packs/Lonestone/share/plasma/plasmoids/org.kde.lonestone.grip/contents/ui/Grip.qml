import QtQuick
import "../code/parse.js" as P

// A plain of fog and ruins. Far off a giant of stone and moss stands among broken pillars; a shaft of light from a raised
// blade swings slowly across the sky to find it while idle. In the corner, the processor as a pale pink grip ring, memory
// as a thin health line, and two small rings for graphics load and video memory used / total (disk and swap without a
// graphics card). The time in quiet, wide Tenor Sans.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2c2c28"
    property color muted: "#74726a"
    property color accent: "#96764a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Tenor Sans"
    property date now: new Date()
    property real beam: 0
    implicitWidth: 460
    implicitHeight: 400
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property var rings: [
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    onBeamChanged: land.requestPaint()
    onCpuChanged: hud.requestPaint()
    onRingsChanged: hud.requestPaint()

    Rectangle {
        anchors.fill: parent; radius: 8; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#e8e4d8" } GradientStop { position: 0.55; color: "#c8c2b2" } GradientStop { position: 1; color: "#8c8676" } }
        Canvas {
            id: land; anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                var bx = 60 + (W - 120) * (0.5 + 0.5 * Math.sin(s.beam))   // the shaft of light
                var lg = g.createLinearGradient(0, 0, 0, H * 0.75); lg.addColorStop(0, "rgba(255,252,236,0.0)"); lg.addColorStop(1, "rgba(255,252,236,0.75)")
                g.fillStyle = lg; g.beginPath(); g.moveTo(bx - 3, 0); g.lineTo(bx + 3, 0); g.lineTo(W * 0.66 + 6, H * 0.75); g.lineTo(W * 0.66 - 6, H * 0.75); g.closePath(); g.fill()
                g.fillStyle = "rgba(110,106,96,0.45)"   // far ridge
                g.beginPath(); g.moveTo(0, H * 0.62); for (var x = 0; x <= W; x += 20) g.lineTo(x, H * 0.6 - 18 * Math.sin(x / 70) - 8 * Math.sin(x / 23)); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
                var gx = W * 0.66, gy = H * 0.76   // the stone giant, far off in the haze
                g.fillStyle = "rgba(70,68,62,0.75)"
                g.beginPath(); g.moveTo(gx - 46, gy); g.lineTo(gx - 40, gy - 60); g.lineTo(gx - 52, gy - 90); g.lineTo(gx - 30, gy - 150); g.lineTo(gx - 6, gy - 172)
                g.lineTo(gx + 20, gy - 160); g.lineTo(gx + 40, gy - 120); g.lineTo(gx + 58, gy - 96); g.lineTo(gx + 44, gy - 58); g.lineTo(gx + 50, gy); g.closePath(); g.fill()
                g.fillStyle = "rgba(110,124,84,0.7)"; g.beginPath(); g.ellipse(gx - 34, gy - 160, 44, 16); g.fill(); g.beginPath(); g.ellipse(gx - 10, gy - 110, 40, 14); g.fill()
                g.fillStyle = "rgba(240,236,220,0.9)"; g.beginPath(); g.arc(gx - 6, gy - 146, 3, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "rgba(90,88,80,0.8)"   // broken pillars
                var pil = [[40, 70], [70, 46], [W - 46, 60]]
                for (var p = 0; p < pil.length; p++) { g.fillRect(pil[p][0], H * 0.82 - pil[p][1], 14, pil[p][1]); g.fillRect(pil[p][0] - 3, H * 0.82 - pil[p][1], 20, 5) }
                var fg = g.createLinearGradient(0, H * 0.7, 0, H); fg.addColorStop(0, "rgba(232,228,216,0)"); fg.addColorStop(1, "rgba(232,228,216,0.85)")   // fog
                g.fillStyle = fg; g.fillRect(0, H * 0.7, W, H * 0.3)
            }
        }
        Text { x: 20; y: 8; text: Qt.formatTime(s.now, "h:mm"); color: "#3a3832"; font.family: s.face; font.pixelSize: 64 }
        Text { x: 24; y: 82; text: Qt.formatDate(s.now, "dddd · d MMMM").toLowerCase(); color: "#5a5850"; font.family: s.face; font.pixelSize: 15; font.letterSpacing: 1 }
        Canvas {   // the HUD
            id: hud; x: 16; y: parent.height - 132; width: 220; height: 120
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.lineWidth = 7; g.lineCap = "round"
                g.strokeStyle = "rgba(255,255,255,0.35)"; g.beginPath(); g.arc(44, 46, 34, 0, 2 * Math.PI); g.stroke()
                g.strokeStyle = "#ec96aa"; g.beginPath(); g.arc(44, 46, 34, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, s.cpu / 100)); g.stroke()
                for (var i = 0; i < 2; i++) {
                    var cx = 120 + i * 56, cy = 38
                    g.lineWidth = 4; g.strokeStyle = "rgba(255,255,255,0.35)"; g.beginPath(); g.arc(cx, cy, 18, 0, 2 * Math.PI); g.stroke()
                    g.strokeStyle = "#f4f0dc"; g.beginPath(); g.arc(cx, cy, 18, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, s.rings[i].f / 100)); g.stroke()
                }
                g.fillStyle = "rgba(60,40,40,0.35)"; g.fillRect(8, 104, 196, 5)   // the health line: memory
                g.fillStyle = "#c85060"; g.fillRect(8, 104, 196 * s.v(s.d.mem) / 100, 5)
            }
        }
        Item {   // HUD labels
            x: 16; y: parent.height - 132; width: 220; height: 120
            Text { x: 20; y: 32; width: 48; horizontalAlignment: Text.AlignHCenter; text: P.pct(s.d.cpu); color: "#3a3832"; font.family: s.face; font.pixelSize: 20 }
            Text { x: 0; y: 84; width: 88; horizontalAlignment: Text.AlignHCenter; text: "grip"; color: "#3a3832"; font.family: s.face; font.pixelSize: 12 }
            Repeater { model: s.rings
                Column { x: 120 + index * 56 - 28; y: 60; width: 56
                    Text { width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.s; color: "#3a3832"; font.family: s.face; font.pixelSize: modelData.s.length > 5 ? 11 : 13 }
                    Text { width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: "#5a5850"; font.family: s.face; font.pixelSize: 10 } } }
            Text { x: 214; y: 98; text: "memory " + P.pct(s.d.mem) + "%"; color: "#3a3832"; font.family: s.face; font.pixelSize: 12 }
        }
    }
    Timer { interval: 80; running: s.motion; repeat: true; onTriggered: s.beam += 0.012 }
}
