import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A sealed glass jar of moss. The clock in heavy Bricolage Grotesque over the lid; inside, four plants grow out of a
// chartreuse moss cushion, each as tall as its reading: processor, memory, graphics load and video memory used / total
// (disk and swap when there's no graphics card). A glint runs down the glass, condensation beads the top, and now and
// then a drop slides down the inside of the jar.
Item {
    id: tr
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e4f0d6"
    property color muted: "#92a888"
    property color accent: "#bee646"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bricolage Grotesque"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 412
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: tr.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var plants: [
        { n: "processor", leaf: "#acd62c", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", leaf: "#5aa860", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", leaf: "#8cc850", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", leaf: "#8cc850", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", leaf: "#3c9a7c", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", leaf: "#3c9a7c", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Text { x: 2; y: -6; text: Qt.formatTime(tr.now, "h:mm"); color: tr.text; font.family: tr.face; font.pixelSize: 62; font.weight: Font.ExtraBold }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 10; spacing: 0
        Text { anchors.right: parent.right; text: Qt.formatDate(tr.now, "dddd"); color: tr.text; font.family: tr.face; font.pixelSize: 19; font.weight: Font.Bold }
        Text { anchors.right: parent.right; text: Qt.formatDate(tr.now, "d MMMM"); color: tr.muted; font.family: tr.face; font.pixelSize: 16 }
    }

    Canvas {   // the jar, its soil and moss, and the four plants
        id: jar
        x: 0; y: 84; width: parent.width; height: 254
        onWidthChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, x0 = 14, x1 = W - 14, top = 18, bot = 248, r = 26
            function body() { g.beginPath(); g.moveTo(x0 + 8, top); g.lineTo(x1 - 8, top); g.quadraticCurveTo(x1, top, x1, top + r); g.lineTo(x1, bot - r)
                              g.quadraticCurveTo(x1, bot, x1 - r, bot); g.lineTo(x0 + r, bot); g.quadraticCurveTo(x0, bot, x0, bot - r); g.lineTo(x0, top + r); g.quadraticCurveTo(x0, top, x0 + 8, top); g.closePath() }
            g.fillStyle = Qt.rgba(0.86, 0.95, 0.83, 0.10); body(); g.fill()
            g.save(); body(); g.clip()
            // pebbles, soil, moss
            g.fillStyle = "#8a8c80"; for (var p = 0; p < 26; p++) { var h = (p * 41) % 97; g.beginPath(); g.ellipse(x0 + 4 + p * (x1 - x0) / 26, bot - 14 + (h % 5), 9 + h % 6, 7 + h % 4); g.fill() }
            g.fillStyle = "#4a3626"; g.fillRect(x0, bot - 34, x1 - x0, 20)
            g.fillStyle = "#acd62c"; g.beginPath(); g.moveTo(x0, bot - 34)
            for (var x = x0; x <= x1; x += 12) g.quadraticCurveTo(x + 6, bot - 44 - ((x * 7) % 5), x + 12, bot - 34)
            g.lineTo(x1, bot - 30); g.lineTo(x0, bot - 30); g.closePath(); g.fill()
            // the plants: a stem with pairs of leaves, as tall as the reading
            var n = tr.plants.length, span = (x1 - x0) / n
            for (var i = 0; i < n; i++) {
                var pl = tr.plants[i], cx = x0 + span * (i + 0.5), base = bot - 38, hh = 18 + (base - top - 40) * pl.f / 100
                g.strokeStyle = "#3a6a2a"; g.lineWidth = 2.4; g.lineCap = "round"
                g.beginPath(); g.moveTo(cx, base); g.quadraticCurveTo(cx + 6, base - hh * 0.5, cx, base - hh); g.stroke()
                g.fillStyle = pl.leaf
                for (var k = 10; k < hh; k += 12) {
                    var ly = base - k, sz = 9 + 5 * Math.sin(Math.PI * k / hh), lx = cx + 6 * Math.sin(Math.PI * k / hh * 0.5)
                    g.beginPath(); g.moveTo(lx, ly); g.quadraticCurveTo(lx - sz, ly - 9, lx - sz * 1.5, ly - 2); g.quadraticCurveTo(lx - sz * 0.6, ly + 2, lx, ly); g.fill()
                    g.beginPath(); g.moveTo(lx, ly - 4); g.quadraticCurveTo(lx + sz, ly - 13, lx + sz * 1.5, ly - 6); g.quadraticCurveTo(lx + sz * 0.6, ly - 2, lx, ly - 4); g.fill()
                }
                g.beginPath(); g.arc(cx, base - hh, 3.4, 0, 7); g.fill()
            }
            // condensation
            g.fillStyle = "rgba(255,255,255,0.5)"
            var dots = [[0.66, 30, 2.4], [0.72, 40, 1.6], [0.8, 28, 1.9], [0.86, 46, 1.3], [0.9, 34, 2.2], [0.6, 48, 1.2], [0.94, 58, 1.5]]
            for (var j = 0; j < dots.length; j++) { g.beginPath(); g.arc(x0 + (x1 - x0) * dots[j][0], dots[j][1], dots[j][2], 0, 7); g.fill() }
            g.restore()
            // the glass, its rim and its glint
            g.strokeStyle = Qt.rgba(tr.text.r, tr.text.g, tr.text.b, 0.55); g.lineWidth = 2.4; body(); g.stroke()
            g.strokeStyle = "rgba(255,255,255,0.7)"; g.lineWidth = 3; g.lineCap = "round"
            g.beginPath(); g.moveTo(x0 + 12, top + 40); g.quadraticCurveTo(x0 + 8, top + 90, x0 + 12, top + 140); g.stroke()
            // the lid
            g.fillStyle = "#6a7a60"; g.fillRect(x0 + 30, 0, x1 - x0 - 60, 14); g.fillStyle = "#8a9a80"; g.fillRect(x0 + 30, 0, x1 - x0 - 60, 4)
            g.fillStyle = Qt.rgba(tr.text.r, tr.text.g, tr.text.b, 0.4); g.fillRect(x0 + 22, 13, x1 - x0 - 44, 5)
        }
    }
    onPlantsChanged: jar.requestPaint()

    Rectangle {   // idle: a drop slides down the inside of the glass
        id: drop; x: parent.width - 46; y: 128; width: 5; height: 7; radius: 3; color: "white"; opacity: 0
        SequentialAnimation {
            id: slide
            PropertyAction { target: drop; property: "y"; value: 128 }
            NumberAnimation { target: drop; property: "opacity"; to: 0.7; duration: 400 }
            NumberAnimation { target: drop; property: "y"; to: 250; duration: 2600; easing.type: Easing.InQuad }
            NumberAnimation { target: drop; property: "opacity"; to: 0; duration: 300 }
        }
        Timer { interval: 9000; running: tr.motion; repeat: true; onTriggered: slide.restart() }
    }

    Row {   // the plant labels
        x: 14; y: 344; width: parent.width - 28
        Repeater {
            model: tr.plants
            Column {
                width: (tr.width - 28) / tr.plants.length; spacing: 0
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: tr.muted; font.family: tr.face; font.pixelSize: 14 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: tr.text; font.family: tr.face; font.pixelSize: modelData.s.length > 6 ? 16 : 19; font.weight: Font.Bold }
            }
        }
    }
    Text {
        anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom
        text: "sealed " + P.uptime(d.uptime) + "   ·   load " + String(d.load || "0").split(" ")[0]; color: tr.muted; font.family: tr.face; font.pixelSize: 14
    }
}
