import QtQuick
import "../code/parse.js" as P

// The night-vision recon feed. A compass heading strip scrolls slowly across the top while idle with the time under its
// centre mark; a round radar sweeps and paints one blip per processor core, brighter and farther out the busier the core;
// stencilled ammo counts read graphics load and video memory used / total (disk and swap without a graphics card), and
// memory is a magazine of rounds that empties as it fills. Scanlines and a soft vignette sit over all of it.
Item {
    id: g
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#bef8be"
    property color muted: "#649668"
    property color accent: "#78ff78"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Allerta Stencil"
    property date now: new Date()
    property real sweep: 0
    property real heading: 0
    readonly property color phos: "#78ff78"
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : [v(d.cpu)]
    onSweepChanged: radar.requestPaint()
    onHeadingChanged: strip.requestPaint()

    Rectangle { anchors.fill: parent; color: "#06100a"; border.color: "#1e4a24"; border.width: 1 }
    Canvas {   // compass strip
        id: strip; x: 0; y: 8; width: parent.width; height: 34
        onPaint: {
            var c = getContext("2d"); c.reset(); c.strokeStyle = "#78ff78"; c.fillStyle = "#78ff78"; c.font = "11px '" + g.face + "'"; c.textAlign = "center"
            var names = { 0: "N", 45: "NE", 90: "E", 135: "SE", 180: "S", 225: "SW", 270: "W", 315: "NW" }
            for (var deg = -200; deg <= 200; deg += 5) {
                var h = ((g.heading + deg) % 360 + 360) % 360, x = width / 2 + deg * 2.2
                if (x < 0 || x > width) continue
                var r = Math.round(h / 5) * 5
                var big = r % 45 === 0
                c.globalAlpha = 1 - Math.abs(x - width / 2) / (width / 2) * 0.8
                c.fillRect(x, 0, 1, big ? 9 : 4)
                if (big) c.fillText(names[r] !== undefined ? names[r] : String(r), x, 22)
            }
            c.globalAlpha = 1; c.beginPath(); c.moveTo(width / 2 - 5, 34); c.lineTo(width / 2 + 5, 34); c.lineTo(width / 2, 28); c.closePath(); c.fill()
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 44; text: Qt.formatTime(g.now, "HHmm"); color: g.phos; font.family: g.face; font.pixelSize: 40 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 92; text: Qt.formatDate(g.now, "dd MMM yyyy").toUpperCase() + "  ·  LOCAL"; color: "#649668"; font.family: g.face; font.pixelSize: 11 }

    Canvas {
        id: radar; x: 18; y: 122; width: 220; height: 220
        onPaint: {
            var c = getContext("2d"); c.reset(); var cx = width / 2, cy = height / 2, R = width / 2 - 4
            c.fillStyle = "rgba(30,80,36,0.35)"; c.beginPath(); c.arc(cx, cy, R, 0, 2 * Math.PI); c.fill()
            c.strokeStyle = "rgba(120,255,120,0.35)"; c.lineWidth = 1
            for (var k = 1; k <= 3; k++) { c.beginPath(); c.arc(cx, cy, R * k / 3, 0, 2 * Math.PI); c.stroke() }
            c.beginPath(); c.moveTo(cx - R, cy); c.lineTo(cx + R, cy); c.moveTo(cx, cy - R); c.lineTo(cx, cy + R); c.stroke()
            for (var s = 0; s < 24; s++) { var a0 = g.sweep - s * 0.035
                c.fillStyle = "rgba(120,255,120," + (0.2 * (1 - s / 24)) + ")"
                c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, R, a0 - 0.04, a0); c.closePath(); c.fill() }
            var n = g.cores.length
            for (var i = 0; i < n; i++) {
                var f = g.v(g.cores[i]) / 100, ang = i / n * 2 * Math.PI + 0.3, rr = R * (0.18 + 0.75 * f)
                var age = ((g.sweep - ang) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI)
                c.fillStyle = "rgba(230,60,50," + (0.35 + 0.65 * Math.max(0, 1 - age / 4)) + ")"
                c.beginPath(); c.arc(cx + rr * Math.cos(ang), cy + rr * Math.sin(ang), 3 + 2 * f, 0, 2 * Math.PI); c.fill() }
            c.fillStyle = "#78ff78"; c.beginPath(); c.moveTo(cx, cy - 6); c.lineTo(cx + 4, cy + 4); c.lineTo(cx - 4, cy + 4); c.closePath(); c.fill()
        }
    }
    Text { x: 18; y: 348; text: "CPU " + P.pct(g.d.cpu) + "%  ·  " + g.cores.length + " CORES"; color: "#bef8be"; font.family: g.face; font.pixelSize: 12 }

    Column {
        x: 258; y: 126; spacing: 14
        Repeater {
            model: [
                g.gpu ? { n: "GPU", s: P.pct(g.d.gpu) + "%" } : { n: "DISK", s: P.pct(g.d.disk) + "%" },
                g.gpu ? { n: "VRAM", s: P.vram(g.d) } : { n: "SWAP", s: P.bytes(g.d.swapUsed, 1) },
                { n: "LOAD", s: String(g.d.load || "0").split(" ")[0] } ]
            Column { spacing: 0
                Text { text: modelData.n; color: "#649668"; font.family: g.face; font.pixelSize: 11 }
                Text { text: modelData.s; color: g.phos; font.family: g.face; font.pixelSize: modelData.s.length > 7 ? 20 : 30 } }
        }
        Column { spacing: 4
            Text { text: "MEM " + P.pct(g.d.mem) + "%"; color: "#649668"; font.family: g.face; font.pixelSize: 11 }
            Row { spacing: 3
                Repeater { model: 15
                    Rectangle { width: 9; height: 26; radius: 1
                                color: index < Math.round(15 * (100 - g.v(g.d.mem)) / 100) ? "#c8b060" : "#1e3a22"
                                Rectangle { width: parent.width; height: 6; radius: 1; color: index < Math.round(15 * (100 - g.v(g.d.mem)) / 100) ? "#a07830" : "transparent" } } } }
        }
    }
    Repeater {   // scanlines
        model: 105
        Rectangle { y: index * 4; width: g.width; height: 1; color: "black"; opacity: 0.18 }
    }
    Rectangle { anchors.fill: parent; color: "transparent"; border.color: "#000"; border.width: 10; opacity: 0.35; radius: 30 }
    Timer { interval: 50; running: g.motion; repeat: true; onTriggered: { g.sweep = (g.sweep + 0.05) % (2 * Math.PI); g.heading = (g.heading + 0.15) % 360 } }
}
