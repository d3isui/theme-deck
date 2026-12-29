import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A silk dye-works. The clock in Alegreya italic over a twisted thread; four skeins hang from it, each over its own
// vat, and the dye in every vat stands at its reading: processor, memory, graphics load and video memory used / total
// (disk and swap when there's no graphics card). Now and then one skein dips into its vat.
Item {
    id: mb
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0e4ee"
    property color muted: "#ac94aa"
    property color accent: "#c4a0d4"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Alegreya"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 376
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: mb.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var vats: [
        { n: "processor", dye: "#8a3f8e", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", dye: "#b078be", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", dye: "#5a2e7a", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", dye: "#5a2e7a", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", dye: "#c0587a", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", dye: "#c0587a", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    readonly property int lot: Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000)
    property int dipping: -1

    Text { x: 6; y: 0; text: Qt.formatTime(mb.now, "h:mm"); color: mb.text; font.family: mb.face; font.italic: true; font.pixelSize: 58; font.weight: Font.DemiBold }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 6; y: 14; spacing: 0
        Text { anchors.right: parent.right; text: Qt.formatDate(mb.now, "dddd"); color: mb.text; font.family: mb.face; font.pixelSize: 20 }
        Text { anchors.right: parent.right; text: Qt.formatDate(mb.now, "d MMMM"); color: mb.muted; font.family: mb.face; font.pixelSize: 17 }
        Text { anchors.right: parent.right; text: "dye lot " + mb.lot; color: mb.accent; font.family: mb.face; font.italic: true; font.pixelSize: 15 }
    }

    Canvas {   // the thread the skeins hang from
        id: line; x: 0; y: 92; width: parent.width; height: 12
        onWidthChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width
            var cols = ["#c4a0d4", "#8a3f8e"]
            for (var k = 0; k < 2; k++) {
                g.strokeStyle = cols[k]; g.lineWidth = 1.6; g.beginPath()
                for (var x = 0; x <= W; x += 2) { var yy = 6 + 2 * Math.sin(2 * Math.PI * x / 22 + Math.PI * k); if (x === 0) g.moveTo(x, yy); else g.lineTo(x, yy) }
                g.stroke()
            }
        }
    }

    Row {
        id: row
        anchors.horizontalCenter: parent.horizontalCenter; y: 98; spacing: 14
        Repeater {
            model: mb.vats
            Item {
                width: 100; height: 240
                Item {   // the skein: hangs over its vat, and dips when it's its turn
                    id: sk; x: 34; width: 32; height: 60
                    y: mb.dipping === index ? 58 : 0
                    Behavior on y { NumberAnimation { duration: 900; easing.type: Easing.InOutSine } }
                    Canvas {
                        anchors.fill: parent
                        onPaint: {
                            var g = getContext("2d"); g.reset(); var cx = 16
                            g.lineWidth = 3; g.strokeStyle = Qt.rgba(mb.text.r, mb.text.g, mb.text.b, 0.5)   // undyed silk
                            g.beginPath(); g.moveTo(cx, 2); g.bezierCurveTo(cx - 13, 12, cx - 11, 46, cx, 52); g.bezierCurveTo(cx + 11, 46, cx + 13, 12, cx, 2); g.stroke()
                            g.strokeStyle = modelData.dye; g.lineWidth = 3
                            g.beginPath(); g.moveTo(cx - 10.5, 34); g.bezierCurveTo(cx - 9, 46, cx - 4, 51, cx, 52); g.bezierCurveTo(cx + 4, 51, cx + 9, 46, cx + 10.5, 34); g.stroke()
                            g.strokeStyle = Qt.rgba(mb.text.r, mb.text.g, mb.text.b, 0.5); g.lineWidth = 1.2; g.beginPath(); g.moveTo(cx - 6, 10); g.lineTo(cx + 6, 18); g.stroke()
                        }
                    }
                }
                Canvas {   // the vat and the dye standing in it
                    id: vat; y: 74; width: 100; height: 116
                    property real f: modelData.f
                    onFChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var x0 = 8, x1 = 92, top = 10, bot = 108
                        function tub() { g.beginPath(); g.moveTo(x0, top); g.lineTo(x0 + 4, bot - 12); g.quadraticCurveTo(x0 + 6, bot, x0 + 18, bot); g.lineTo(x1 - 18, bot); g.quadraticCurveTo(x1 - 6, bot, x1 - 4, bot - 12); g.lineTo(x1, top) }
                        g.fillStyle = Qt.rgba(mb.text.r, mb.text.g, mb.text.b, 0.06); tub(); g.closePath(); g.fill()
                        g.save(); tub(); g.closePath(); g.clip()
                        var lvl = bot - (bot - top - 6) * f / 100
                        g.fillStyle = modelData.dye; g.beginPath(); g.moveTo(0, lvl)
                        for (var x = 0; x <= 100; x += 4) g.lineTo(x, lvl + 1.8 * Math.sin(x / 7))
                        g.lineTo(100, 120); g.lineTo(0, 120); g.closePath(); g.fill()
                        g.fillStyle = "rgba(255,255,255,0.18)"; g.fillRect(0, lvl - 1, 100, 3)
                        g.restore()
                        g.strokeStyle = Qt.rgba(mb.text.r, mb.text.g, mb.text.b, 0.55); g.lineWidth = 2; tub(); g.stroke()
                        g.strokeStyle = "#d6b060"; g.lineWidth = 2; g.beginPath(); g.moveTo(x0 + 1, top + 18); g.lineTo(x1 - 1, top + 18); g.stroke()   // the brass hoop
                        g.beginPath(); g.moveTo(x0 + 3, top + 70); g.lineTo(x1 - 3, top + 70); g.stroke()
                    }
                }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 194; text: modelData.n; color: mb.muted; font.family: mb.face; font.italic: true; font.pixelSize: 16 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 214; text: modelData.s; color: mb.text; font.family: mb.face; font.pixelSize: modelData.s.length > 6 ? 15 : 19; font.weight: Font.DemiBold }
            }
        }
    }
    Timer {   // idle: one skein at a time dips into its vat and comes back up
        interval: 9000; running: mb.motion; repeat: true
        property int k: 0
        onTriggered: { mb.dipping = k % mb.vats.length; k++; rise.restart() }
    }
    Timer { id: rise; interval: 1500; onTriggered: mb.dipping = -1 }
    onMotionChanged: if (!motion) dipping = -1
    Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; text: "steeping " + P.uptime(d.uptime) + "   ·   load " + String(d.load || "0").split(" ")[0]; color: mb.muted; font.family: mb.face; font.italic: true; font.pixelSize: 15 }
}
