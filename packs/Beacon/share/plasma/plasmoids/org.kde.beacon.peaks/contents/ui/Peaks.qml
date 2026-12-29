import QtQuick
import "../code/parse.js" as P

// A range of snowy peaks at dusk, with a white city of tiered walls built into the nearest mountain and a red glow of fire
// on the far horizon. Eight signal fires stand on the peaks in a chain; they light one after another as the processor
// gets busier, flickering while idle. Under the range, carved into a stone band, the time, the date and the other
// readings — memory, graphics load, video memory used / total (disk and swap without a graphics card) and load.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e2026"
    property color muted: "#6e7076"
    property color accent: "#aa7828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Castoro Titling"
    property date now: new Date()
    property real t: 0
    implicitWidth: 480
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property int lit: Math.max(1, Math.round(8 * v(d.cpu) / 100))
    onTChanged: range.requestPaint()

    Canvas {
        id: range; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var sky = g.createLinearGradient(0, 0, 0, 260); sky.addColorStop(0, "#2a2e44"); sky.addColorStop(0.7, "#8a6a74"); sky.addColorStop(1, "#d88a5a"); g.fillStyle = sky; g.fillRect(0, 0, W, 260)
            var vg = g.createRadialGradient(W * 0.9, 250, 0, W * 0.9, 250, 140); vg.addColorStop(0, "rgba(240,70,30,0.6)"); vg.addColorStop(1, "rgba(240,70,30,0)"); g.fillStyle = vg; g.fillRect(0, 0, W, 260)
            var peaks = [[176, 150], [216, 112], [256, 140], [296, 100], [336, 136], [376, 108], [416, 146], [456, 124]]
            g.fillStyle = "#4a4e5a"; g.beginPath(); g.moveTo(0, 260)
            for (var i = 0; i < peaks.length; i++) { g.lineTo(peaks[i][0] - 20, 220); g.lineTo(peaks[i][0], peaks[i][1]) } g.lineTo(W, 230); g.lineTo(W, 260); g.closePath(); g.fill()
            g.fillStyle = "#e8e8ee"; for (var s = 0; s < peaks.length; s++) { var px = peaks[s][0], py = peaks[s][1]; g.beginPath(); g.moveTo(px - 10, py + 16); g.lineTo(px, py); g.lineTo(px + 10, py + 16); g.closePath(); g.fill() }
            for (var f = 0; f < 8; f++) { var fx = peaks[f][0], fy = peaks[f][1], on = f < b.lit
                g.fillStyle = "#2a2a2e"; g.fillRect(fx - 4, fy - 5, 8, 5)
                if (on) { var fl = 0.8 + 0.2 * Math.sin(b.t * 7 + f), hgt = 16 * fl
                    var gl = g.createRadialGradient(fx, fy - 8, 0, fx, fy - 8, 26); gl.addColorStop(0, "rgba(255,170,60,0.6)"); gl.addColorStop(1, "rgba(255,170,60,0)"); g.fillStyle = gl; g.beginPath(); g.arc(fx, fy - 8, 26, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "#fa8c28"; g.beginPath(); g.moveTo(fx - 5, fy - 5); g.quadraticCurveTo(fx - 3, fy - 5 - hgt * 0.6, fx + Math.sin(b.t * 5 + f), fy - 5 - hgt); g.quadraticCurveTo(fx + 4, fy - 5 - hgt * 0.5, fx + 5, fy - 5); g.closePath(); g.fill() } }
            g.fillStyle = "#6a6e7a"; g.beginPath(); g.moveTo(0, 260); g.lineTo(0, 200); g.lineTo(80, 150); g.lineTo(150, 200); g.lineTo(150, 260); g.closePath(); g.fill()   // the city mountain
            for (var tier = 0; tier < 7; tier++) { var tw = 130 - tier * 14, ty = 250 - tier * 13
                g.fillStyle = "#f0f0f2"; g.fillRect(14 + tier * 7, ty, tw, 10); g.fillStyle = "#c8ccd4"; g.fillRect(14 + tier * 7, ty + 8, tw, 2) }
            g.fillStyle = "#f8f8fa"; g.fillRect(74, 140, 10, 30); g.beginPath(); g.moveTo(72, 140); g.lineTo(79, 126); g.lineTo(86, 140); g.closePath(); g.fill()
            g.fillStyle = "#e8e6e0"; g.fillRect(0, 260, W, H - 260)   // the stone band
            g.strokeStyle = "#c8c4ba"; g.lineWidth = 1; for (var y = 260; y < H; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
        }
    }
    Text { x: 22; y: 270; text: Qt.formatTime(b.now, "h:mm"); color: "#1e2026"; font.family: b.face; font.pixelSize: 56 }
    Text { x: 24; y: 340; text: Qt.formatDate(b.now, "dddd d MMMM").toUpperCase(); color: "#6e7076"; font.family: b.face; font.pixelSize: 14; font.letterSpacing: 2 }
    Text { x: 24; y: 366; text: b.lit + " OF 8 FIRES LIT · CPU " + P.pct(b.d.cpu) + "%"; color: "#aa5a14"; font.family: b.face; font.pixelSize: 13; font.letterSpacing: 1 }
    Column { x: 290; y: 276; spacing: 6
        Repeater { model: [ ["MEMORY", P.pct(b.d.mem) + "%"], b.gpu ? ["GRAPHICS", P.pct(b.d.gpu) + "%"] : ["DISK", P.pct(b.d.disk) + "%"],
                            b.gpu ? ["VIDEO MEM", P.vram(b.d)] : ["SWAP", P.bytes(b.d.swapUsed, 1)], ["LOAD", String(b.d.load || "0").split(" ")[0]] ]
            Row { spacing: 10; Text { width: 92; text: modelData[0]; color: "#6e7076"; font.family: b.face; font.pixelSize: 12; font.letterSpacing: 1 }
                  Text { text: modelData[1]; color: "#1e2026"; font.family: b.face; font.pixelSize: 18 } } } }
    Timer { interval: 70; running: b.motion; repeat: true; onTriggered: b.t += 0.05 }
}
