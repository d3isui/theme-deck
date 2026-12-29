import QtQuick
import "../code/parse.js" as P

// A mechanical fairground organ in a chateau ballroom, all gilt and painted panels. Five banks of pipes rise as high as
// their readings — processor, memory, graphics load, video memory used / total (disk and swap without a graphics card) and
// the load — and two tiny automaton dancers turn on the organ's ledge while idle. A gilt clock in the crest gives the time,
// and the date is lettered on a deco ribbon below.
Item {
    id: o
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#281e18"
    property color muted: "#7a6c5c"
    property color accent: "#286e6e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Italiana"
    property date now: new Date()
    property real t: 0
    implicitWidth: 440
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: o.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var banks: [
        { n: "CPU", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "MEM", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "GPU", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) },
        { n: "LOAD", f: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores), s: String(d.load || "0").split(" ")[0] } ]
    onTChanged: organ.requestPaint()
    onBanksChanged: organ.requestPaint()

    Rectangle { anchors.fill: parent; color: "#f2ecde" }
    Canvas {
        id: organ; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#5a3822"; g.beginPath(); g.moveTo(30, H - 20); g.lineTo(30, 150); g.quadraticCurveTo(W / 2, 30, W - 30, 150); g.lineTo(W - 30, H - 20); g.closePath(); g.fill()
            g.strokeStyle = "#c8a65a"; g.lineWidth = 5; g.stroke()
            g.fillStyle = "#286e6e"; g.fillRect(46, H - 120, W - 92, 90)
            g.strokeStyle = "#c8a65a"; g.lineWidth = 2; g.strokeRect(52, H - 114, W - 104, 78)
            for (var b = 0; b < 5; b++) { var bx = 58 + b * 66, f = o.banks[b].f / 100
                for (var p = 0; p < 5; p++) { var h = (40 + 110 * f) * (0.7 + 0.3 * Math.sin(Math.PI * p / 4)), px = bx + p * 10, base = H - 128
                    var grd = g.createLinearGradient(px, 0, px + 8, 0); grd.addColorStop(0, "#a8843c"); grd.addColorStop(0.5, "#f0d890"); grd.addColorStop(1, "#a8843c")
                    g.fillStyle = grd; g.fillRect(px, base - h, 8, h); g.fillStyle = "#3a2414"; g.beginPath(); g.ellipse(px, base - h - 2, 8, 4); g.fill() }
                g.fillStyle = "#f4ecd8"; g.font = "15px '" + o.face + "'"; g.textAlign = "center"; g.fillText(o.banks[b].s, bx + 24, H - 88); g.fillStyle = "#c8a65a"; g.font = "12px '" + o.face + "'"; g.fillText(o.banks[b].n, bx + 24, H - 70) }
            for (var dn = 0; dn < 2; dn++) { var dx = dn ? W - 16 : 16, dy = H - 22, sp = o.motion ? o.t * 3 * (dn ? -1 : 1) : 0, sq = Math.cos(sp)
                g.save(); g.translate(dx, dy); g.fillStyle = dn ? "#c4646e" : "#f4ecd8"
                g.beginPath(); g.moveTo(-10 * Math.abs(sq) - 2, 0); g.lineTo(10 * Math.abs(sq) + 2, 0); g.lineTo(3, -20); g.lineTo(-3, -20); g.closePath(); g.fill()
                g.fillStyle = "#3a2414"; g.fillRect(-1.5, -30, 3, 10); g.beginPath(); g.arc(0, -33, 4, 0, 2 * Math.PI); g.fill(); g.restore() }
        }
    }
    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 64; width: 150; height: 64; radius: 32; color: "#f4ecd8"; border.color: "#c8a65a"; border.width: 3
        Text { anchors.centerIn: parent; text: Qt.formatTime(o.now, "h:mm"); color: "#281e18"; font.family: o.face; font.pixelSize: 40 } }
    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 6; width: 240; height: 30; color: "#c8a65a"
        Text { anchors.centerIn: parent; text: Qt.formatDate(o.now, "dddd d MMMM").toUpperCase(); color: "#281e18"; font.family: o.face; font.pixelSize: 14; font.letterSpacing: 3 } }
    Timer { interval: 60; running: o.motion; repeat: true; onTriggered: o.t += 0.03 }
}
