import QtQuick
import "../code/parse.js" as P

// A desert at golden hour. Dunes roll toward a far mountain with a beam of light rising from its peak; a small robed
// figure stands on the nearest crest, its long scarf streaming in the wind — the scarf is as long as memory is free, and
// glows. Four glyphs float in the sky and shine with processor, memory, graphics load and video memory used / total (disk
// and swap without a graphics card). Sand blows across and the scarf ripples while idle.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#3c2218"
    property color muted: "#8c6a50"
    property color accent: "#b02428"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Gilda Display"
    property date now: new Date()
    property real wind: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real scarf: 100 - v(d.mem)
    readonly property var glyphs: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video mem", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onWindChanged: scene.requestPaint()
    onScarfChanged: scene.requestPaint()

    Rectangle { anchors.fill: parent; radius: 12; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#f8d898" } GradientStop { position: 0.5; color: "#f0b070" } GradientStop { position: 1; color: "#d88a50" } }
        Canvas {
            id: scene; anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, t = p.wind
                var mx = W * 0.72, my = 196
                var beam = g.createLinearGradient(0, 0, 0, my); beam.addColorStop(0, "rgba(255,248,220,0)"); beam.addColorStop(1, "rgba(255,248,220,0.9)")
                g.fillStyle = beam; g.fillRect(mx - 3, 0, 6, my)
                g.fillStyle = "rgba(170,110,90,0.6)"; g.beginPath(); g.moveTo(mx - 90, 250); g.lineTo(mx - 10, my); g.lineTo(mx + 10, my); g.lineTo(mx + 100, 250); g.closePath(); g.fill()
                function dune(base, amp, ph, col) { g.fillStyle = col; g.beginPath(); g.moveTo(0, H)
                    for (var x = 0; x <= W; x += 8) g.lineTo(x, base - amp * Math.sin(x / 90 + ph) - amp * 0.4 * Math.sin(x / 37 + ph * 2)); g.lineTo(W, H); g.closePath(); g.fill() }
                dune(270, 14, 1, "#e0a060"); dune(320, 20, 2.4, "#d08848"); dune(372, 18, 4, "#b87038")
                var fx = 120, fy = 312 - 20 * Math.sin(120 / 90 + 2.4) - 8 * Math.sin(120 / 37 + 4.8)
                var len = 30 + 190 * p.scarf / 100
                g.strokeStyle = "#b02428"; g.lineWidth = 5; g.lineCap = "round"; g.beginPath(); g.moveTo(fx + 2, fy - 30)
                for (var s = 0; s <= len; s += 6) g.lineTo(fx + 2 + s, fy - 30 - s * 0.12 + 6 * Math.sin(s / 22 - t * 3))
                g.stroke()
                g.strokeStyle = "rgba(255,220,120,0.9)"; g.lineWidth = 1.4
                for (var q = 20; q < len; q += 24) { var qx = fx + 2 + q, qy = fy - 30 - q * 0.12 + 6 * Math.sin(q / 22 - t * 3); g.beginPath(); g.moveTo(qx - 2, qy - 1); g.lineTo(qx + 2, qy - 1); g.stroke() }
                g.fillStyle = "#7a1e22"; g.beginPath(); g.moveTo(fx - 10, fy); g.lineTo(fx, fy - 34); g.lineTo(fx + 10, fy); g.closePath(); g.fill()
                g.fillStyle = "#2a1410"; g.beginPath(); g.arc(fx, fy - 36, 4, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "rgba(255,240,210,0.6)"
                for (var k = 0; k < 40; k++) { var sx = ((k * 53 + t * 120 * (1 + k % 3)) % (W + 40)) - 20, sy = 250 + (k * 37) % 160; g.fillRect(sx, sy, 2, 1) }
            }
        }
    }
    Text { x: 26; y: 14; text: Qt.formatTime(p.now, "h:mm"); color: "#fffaf0"; font.family: p.face; font.pixelSize: 64; style: Text.Raised; styleColor: "#b06838" }
    Text { x: 30; y: 90; text: Qt.formatDate(p.now, "dddd, d MMMM"); color: "#8a4a2a"; font.family: p.face; font.pixelSize: 17 }
    Row {   // glyphs
        x: 26; y: 130; spacing: 14
        Repeater { model: p.glyphs
            Column { width: 92; spacing: 2
                Canvas { width: 40; height: 40; anchors.horizontalCenter: parent.horizontalCenter; property real f: modelData.f; onFChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); var c = 20
                        var gl = g.createRadialGradient(c, c, 0, c, c, 20); gl.addColorStop(0, "rgba(255,240,180," + (0.2 + 0.8 * f / 100) + ")"); gl.addColorStop(1, "rgba(255,240,180,0)")
                        g.fillStyle = gl; g.beginPath(); g.arc(c, c, 20, 0, 2 * Math.PI); g.fill()
                        g.strokeStyle = "#8a3418"; g.lineWidth = 2.4; g.lineCap = "round"; g.beginPath()
                        var k = index; if (k === 0) { g.moveTo(c - 8, c + 8); g.lineTo(c, c - 9); g.lineTo(c + 8, c + 8) } else if (k === 1) { g.moveTo(c, c - 9); g.lineTo(c, c + 9); g.moveTo(c - 8, c - 2); g.lineTo(c + 8, c - 2) }
                        else if (k === 2) { g.arc(c, c, 8, Math.PI * 0.2, Math.PI * 1.8) } else { g.moveTo(c - 8, c - 6); g.lineTo(c + 8, c - 6); g.moveTo(c - 6, c + 6); g.lineTo(c + 6, c + 6); g.moveTo(c, c - 6); g.lineTo(c, c + 6) }
                        g.stroke() } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#6a2a14"; font.family: p.face; font.pixelSize: modelData.s.length > 6 ? 13 : 17 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#8a5a3a"; font.family: p.face; font.pixelSize: 12 } } }
    }
    Text { anchors.right: parent.right; anchors.rightMargin: 20; anchors.bottom: parent.bottom; anchors.bottomMargin: 14; text: "scarf " + Math.round(p.scarf) + "% · load " + String(p.d.load || "0").split(" ")[0]
           color: "#fff4e0"; font.family: p.face; font.pixelSize: 14 }
    Timer { interval: 60; running: p.motion; repeat: true; onTriggered: p.wind += 0.03 }
}
