import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A 1920s bathhouse wall. A plaque with the clock in wide-set Josefin Sans and a little tub that steams now and then;
// under a brass rule, four rows of terrazzo tiles, glazed rose as far as each reading goes: processor, memory,
// graphics load and video memory used / total (disk and swap when there's no graphics card).
Item {
    id: rw
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#42282e"
    property color muted: "#927278"
    property color accent: "#ba5e72"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Josefin Sans"
    readonly property color rose: "#cc7c8c"
    readonly property color mint: "#7ebeaa"
    readonly property color brass: "#b8965a"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 356
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: rw.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [
        { n: "PROCESSOR", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "MEMORY", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "GRAPHICS", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "VIDEO MEMORY", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Text { x: 4; y: 2; text: "THE BATHS ARE OPEN"; color: rw.muted; font.family: rw.face; font.pixelSize: 13; font.weight: Font.DemiBold; font.letterSpacing: 4 }
    Text { x: 0; y: 20; text: Qt.formatTime(rw.now, "h:mm"); color: rw.text; font.family: rw.face; font.pixelSize: 68; font.weight: Font.Light; font.letterSpacing: 6 }
    Text { x: 4; y: 102; text: Qt.formatDate(rw.now, "dddd d MMMM").toUpperCase(); color: rw.accent; font.family: rw.face; font.pixelSize: 15; font.weight: Font.DemiBold; font.letterSpacing: 3 }

    Item {   // the little tub, and its steam
        id: tub; anchors.right: parent.right; anchors.rightMargin: 8; y: 8; width: 110; height: 110
        Canvas {
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.fillStyle = rw.rose; g.strokeStyle = rw.brass; g.lineWidth = 2
                g.beginPath(); g.moveTo(14, 64); g.lineTo(96, 64); g.quadraticCurveTo(94, 92, 72, 94); g.lineTo(38, 94); g.quadraticCurveTo(16, 92, 14, 64); g.closePath(); g.fill(); g.stroke()
                g.fillStyle = rw.brass; g.fillRect(8, 60, 94, 5)
                g.beginPath(); g.arc(30, 100, 4, 0, 7); g.fill(); g.beginPath(); g.arc(80, 100, 4, 0, 7); g.fill()
                g.strokeStyle = rw.brass; g.lineWidth = 3; g.beginPath(); g.moveTo(92, 60); g.lineTo(92, 40); g.quadraticCurveTo(92, 32, 84, 32); g.lineTo(78, 32); g.stroke()
                g.fillStyle = rw.mint; for (var i = 0; i < 5; i++) { g.beginPath(); g.arc(28 + i * 14, 58, 6, Math.PI, 0); g.fill() }   // bubbles
            }
        }
        Repeater {
            model: 3
            Canvas {   // a wisp of steam
                id: wisp
                x: 30 + index * 18; y: 22; width: 16; height: 36; opacity: rw.motion ? 0 : 0.5
                onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = rw.muted; g.lineWidth = 2.2; g.lineCap = "round"
                           g.beginPath(); g.moveTo(8, 34); g.bezierCurveTo(1, 26, 15, 18, 8, 10); g.bezierCurveTo(4, 6, 8, 2, 10, 1); g.stroke() }
                SequentialAnimation {
                    id: rise
                    PauseAnimation { duration: index * 260 }
                    ParallelAnimation {
                        NumberAnimation { target: wisp; property: "y"; from: 24; to: -2; duration: 2400; easing.type: Easing.OutSine }
                        SequentialAnimation {
                            NumberAnimation { target: wisp; property: "opacity"; from: 0; to: 0.75; duration: 700 }
                            NumberAnimation { target: wisp; property: "opacity"; to: 0; duration: 1700; easing.type: Easing.InQuad }
                        }
                    }
                }
                Timer { interval: 8000; running: rw.motion; repeat: true; triggeredOnStart: true; onTriggered: rise.restart() }
            }
        }
    }

    Rectangle { x: 0; y: 128; width: parent.width; height: 1; color: rw.brass }
    Rectangle { x: 0; y: 131; width: parent.width; height: 1; color: rw.brass; opacity: 0.6 }

    Column {
        x: 0; y: 144; width: parent.width; spacing: 12
        Repeater {
            model: rw.rows
            Item {
                width: parent.width; height: 34
                Text { x: 0; y: 0; text: modelData.n; color: rw.muted; font.family: rw.face; font.pixelSize: 13; font.weight: Font.DemiBold; font.letterSpacing: 2 }
                Text { anchors.right: parent.right; y: 0; text: modelData.s; color: rw.text; font.family: rw.face; font.pixelSize: 15; font.weight: Font.DemiBold; font.letterSpacing: 1 }
                Canvas {
                    y: 16; width: parent.width; height: 18
                    property real f: modelData.f
                    property int row: index
                    onFChanged: requestPaint()
                    onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var n = 16, gap = 3, tw = (width - gap * (n - 1)) / n
                        var lit = n * f / 100
                        for (var i = 0; i < n; i++) {
                            var x = i * (tw + gap)
                            g.fillStyle = Qt.rgba(rw.muted.r, rw.muted.g, rw.muted.b, 0.18); g.fillRect(x, 0, tw, 18)
                            var part = Math.max(0, Math.min(1, lit - i))
                            if (part > 0) { g.fillStyle = rw.rose; g.fillRect(x, 0, tw * part, 18) }
                            // terrazzo chips, the same scatter on every visit
                            var cols = [rw.mint, rw.brass, "#963a4c", "#ffffff"]
                            for (var c = 0; c < 3; c++) {
                                var h = (i * 7 + c * 13 + row * 5) % 17
                                g.fillStyle = cols[(i + c + row) % 4]; g.globalAlpha = part > 0 ? 0.85 : 0.45
                                g.beginPath(); g.arc(x + 3 + (h % 9) * (tw - 6) / 9, 4 + (h % 5) * 2.6, 1.1 + (h % 3) * 0.35, 0, 7); g.fill()
                            }
                            g.globalAlpha = 1
                        }
                    }
                }
            }
        }
    }
    Text {
        anchors.left: parent.left; anchors.bottom: parent.bottom
        text: (isFinite(Number(d.cpuTemp)) ? "WATER " + Math.round(d.cpuTemp) + "°C   ·   " : "") + "OPEN " + P.uptime(d.uptime).toUpperCase()
        color: rw.muted; font.family: rw.face; font.pixelSize: 13; font.weight: Font.DemiBold; font.letterSpacing: 2
    }
}
