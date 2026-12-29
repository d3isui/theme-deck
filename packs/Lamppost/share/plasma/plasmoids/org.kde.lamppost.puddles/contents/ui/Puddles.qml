import QtQuick
import "../code/parse.js" as P

// A rainy street at night under one glowing lamppost: rain slants through the pool of light and rings spread across the
// puddles while idle. Four bright umbrellas stand open along the kerb — processor, memory, graphics load and video memory
// used / total (disk and swap without a graphics card) — each canopy filling with colour to its reading. The time hangs on
// a theatre marquee with chaser bulbs, with the date, load and uptime underneath.
Item {
    id: u
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0ecdc"
    property color muted: "#969cb4"
    property color accent: "#f8cc28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lobster Two"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: u.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var brollies: [ { n: "cpu", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#f8cc28" },
                                      { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#28a0aa" },
                                      gpu ? { n: "gpu", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#de3250" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#de3250" },
                                      gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d), c: "#8c5ad2" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#8c5ad2" } ]
    onTChanged: street.requestPaint()

    Canvas {
        id: street; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = u.t
            g.fillStyle = "#141a30"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#1c2440"; for (var b = 0; b < 6; b++) g.fillRect(b * 80, 150 - (b % 3) * 26, 70, 160)
            g.fillStyle = "rgba(255,214,130,0.55)"; for (var w = 0; w < 10; w++) g.fillRect(14 + (w * 83) % W, 170 + (w * 29) % 80, 8, 12)
            var lx = W - 70, glow = g.createRadialGradient(lx, 150, 6, lx, 220, 170)
            glow.addColorStop(0, "rgba(255,220,140,0.55)"); glow.addColorStop(1, "rgba(255,220,140,0)"); g.fillStyle = glow; g.fillRect(0, 0, W, H)
            g.fillStyle = "#262a36"; g.fillRect(0, 316, W, H - 316)
            g.fillStyle = "#3a4054"; g.fillRect(0, 310, W, 6)
            g.fillStyle = "#0c0e16"; g.fillRect(lx - 3, 150, 6, 166); g.fillRect(lx - 9, 300, 18, 12)
            g.beginPath(); g.moveTo(lx - 14, 150); g.lineTo(lx + 14, 150); g.lineTo(lx + 8, 128); g.lineTo(lx - 8, 128); g.closePath(); g.fill()
            g.fillStyle = "#ffe4a0"; g.fillRect(lx - 9, 134, 18, 14)
            var pz = [[90, 370, 50], [250, 392, 70], [400, 364, 40]]
            for (var p = 0; p < pz.length; p++) { g.fillStyle = "rgba(120,150,210,0.25)"; g.beginPath(); g.ellipse(pz[p][0] - pz[p][2], pz[p][1] - 8, pz[p][2] * 2, 16); g.fill()
                for (var r = 0; r < 2; r++) { var ph = ((t * 0.7 + p * 0.37 + r * 0.5) % 1), rw = pz[p][2] * 0.2 + pz[p][2] * 0.8 * ph
                    g.strokeStyle = "rgba(220,230,255," + (0.6 * (1 - ph)).toFixed(2) + ")"; g.lineWidth = 1; g.beginPath(); g.ellipse(pz[p][0] - rw, pz[p][1] - rw * 0.16, rw * 2, rw * 0.32); g.stroke() } }
            g.strokeStyle = "rgba(200,215,255,0.35)"; g.lineWidth = 1
            for (var i = 0; i < 70; i++) { var x = (i * 29 + t * 40) % (W + 40) - 20, y = ((t * 220 + i * 47) % (H + 40)) - 20; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 4, y + 12); g.stroke() }
        }
    }
    Rectangle {   // the marquee
        x: 18; y: 16; width: 300; height: 112; radius: 8; color: "#2a1030"; border.color: "#f8cc28"; border.width: 2
        Repeater { model: 22
            Rectangle { property int k: index; width: 6; height: 6; radius: 3
                x: k < 11 ? 12 + k * 26.5 : 12 + (k - 11) * 26.5; y: k < 11 ? 5 : 101
                color: (Math.floor(u.t * 4) + k) % 3 === 0 && u.motion ? "#fff4c8" : "#c89620" } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 10; text: Qt.formatTime(u.now, "h:mm"); color: "#fff2c0"; font.family: u.face; font.weight: Font.Bold; font.pixelSize: 62 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 78; text: Qt.formatDate(u.now, "dddd, MMMM d"); color: "#f8cc28"; font.family: u.face; font.pixelSize: 16 }
    }
    Text { x: 24; y: 134; text: "load " + String(u.d.load || "0").split(" ")[0] + "  ·  on stage " + P.uptime(u.d.uptime); color: "#c8cce0"; font.family: u.face; font.pixelSize: 15 }
    Row {
        x: 16; y: 196; spacing: 6
        Repeater { model: u.brollies
            Item { width: 76; height: 210
                Canvas { width: 76; height: 120; property real f: modelData.f; property color col: modelData.c; onFChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); var cx = 38, top = 14, base = 52
                        g.save(); g.beginPath(); g.moveTo(2, base); g.quadraticCurveTo(cx, -12, 74, base); g.closePath(); g.clip()
                        g.fillStyle = "rgba(255,255,255,0.12)"; g.fillRect(0, 0, 76, 60)
                        var fh = (base - 4) * f / 100; g.fillStyle = col; g.fillRect(0, base - fh, 76, fh); g.restore()
                        g.strokeStyle = col; g.lineWidth = 2; g.beginPath(); g.moveTo(2, base); g.quadraticCurveTo(cx, -12, 74, base); g.stroke()
                        g.beginPath(); for (var s = 0; s < 4; s++) { g.moveTo(2 + s * 18, base); g.quadraticCurveTo(11 + s * 18, base - 8, 20 + s * 18, base) } g.stroke()
                        g.strokeStyle = "#e8e4d8"; g.lineWidth = 2; g.beginPath(); g.moveTo(cx, base); g.lineTo(cx, 106); g.quadraticCurveTo(cx, 116, cx - 8, 112); g.stroke() } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 126; text: modelData.n; color: "#c8cce0"; font.family: u.face; font.pixelSize: 15 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 146; text: modelData.s; color: "#fff2c0"; font.family: u.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 8 ? 12 : 20 } } }
    }
    Timer { interval: 60; running: u.motion; repeat: true; onTriggered: u.t += 0.06 }
}
