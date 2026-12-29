import QtQuick
import "../code/parse.js" as P

// An opera house from the stalls. Gilt boxes and a velvet curtain frame the stage; a chandelier glints overhead with the
// time and date beneath it. Across the stage hangs a sheet of music: five notes sit on the staff as high as the readings
// they sing — processor, memory, graphics load, video memory used / total (disk and swap without a graphics card) and the
// load — and the score scrolls slowly past while idle, with older notes fading off the left.
Item {
    id: o
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0e2dc"
    property color muted: "#aa8c96"
    property color accent: "#dcb45a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Playfair Display SC"
    property date now: new Date()
    property real roll: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: o.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var notes: [ { n: "cpu", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "mem", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "gpu", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) },
        { n: "load", f: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores), s: String(d.load || "0").split(" ")[0] } ]
    onRollChanged: sheet.requestPaint()
    onNotesChanged: sheet.requestPaint()

    Rectangle { anchors.fill: parent; radius: 4; color: "#1e0a16"; border.color: "#dcb45a"; border.width: 2 }
    Canvas {   // the house
        anchors.fill: parent; anchors.margins: 2
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#3a0e1c"; g.beginPath(); g.moveTo(40, H); g.lineTo(40, 140); g.quadraticCurveTo(W / 2, 116, W - 40, 140); g.lineTo(W - 40, H); g.closePath(); g.fill()
            g.strokeStyle = "#dcb45a"; g.lineWidth = 6; g.beginPath(); g.moveTo(40, H); g.lineTo(40, 140); g.quadraticCurveTo(W / 2, 116, W - 40, 140); g.lineTo(W - 40, H); g.stroke()
            for (var s = 0; s < 2; s++) { var x = s ? W - 40 : 0, w = 40
                for (var b = 0; b < 4; b++) { g.fillStyle = "#5a1428"; g.fillRect(x + 4, 150 + b * 70, w - 8, 44); g.strokeStyle = "#dcb45a"; g.lineWidth = 2; g.strokeRect(x + 4, 150 + b * 70, w - 8, 44)
                    g.fillStyle = "rgba(255,220,150,0.35)"; g.beginPath(); g.arc(x + w / 2, 160 + b * 70, 4, 0, 2 * Math.PI); g.fill() } }
            g.fillStyle = "#82142a"   // curtain swags
            for (var c = 0; c < 6; c++) { var cx0 = 60 + c * (W - 120) / 6; g.beginPath(); g.moveTo(cx0, 150); g.quadraticCurveTo(cx0 + (W - 120) / 12, 196, cx0 + (W - 120) / 6, 150); g.fill() }
            g.strokeStyle = "rgba(220,180,90,0.9)"; g.lineWidth = 1.4   // chandelier
            g.beginPath(); g.moveTo(W / 2, 0); g.lineTo(W / 2, 20); g.stroke()
            for (var k = -3; k <= 3; k++) { g.beginPath(); g.moveTo(W / 2, 20); g.quadraticCurveTo(W / 2 + k * 14, 40, W / 2 + k * 18, 30); g.stroke(); g.fillStyle = "rgba(255,240,190,0.95)"; g.beginPath(); g.arc(W / 2 + k * 18, 28, 2.4, 0, 2 * Math.PI); g.fill() }
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 30; text: Qt.formatTime(o.now, "h:mm"); color: "#f8e4b8"; font.family: o.face; font.weight: Font.Bold; font.pixelSize: 54 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 94; text: Qt.formatDate(o.now, "dddd, d MMMM"); color: "#c8a8b0"; font.family: o.face; font.pixelSize: 14 }
    Rectangle {   // the sheet
        x: 54; y: 196; width: parent.width - 108; height: 200; color: "#f4ead2"; border.color: "#a08a5a"
        Canvas {
            id: sheet; anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, top = 50, gap = 14
                g.strokeStyle = "#3a2a24"; g.lineWidth = 1
                for (var i = 0; i < 5; i++) { g.beginPath(); g.moveTo(10, top + i * gap); g.lineTo(W - 10, top + i * gap); g.stroke() }
                g.lineWidth = 2; g.beginPath(); g.moveTo(22, top - 14); g.bezierCurveTo(34, top - 4, 30, top + 30, 20, top + 34); g.bezierCurveTo(10, top + 40, 14, top + 56, 26, top + 52); g.bezierCurveTo(36, top + 46, 26, top + 30, 18, top + 40); g.stroke()
                g.lineWidth = 1.2; g.beginPath(); g.moveTo(22, top - 14); g.lineTo(22, top + 70); g.stroke()
                var span = (W - 70) / 5
                for (var n = 0; n < 5; n++) {
                    var x = 60 + ((n * span + o.roll) % (W - 70)), f = o.notes[n].f / 100, y = top + 4 * gap - f * 4 * gap
                    var fade = Math.min(1, (x - 50) / 30)
                    g.globalAlpha = Math.max(0, fade); g.fillStyle = "#3a2a24"
                    g.save(); g.translate(x, y); g.rotate(-0.35); g.beginPath(); g.ellipse(-6, -4.5, 12, 9); g.fill(); g.restore()
                    g.strokeStyle = "#3a2a24"; g.lineWidth = 1.4; g.beginPath(); if (f < 0.5) { g.moveTo(x + 5.5, y); g.lineTo(x + 5.5, y - 34) } else { g.moveTo(x - 5.5, y); g.lineTo(x - 5.5, y + 34) } g.stroke()
                    g.fillStyle = "#82142a"; g.font = "11px '" + o.face + "'"; g.textAlign = "center"
                    g.fillText(o.notes[n].s, x, top + 4 * gap + 30); g.fillStyle = "#7a6a5a"; g.fillText(o.notes[n].n, x, top + 4 * gap + 44)
                    g.globalAlpha = 1 }
            }
        }
    }
    Timer { interval: 60; running: o.motion; repeat: true; onTriggered: o.roll += 0.4 }
}
