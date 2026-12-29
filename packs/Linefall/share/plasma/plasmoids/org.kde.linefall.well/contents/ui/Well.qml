import QtQuick
import "../code/parse.js" as P

// The well. Four two-wide stacks of bevelled blocks rise from its floor as high as processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card). The side panel keeps the time, the date and the
// readings in Ruslan Display. While idle a square piece drops into the well, lands with a flash and clears away.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#0f380f"
    property color muted: "#306230"
    property color accent: "#306230"
    property color link: "#0f380f"; property color neutral: "#60561a"; property color negative; property color positive: "#1e601e"
    property string face: "Ruslan Display"
    property date now: new Date()
    property real dropY: -2
    property int dropCol: 0
    property bool flash: false
    implicitWidth: 440
    implicitHeight: 436
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var stacks: [
        { n: "PROC", f: v(d.cpu), s: P.pct(d.cpu) + "%", c: w.accent },
        { n: "MEM", f: v(d.mem), s: P.pct(d.mem) + "%", c: w.link },
        gpu ? { n: "GPU", f: v(d.gpu), s: P.pct(d.gpu) + "%", c: w.neutral } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%", c: w.neutral },
        gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d), c: w.positive }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: w.positive }
    ]
    onStacksChanged: well.requestPaint()
    onDropYChanged: well.requestPaint()
    onFlashChanged: well.requestPaint()

    Rectangle {   // the well's frame
        x: 0; y: 0; width: 236; height: parent.height; color: "transparent"; border.color: w.text; border.width: 3
        Canvas {
            id: well
            anchors.fill: parent; anchors.margins: 6
            onPaint: {
                var g = getContext("2d"); g.reset()
                var cols = 11, rows = 21, s = Math.floor(Math.min(width / cols, height / rows)), ox = Math.floor((width - cols * s) / 2), oy = height - rows * s
                function blk(c, r, col, a) {
                    var x = ox + c * s, y = oy + r * s, b = Math.max(2, s * 0.18)
                    g.globalAlpha = a
                    g.fillStyle = Qt.darker(col, 1.6); g.fillRect(x, y, s, s)
                    g.fillStyle = Qt.lighter(col, 1.5); g.beginPath(); g.moveTo(x, y); g.lineTo(x + s, y); g.lineTo(x + s - b, y + b); g.lineTo(x + b, y + s - b); g.lineTo(x, y + s); g.closePath(); g.fill()
                    g.fillStyle = col; g.fillRect(x + b, y + b, s - 2 * b, s - 2 * b)
                    g.globalAlpha = 1
                }
                g.fillStyle = Qt.rgba(w.text.r, w.text.g, w.text.b, 0.06)   // faint grid
                for (var c0 = 0; c0 < cols; c0++) for (var r0 = 0; r0 < rows; r0++) g.fillRect(ox + c0 * s + s / 2 - 1, oy + r0 * s + s / 2 - 1, 2, 2)
                for (var i = 0; i < 4; i++) {
                    var h = Math.max(1, Math.round(rows * w.stacks[i].f / 100)), c = i * 3
                    for (var r = 0; r < h; r++) { blk(c, rows - 1 - r, w.stacks[i].c, 1); blk(c + 1, rows - 1 - r, w.stacks[i].c, 1) }
                }
                if (w.dropY >= 0) {   // the falling square piece
                    var dc = w.dropCol * 3, dr = Math.floor(w.dropY)
                    var col = w.flash ? Qt.lighter(w.text, 3) : w.text
                    blk(dc, dr, col, 1); blk(dc + 1, dr, col, 1); blk(dc, dr + 1, col, 1); blk(dc + 1, dr + 1, col, 1)
                }
            }
        }
    }

    Column {   // the side panel
        x: 254; y: 0; width: parent.width - 254; spacing: 4
        Text { text: "TIME"; color: w.muted; font.family: w.face; font.pixelSize: 15 }
        Text { text: Qt.formatTime(w.now, "HH:mm"); color: w.text; font.family: w.face; font.pixelSize: 44 }
        Text { text: Qt.formatDate(w.now, "ddd dd.MM").toUpperCase(); color: w.text; font.family: w.face; font.pixelSize: 16; bottomPadding: 10 }
        Repeater {
            model: w.stacks
            Row {
                spacing: 8
                Rectangle { width: 14; height: 14; anchors.verticalCenter: parent.verticalCenter; color: modelData.c; border.color: Qt.darker(modelData.c, 1.6); border.width: 2 }
                Column {
                    Text { text: modelData.n; color: w.muted; font.family: w.face; font.pixelSize: 13 }
                    Text { text: modelData.s; color: w.text; font.family: w.face; font.pixelSize: modelData.s.length > 6 ? 15 : 22 }
                }
            }
        }
        Item { width: 1; height: 6 }
        Text { text: "LEVEL  " + String(w.d.load || "0").split(" ")[0]; color: w.text; font.family: w.face; font.pixelSize: 14 }
        Text { text: "UP  " + P.uptime(w.d.uptime).toUpperCase(); color: w.text; font.family: w.face; font.pixelSize: 14 }
    }

    SequentialAnimation {   // idle: a square piece drops, lands with a flash and clears
        id: drop
        PropertyAction { target: w; property: "flash"; value: false }
        NumberAnimation { target: w; property: "dropY"; from: 0; to: 21 - 2 - Math.max(1, Math.round(21 * w.stacks[w.dropCol].f / 100)); duration: 2200 }
        PropertyAction { target: w; property: "flash"; value: true }
        PauseAnimation { duration: 240 }
        PropertyAction { target: w; property: "dropY"; value: -2 }
        PropertyAction { target: w; property: "flash"; value: false }
    }
    Timer { interval: 7000; running: w.motion; repeat: true; onTriggered: { w.dropCol = Math.floor(Math.random() * 4); drop.restart() } }
}
