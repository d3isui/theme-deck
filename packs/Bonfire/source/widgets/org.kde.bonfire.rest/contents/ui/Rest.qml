import QtQuick
import "../code/parse.js" as P

// A resting place among ruins. A small fire burns in a ring of stones with an old sword driven into its ashes, embers
// lifting into the dark while idle; broken arches stand behind. At the edge of sight, plain thin bars: a red one for
// memory headroom and a green one for processor headroom. A count of gathered fragments in the corner reads the memory in
// use, and a faded list gives graphics load, video memory used / total (disk and swap without a graphics card) and load.
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#d6d0c4"
    property color muted: "#827c72"
    property color accent: "#ec8232"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Spectral SC"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    onTChanged: fire.requestPaint()

    Rectangle { anchors.fill: parent; color: "#0e0d0c"; border.color: "#3a3630"; border.width: 1 }
    Canvas {
        id: fire; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = f.t
            g.fillStyle = "#1c1a18"   // ruined arches
            var ar = [[60, 120], [180, 90], [320, 110]]
            for (var i = 0; i < ar.length; i++) { var x = ar[i][0], top = ar[i][1]
                g.fillRect(x, top + 40, 16, 300); g.fillRect(x + 84, top + 40, 16, 300)
                g.beginPath(); g.moveTo(x, top + 44); g.quadraticCurveTo(x + 50, top - 20, x + 100, top + 44); g.lineTo(x + 84, top + 44); g.quadraticCurveTo(x + 50, top + 4, x + 16, top + 44); g.closePath(); g.fill() }
            var fx = W / 2, fy = 330, fl = 0.85 + 0.15 * Math.sin(t * 9) * Math.sin(t * 4.3)
            var glow = g.createRadialGradient(fx, fy, 0, fx, fy, 210); glow.addColorStop(0, "rgba(236,130,50," + 0.5 * fl + ")"); glow.addColorStop(1, "rgba(236,130,50,0)")
            g.fillStyle = glow; g.fillRect(0, 0, W, H)
            g.fillStyle = "#2a2622"; g.beginPath(); g.ellipse(fx - 120, fy + 10, 240, 60); g.fill()
            g.fillStyle = "#4a4640"; for (var s = 0; s < 9; s++) { var a = s / 9 * 2 * Math.PI; g.beginPath(); g.ellipse(fx + 52 * Math.cos(a) - 10, fy + 26 + 14 * Math.sin(a) - 6, 20, 12); g.fill() }
            g.fillStyle = "#3a2a20"; g.beginPath(); g.ellipse(fx - 40, fy + 16, 80, 24); g.fill()
            for (var k = 0; k < 5; k++) { var h = 50 + 30 * Math.abs(Math.sin(t * (3 + k) + k)), xx = fx - 24 + k * 12
                var gr = g.createLinearGradient(0, fy + 20 - h, 0, fy + 26); gr.addColorStop(0, "rgba(255,220,140,0)"); gr.addColorStop(0.5, "rgba(250,150,50,0.85)"); gr.addColorStop(1, "rgba(200,60,20,0.95)")
                g.fillStyle = gr; g.beginPath(); g.moveTo(xx - 12, fy + 26); g.quadraticCurveTo(xx - 6 + 4 * Math.sin(t * 5 + k), fy + 20 - h * 0.5, xx + 3 * Math.sin(t * 7 + k), fy + 20 - h); g.quadraticCurveTo(xx + 8, fy + 20 - h * 0.4, xx + 12, fy + 26); g.closePath(); g.fill() }
            g.save(); g.translate(fx + 4, fy + 20); g.rotate(0.12)   // the sword
            g.fillStyle = "#8a8a8a"; g.fillRect(-3, -110, 6, 100); g.fillStyle = "#3a3632"; g.fillRect(-14, -114, 28, 6); g.fillRect(-3, -138, 6, 24); g.fillStyle = "#6a5a3a"; g.beginPath(); g.arc(0, -140, 5, 0, 2 * Math.PI); g.fill()
            g.restore()
            for (var e = 0; e < 18; e++) { var ph = (t * (0.15 + (e % 5) * 0.03) + e * 0.37) % 1
                g.fillStyle = "rgba(255," + (150 + (e % 3) * 30) + ",60," + (1 - ph) + ")"; g.fillRect(fx - 30 + (e * 17) % 60 + 14 * Math.sin(ph * 6 + e), fy - ph * 260, 2, 2) }
        }
    }
    Column { x: 20; y: 18; spacing: 6
        Rectangle { width: 240; height: 7; color: "#1a0a0a"; border.color: "#5a5046"
            Rectangle { x: 1; y: 1; height: 5; color: "#a01e1e"; width: (parent.width - 2) * (100 - f.v(f.d.mem)) / 100 } }
        Rectangle { width: 180; height: 5; color: "#0a140a"; border.color: "#5a5046"
            Rectangle { x: 1; y: 1; height: 3; color: "#46823c"; width: (parent.width - 2) * (100 - f.v(f.d.cpu)) / 100 } }
        Text { text: "memory " + P.pct(f.d.mem) + "%   processor " + P.pct(f.d.cpu) + "%"; color: "#8c867a"; font.family: f.face; font.pixelSize: 12 } }
    Text { anchors.right: parent.right; anchors.rightMargin: 20; y: 10; text: Qt.formatTime(f.now, "h:mm"); color: "#e2d6bc"; font.family: f.face; font.pixelSize: 52 }
    Text { anchors.right: parent.right; anchors.rightMargin: 22; y: 72; text: Qt.formatDate(f.now, "dddd d MMMM"); color: "#a09684"; font.family: f.face; font.pixelSize: 14 }
    Column { x: 20; anchors.bottom: parent.bottom; anchors.bottomMargin: 16; spacing: 0
        Repeater { model: [ f.gpu ? ["graphics", P.pct(f.d.gpu) + "%"] : ["disk", P.pct(f.d.disk) + "%"], f.gpu ? ["video memory", P.vram(f.d)] : ["swap", P.bytes(f.d.swapUsed, 1)], ["load", String(f.d.load || "0").split(" ")[0]] ]
            Text { text: modelData[0] + "  " + modelData[1]; color: "#a09684"; font.family: f.face; font.pixelSize: 14 } } }
    Rectangle { anchors.right: parent.right; anchors.rightMargin: 16; anchors.bottom: parent.bottom; anchors.bottomMargin: 16; width: 150; height: 36; color: "#cc0a0908"; border.color: "#5a5046"
        Text { anchors.centerIn: parent; text: P.bytes(f.d.memUsed); color: "#e2d6bc"; font.family: f.face; font.pixelSize: 22 } }
    Timer { interval: 60; running: f.motion; repeat: true; onTriggered: f.t += 0.03 }
}
