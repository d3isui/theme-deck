import QtQuick
import "../code/parse.js" as P

// Four dream levels, nested one inside another like frames within frames. Each level runs at its own speed — a bar fills
// with its reading (processor, memory, graphics load and video memory used / total, or disk and swap without a graphics
// card), and time in each slows the deeper it goes. Across the top, a city street folds up and over itself and the fold
// rocks back and forth while idle; at the bottom, a small brass top spins and wobbles. The waking time sits in the frame.
Item {
    id: l
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dae2ea"
    property color muted: "#7e8a98"
    property color accent: "#a0bedc"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Manrope"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: l.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var levels: [
        { n: "WAKING · CPU", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "LEVEL 1 · MEMORY", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "LEVEL 2 · GRAPHICS", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "LEVEL 2 · DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "LEVEL 3 · VIDEO MEM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "LEVEL 3 · SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: { city.requestPaint(); spinTop.requestPaint() }

    Rectangle { anchors.fill: parent; color: "#141820" }
    Canvas {
        id: city; x: 0; y: 0; width: parent.width; height: 150
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, fold = 0.45 + 0.2 * Math.sin(l.t * 0.4)
            g.fillStyle = "#1c222c"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#3a4656"; g.fillRect(0, H - 30, W, 30)
            for (var b = 0; b < 8; b++) { g.fillStyle = b % 2 ? "#465466" : "#3a4656"; g.fillRect(b * 60, H - 30 - (40 + (b * 23) % 40), 50, 40 + (b * 23) % 40) }
            g.save(); g.translate(0, 0); g.transform(1, 0, 0, -Math.cos(fold * Math.PI) * 0.6, 0, 40 + 40 * fold)   // the street folding overhead
            g.fillStyle = "#56667a"; g.fillRect(0, 0, W, 30)
            for (var c = 0; c < 8; c++) { g.fillStyle = c % 2 ? "#6a7a8e" : "#5a6a7e"; g.fillRect(c * 60 + 10, 30, 50, 30 + (c * 17) % 30) }
            g.restore()
            g.strokeStyle = "rgba(170,190,210,0.25)"; g.lineWidth = 1; for (var r = 0; r < 30; r++) { var rx = (r * 53 + l.t * 40) % W, ry = (r * 37 + l.t * 120) % H; g.beginPath(); g.moveTo(rx, ry); g.lineTo(rx - 2, ry + 10); g.stroke() }
        }
    }
    Repeater {
        model: l.levels
        Rectangle {
            x: 16 + index * 14; y: 160 + index * 52; width: l.width - 32 - index * 28; height: 48; color: "transparent"; border.color: Qt.rgba(0.63, 0.75, 0.86, 0.6 - index * 0.1); border.width: 1
            Text { x: 10; y: 4; text: modelData.n; color: "#7e8a98"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 11; font.letterSpacing: 2 }
            Text { anchors.right: parent.right; anchors.rightMargin: 10; y: 2; text: modelData.s; color: "#e8eef4"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 16 }
            Rectangle { x: 10; y: 30; width: parent.width - 20; height: 6; color: "#262e3a"
                Rectangle { height: 6; width: parent.width * modelData.f / 100; color: ["#a0bedc", "#8aa8c8", "#7490b4", "#5e78a0"][index]
                    Behavior on width { enabled: l.motion; NumberAnimation { duration: 600 * (index + 1) } } } } }
    }
    Text { x: 22; y: 10; text: Qt.formatTime(l.now, "HH:mm"); color: "#f0f4f8"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 56; style: Text.Raised; styleColor: "#0a0e14" }
    Text { x: 26; y: 76; text: Qt.formatDate(l.now, "dddd d MMMM").toUpperCase(); color: "#c8d4e0"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 12; font.letterSpacing: 3; style: Text.Raised; styleColor: "#0a0e14" }
    Canvas {
        id: spinTop; anchors.right: parent.right; anchors.rightMargin: 20; anchors.bottom: parent.bottom; anchors.bottomMargin: 8; width: 60; height: 60
        onPaint: { var g = getContext("2d"); g.reset(); var w = l.motion ? 0.12 * Math.sin(l.t * 3) : 0
            g.save(); g.translate(30, 54); g.rotate(w)
            g.fillStyle = "#bea064"; g.beginPath(); g.moveTo(0, 0); g.lineTo(-16, -18); g.quadraticCurveTo(-16, -28, 0, -28); g.quadraticCurveTo(16, -28, 16, -18); g.closePath(); g.fill()
            g.fillStyle = "#8a6e3a"; g.fillRect(-1.5, -40, 3, 12)
            g.strokeStyle = "rgba(255,255,255,0.4)"; g.lineWidth = 1; var ph = (l.t * 6) % 1; g.beginPath(); g.moveTo(-14 + 28 * ph, -24); g.lineTo(-10 + 20 * ph, -12); g.stroke(); g.restore() } }
    Text { x: 22; anchors.bottom: parent.bottom; anchors.bottomMargin: 14; text: "LOAD " + String(l.d.load || "0").split(" ")[0] + "   ·   UP " + P.uptime(l.d.uptime).toUpperCase(); color: "#7e8a98"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 11; font.letterSpacing: 2 }
    Timer { interval: 50; running: l.motion; repeat: true; onTriggered: l.t += 0.03 }
}
