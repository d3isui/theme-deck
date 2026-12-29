import QtQuick
import "../code/parse.js" as P

// A desk at midnight. Rain runs down a dark window behind; a candle burns beside an open ledger, its flame flickering and
// its glow breathing while idle. On the ruled right-hand page the readings are written out in a careful gothic hand —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — each with an
// ink tally line drawn as long as its reading, and a quill nib resting on the newest line. A brass desk clock keeps the time.
Item {
    id: k
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ece4d6"
    property color muted: "#96887e"
    property color accent: "#c83238"
    property color link; property color neutral; property color negative; property color positive
    property string face: "UnifrakturMaguntia"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lines: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: room.requestPaint()

    Canvas {
        id: room; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = k.t
            g.fillStyle = "#0c0a0c"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#141a26"; g.fillRect(250, 14, 196, 150); g.strokeStyle = "#2a2226"; g.lineWidth = 6; g.strokeRect(250, 14, 196, 150); g.beginPath(); g.moveTo(348, 14); g.lineTo(348, 164); g.stroke()
            g.strokeStyle = "rgba(150,170,200,0.4)"; g.lineWidth = 1; for (var r = 0; r < 26; r++) { var rx = 256 + (r * 37) % 186, ry = ((t * 60 + r * 41) % 170) + 14; if (ry > 160) continue; g.beginPath(); g.moveTo(rx, ry); g.lineTo(rx - 1, Math.min(160, ry + 10)); g.stroke() }
            var fl = k.motion ? 0.85 + 0.15 * Math.sin(t * 9) * Math.sin(t * 3.3) : 1
            var glow = g.createRadialGradient(70, 150, 6, 70, 150, 200 * fl); glow.addColorStop(0, "rgba(240,190,100,0.45)"); glow.addColorStop(1, "rgba(240,190,100,0)"); g.fillStyle = glow; g.fillRect(0, 0, W, H)
            g.fillStyle = "#3a2018"; g.fillRect(0, 300, W, H - 300)
            g.fillStyle = "#e8dcc0"; g.fillRect(58, 160, 26, 120); g.fillStyle = "#cfc2a4"; g.fillRect(76, 160, 8, 120)
            g.fillStyle = "#2a2a2a"; g.fillRect(70, 150, 2, 12)
            g.fillStyle = "rgba(255,220,140,0.95)"; g.beginPath(); g.moveTo(71, 150); g.quadraticCurveTo(62 + Math.sin(t * 7) * 2, 132, 71 + Math.sin(t * 5) * 2, 112 * fl + 12); g.quadraticCurveTo(80, 132, 71, 150); g.fill()
            g.fillStyle = "#ffffff"; g.beginPath(); g.ellipse(68, 136, 6, 12); g.fill()
            g.fillStyle = "#c8b490"; g.fillRect(48, 276, 46, 10)
            g.save(); g.translate(230, 306); g.rotate(-0.06)
            g.fillStyle = "#5a1a1e"; g.fillRect(-150, -10, 420, 150)
            g.fillStyle = "#ece0c4"; g.fillRect(-140, 0, 196, 134); g.fillStyle = "#f2e8d0"; g.fillRect(60, 0, 196, 134)
            g.strokeStyle = "rgba(60,40,30,0.3)"; g.lineWidth = 2; g.beginPath(); g.moveTo(58, 0); g.lineTo(58, 134); g.stroke()
            g.restore()
        }
    }
    Item { x: 290; y: 312; width: 196; height: 140; rotation: -3.4
        Column { x: 8; y: 6; spacing: 2
            Repeater { model: k.lines
                Item { width: 180; height: 30
                    Text { x: 0; y: 0; text: modelData.n; color: "#1c1416"; font.family: k.face; font.pixelSize: 14 }
                    Text { anchors.right: parent.right; anchors.rightMargin: 34; y: 0; text: modelData.s; color: "#821a22"; font.family: k.face; font.pixelSize: 14 }
                    Rectangle { x: 0; y: 21; width: 150 * Math.max(0.04, modelData.f / 100); height: 3; radius: 1; color: "#821a22" } } } } }
    Item { x: 96; y: 316; width: 200; height: 140; rotation: -3.4
        Text { x: 6; y: 10; text: "Entry"; color: "#5a3a30"; font.family: k.face; font.pixelSize: 15 }
        Text { x: 6; y: 34; text: Qt.formatDate(k.now, "d MMMM"); color: "#1c1416"; font.family: k.face; font.pixelSize: 17 }
        Text { x: 6; y: 60; text: "Load " + String(k.d.load || "0").split(" ")[0]; color: "#1c1416"; font.family: k.face; font.pixelSize: 14 }
        Text { x: 6; y: 82; text: "Awake " + P.uptime(k.d.uptime); color: "#1c1416"; font.family: k.face; font.pixelSize: 14 } }
    Item {   // desk clock
        x: 120; y: 18; width: 120; height: 120
        Rectangle { anchors.fill: parent; radius: 60; color: "#b08a46"; Rectangle { anchors.centerIn: parent; width: 104; height: 104; radius: 52; color: "#f0e4c8" } }
        Repeater { model: 12; Rectangle { x: 59; y: 12; width: 2; height: index % 3 ? 5 : 9; color: "#2a1c14"; transformOrigin: Item.Bottom; transform: Rotation { origin.x: 1; origin.y: 48; angle: index * 30 } } }
        Rectangle { x: 58; y: 30; width: 4; height: 30; radius: 2; color: "#1c1416"; transform: Rotation { origin.x: 2; origin.y: 30; angle: (k.now.getHours() % 12) * 30 + k.now.getMinutes() * 0.5 } }
        Rectangle { x: 59; y: 18; width: 2; height: 42; color: "#1c1416"; transform: Rotation { origin.x: 1; origin.y: 42; angle: k.now.getMinutes() * 6 } }
        Rectangle { x: 59.5; y: 16; width: 1; height: 44; color: "#821a22"; transform: Rotation { origin.x: 0.5; origin.y: 44; angle: k.now.getSeconds() * 6 } }
        Rectangle { x: 56; y: 56; width: 8; height: 8; radius: 4; color: "#821a22" } }
    Text { x: 116; y: 142; text: Qt.formatTime(k.now, "HH:mm"); color: "#ece4d6"; font.family: k.face; font.pixelSize: 44; width: 128; horizontalAlignment: Text.AlignHCenter }
    Timer { interval: 60; running: k.motion; repeat: true; onTriggered: k.t += 0.06 }
}
