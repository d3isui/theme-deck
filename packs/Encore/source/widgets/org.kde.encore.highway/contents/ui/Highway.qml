import QtQuick
import "../code/parse.js" as P

// The note highway on a dark stage. Five lanes run toward you in perspective with gems scrolling down them while idle;
// each lane's gems come thicker as its reading climbs — processor, memory, graphics load, video memory (disk and swap
// without a graphics card) and the load. Beside it: the score (memory in use), a streak multiplier from the load, a crowd
// meter that swings from red to green with the processor's headroom, and a blue overdrive bar. Stage lights sweep above.
Item {
    id: e
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ece8f0"
    property color muted: "#8c8896"
    property color accent: "#5ac8ff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Staatliches"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: e.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)
    readonly property var lanes: [ v(d.cpu), v(d.mem), gpu ? v(d.gpu) : v(d.disk), gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0), loadF ]
    onTChanged: hw.requestPaint()

    Rectangle { anchors.fill: parent; radius: 6; color: "#100e14" }
    Canvas {
        id: hw; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = e.t
            for (var l = 0; l < 3; l++) { var a = Math.sin(t * 0.7 + l * 2) * 0.5, lx = 60 + l * 150   // stage lights
                var gr = g.createLinearGradient(lx, 0, lx + 200 * Math.sin(a), H); gr.addColorStop(0, ["rgba(90,200,255,0.35)", "rgba(240,90,200,0.3)", "rgba(250,210,60,0.3)"][l]); gr.addColorStop(1, "rgba(0,0,0,0)")
                g.fillStyle = gr; g.beginPath(); g.moveTo(lx - 6, 0); g.lineTo(lx + 6, 0); g.lineTo(lx + 200 * Math.sin(a) + 60, H); g.lineTo(lx + 200 * Math.sin(a) - 60, H); g.closePath(); g.fill() }
            var topY = 120, botY = H - 30, cx = 160, tw = 90, bw = 270
            function lx(fr, y) { var k = (y - topY) / (botY - topY), w = tw + (bw - tw) * k; return cx - w / 2 + w * fr }
            g.fillStyle = "#1e1c24"; g.beginPath(); g.moveTo(lx(0, topY), topY); g.lineTo(lx(1, topY), topY); g.lineTo(lx(1, botY), botY); g.lineTo(lx(0, botY), botY); g.closePath(); g.fill()
            g.strokeStyle = "rgba(255,255,255,0.12)"; g.lineWidth = 1
            for (var b = 0; b < 10; b++) { var by = topY + ((b / 10 + (t * 0.5) % 0.1 * 10 / 10) % 1) * (botY - topY); g.beginPath(); g.moveTo(lx(0, by), by); g.lineTo(lx(1, by), by); g.stroke() }
            for (var s = 1; s < 5; s++) { g.beginPath(); g.moveTo(lx(s / 5, topY), topY); g.lineTo(lx(s / 5, botY), botY); g.stroke() }
            var cols = ["#3cc850", "#e63232", "#fad228", "#3278f0", "#fa8c1e"]
            for (var n = 0; n < 5; n++) {
                var dens = 1 + Math.round(e.lanes[n] / 20)
                for (var q = 0; q < dens; q++) { var ph = ((t * 0.35 + q / dens + n * 0.13) % 1), y = topY + ph * ph * (botY - topY)
                    var k2 = (y - topY) / (botY - topY), w = (tw + (bw - tw) * k2) / 5
                    g.fillStyle = cols[n]; g.beginPath(); g.ellipse(lx((n + 0.5) / 5, y) - w * 0.34, y - w * 0.14, w * 0.68, w * 0.28); g.fill()
                    g.fillStyle = "rgba(255,255,255,0.5)"; g.beginPath(); g.ellipse(lx((n + 0.5) / 5, y) - w * 0.2, y - w * 0.1, w * 0.3, w * 0.1); g.fill() } }
            for (var f = 0; f < 5; f++) { var fx = lx((f + 0.5) / 5, botY - 10), fw = bw / 5   // the strike line
                g.strokeStyle = cols[f]; g.lineWidth = 3; g.beginPath(); g.ellipse(fx - fw * 0.36, botY - 10 - fw * 0.15, fw * 0.72, fw * 0.3); g.stroke() }
        }
    }
    Text { x: 20; y: 10; text: Qt.formatTime(e.now, "h:mm"); color: "white"; font.family: e.face; font.pixelSize: 72 }
    Text { x: 22; y: 84; text: Qt.formatDate(e.now, "dddd d MMMM").toUpperCase(); color: "#a8a4b4"; font.family: e.face; font.pixelSize: 16; font.letterSpacing: 2 }
    Column {
        x: 312; y: 24; spacing: 10; width: 130
        Column { Text { text: "SCORE"; color: "#8c8896"; font.family: e.face; font.pixelSize: 13 }
                 Text { text: P.bytes(e.d.memUsed); color: "white"; font.family: e.face; font.pixelSize: 30 } }
        Row { spacing: 6
            Repeater { model: 4; Rectangle { width: 22; height: 22; radius: 11; color: index < Math.min(4, 1 + Math.floor(e.loadF / 25)) ? "#fad228" : "#2a2832"; border.color: "#fad228" } }
            Text { text: "×" + Math.min(4, 1 + Math.floor(e.loadF / 25)); color: "#fad228"; font.family: e.face; font.pixelSize: 20 } }
        Canvas {   // crowd meter
            width: 130; height: 76; property real f: 100 - e.v(e.d.cpu); onFChanged: requestPaint()
            onPaint: { var g = getContext("2d"); g.reset(); var c = 65, cy = 70, R = 58
                var segs = [["#e63232", 0, 0.33], ["#fad228", 0.33, 0.66], ["#3cc850", 0.66, 1]]
                for (var i = 0; i < 3; i++) { g.strokeStyle = segs[i][0]; g.lineWidth = 12; g.beginPath(); g.arc(c, cy, R, Math.PI + segs[i][1] * Math.PI, Math.PI + segs[i][2] * Math.PI); g.stroke() }
                var a = Math.PI + Math.PI * f / 100; g.strokeStyle = "white"; g.lineWidth = 3; g.beginPath(); g.moveTo(c, cy); g.lineTo(c + (R - 4) * Math.cos(a), cy + (R - 4) * Math.sin(a)); g.stroke() } }
        Text { text: "CROWD · CPU " + P.pct(e.d.cpu) + "%"; color: "#8c8896"; font.family: e.face; font.pixelSize: 13 }
        Column { spacing: 3
            Text { text: "OVERDRIVE"; color: "#5ac8ff"; font.family: e.face; font.pixelSize: 13 }
            Rectangle { width: 130; height: 12; radius: 6; color: "#1a2a3a"
                Rectangle { height: 12; radius: 6; width: 130 * (100 - e.v(e.d.mem)) / 100; color: "#5ac8ff" } } }
        Column { spacing: 0
            Repeater { model: [ ["CPU", P.pct(e.d.cpu) + "%", "#3cc850"], ["MEM", P.pct(e.d.mem) + "%", "#e63232"], e.gpu ? ["GPU", P.pct(e.d.gpu) + "%", "#fad228"] : ["DISK", P.pct(e.d.disk) + "%", "#fad228"],
                                e.gpu ? ["VRAM", P.vram(e.d), "#3278f0"] : ["SWAP", P.bytes(e.d.swapUsed, 1), "#3278f0"], ["LOAD", String(e.d.load || "0").split(" ")[0], "#fa8c1e"] ]
                Row { spacing: 8; Rectangle { width: 8; height: 8; radius: 4; color: modelData[2]; anchors.verticalCenter: parent.verticalCenter }
                      Text { width: 44; text: modelData[0]; color: "#8c8896"; font.family: e.face; font.pixelSize: 13 }
                      Text { text: modelData[1]; color: "white"; font.family: e.face; font.pixelSize: 13 } } } }
    }
    Timer { interval: 50; running: e.motion; repeat: true; onTriggered: e.t += 0.02 }
}
