import QtQuick
import "../code/parse.js" as P

// A page from an old family album. Three sepia photographs sit in paper corners — a steamship arriving in a harbour, a
// tenement street strung with festival lanterns, and a frozen lake at dusk — each captioned in ink with a reading: memory,
// graphics load (disk without a graphics card) and video memory used / total (or swap). The lanterns in the street glow as
// brightly as the processor works and the film grain flickers while idle. The time is written as a dated caption at the top.
Item {
    id: a
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#362414"
    property color muted: "#80684e"
    property color accent: "#963c1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "EB Garamond"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)

    component Photo: Item {
        id: ph
        property int kind: 0
        property string caption: ""
        property real tilt: 0
        width: 196; height: 160; rotation: tilt
        Rectangle { anchors.fill: parent; color: "#f4ecd8"; border.color: "#c8b896" }
        Canvas { id: cv; x: 8; y: 8; width: parent.width - 16; height: parent.height - 40
            property real tt: a.t; property real lamp: a.cpu; onTtChanged: requestPaint(); onLampChanged: requestPaint()
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
                var bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#d8c09a"); bg.addColorStop(1, "#a88458"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
                g.fillStyle = "#4a3420"
                if (ph.kind === 0) { g.fillRect(0, H * 0.7, W, H * 0.3); g.fillStyle = "#3a2818"; g.beginPath(); g.moveTo(20, H * 0.7); g.lineTo(150, H * 0.7); g.lineTo(140, H * 0.85); g.lineTo(30, H * 0.85); g.closePath(); g.fill()
                    g.fillRect(60, H * 0.45, 14, H * 0.26); g.fillRect(90, H * 0.4, 14, H * 0.31); g.fillStyle = "rgba(240,230,210,0.5)"; g.beginPath(); g.ellipse(70, H * 0.2, 40, 20); g.fill()
                    g.fillStyle = "#4a3420"; g.fillRect(W - 30, H * 0.2, 6, H * 0.5); g.beginPath(); g.arc(W - 27, H * 0.2, 6, 0, 2 * Math.PI); g.fill() }
                else if (ph.kind === 1) { g.fillRect(0, 0, 40, H); g.fillRect(W - 40, 0, 40, H); g.fillStyle = "#5a4028"; g.fillRect(0, H * 0.82, W, H * 0.18)
                    for (var r = 0; r < 2; r++) { g.strokeStyle = "#3a2818"; g.lineWidth = 1; g.beginPath(); g.moveTo(40, 20 + r * 30); g.quadraticCurveTo(W / 2, 40 + r * 30, W - 40, 20 + r * 30); g.stroke()
                        for (var k = 0; k < 6; k++) { var lx = 50 + k * (W - 100) / 5, ly = 20 + r * 30 + 20 * Math.sin(Math.PI * k / 5) * 0.9 + 4
                            var glow = 0.35 + 0.65 * a.cpu / 100 * (0.85 + 0.15 * Math.sin(a.t * 4 + k))
                            g.fillStyle = "rgba(255,230,170," + glow + ")"; g.beginPath(); g.arc(lx, ly, 4, 0, 2 * Math.PI); g.fill() } } }
                else { g.fillStyle = "#c8c0b0"; g.fillRect(0, H * 0.55, W, H * 0.45); g.fillStyle = "#6a5a48"; g.beginPath(); g.moveTo(0, H * 0.55); g.lineTo(40, H * 0.35); g.lineTo(90, H * 0.5); g.lineTo(140, H * 0.3); g.lineTo(W, H * 0.55); g.closePath(); g.fill()
                    g.fillStyle = "#3a2818"; g.fillRect(W * 0.6, H * 0.42, 40, 16); g.beginPath(); g.moveTo(W * 0.6 - 4, H * 0.43); g.lineTo(W * 0.6 + 20, H * 0.32); g.lineTo(W * 0.6 + 44, H * 0.43); g.closePath(); g.fill() }
                for (var n = 0; n < 60; n++) { var s = (n * 7919 + Math.floor(a.t * 12) * 131) % 997; g.fillStyle = "rgba(40,24,10," + (s % 4) / 20 + ")"; g.fillRect(s % W, (s * 7) % H, 1.5, 1.5) } } }
        Text { x: 10; anchors.bottom: parent.bottom; anchors.bottomMargin: 6; text: ph.caption; color: "#362414"; font.family: a.face; font.italic: true; font.pixelSize: 14 }
        Repeater { model: 4; Canvas { width: 16; height: 16; x: index % 2 ? ph.width - 12 : -4; y: index < 2 ? -4 : ph.height - 12; rotation: [0, 90, 270, 180][index]
            onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#2a1c10"; g.beginPath(); g.moveTo(0, 0); g.lineTo(16, 0); g.lineTo(0, 16); g.closePath(); g.fill() } } }
    }

    Rectangle { anchors.fill: parent; color: "#2a1e16"; radius: 3
        Rectangle { anchors.fill: parent; anchors.margins: 8; color: "#3c2c20" } }
    Column { x: 24; y: 16; spacing: 0
        Text { text: Qt.formatTime(a.now, "h:mm"); color: "#f0e2c4"; font.family: a.face; font.weight: Font.Medium; font.pixelSize: 56 }
        Text { text: Qt.formatDate(a.now, "dddd, the d'th' of MMMM"); color: "#c8b08a"; font.family: a.face; font.italic: true; font.pixelSize: 16 } }
    Photo { x: 232; y: 22; tilt: 3; kind: 0; caption: "arrival · memory " + P.pct(a.d.mem) + "%" }
    Photo { x: 22; y: 132; tilt: -2; kind: 1; caption: "the feast · cpu " + P.pct(a.d.cpu) + "%" }
    Photo { x: 240; y: 228; tilt: 2; kind: 2; caption: a.gpu ? "the lake · gpu " + P.pct(a.d.gpu) + "%" : "the lake · disk " + P.pct(a.d.disk) + "%" }
    Text { x: 28; y: 326; width: 200; wrapMode: Text.WordWrap; text: (a.gpu ? "video memory " + P.vram(a.d) : "swap " + P.bytes(a.d.swapUsed, 1)) + "\nload " + String(a.d.load || "0").split(" ")[0] + "\nup " + P.uptime(a.d.uptime)
           color: "#c8b08a"; font.family: a.face; font.italic: true; font.pixelSize: 16; lineHeight: 1.1 }
    Timer { interval: 90; running: a.motion; repeat: true; onTriggered: a.t += 0.06 }
}
