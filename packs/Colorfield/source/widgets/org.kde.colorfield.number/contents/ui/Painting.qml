import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A colour-field painting: three soft rectangles on a ground. Each band grows and warms with its load
// (processor on top, memory in the middle, disk below). The catalogue number is the processor load.
Item {
    id: n
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#421c12"
    property color muted: "#926c5a"
    property color accent: "#d66028"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bodoni Moda"
    readonly property bool dark: text.r > 0.5
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real disk: v(d.disk)
    readonly property bool hasGpu: P.hasGpu(d)
    readonly property real gpu: v(d.gpu)
    readonly property color ground: dark ? "#42141c" : "#ce4c2a"
    readonly property var cold: dark ? ["#1a0a10", "#4a141c", "#24090f", "#3a0e18"] : ["#e8a854", "#b8402a", "#dc7a3a", "#c06a3a"]
    readonly property var hot: dark ? ["#3c1220", "#8c2632", "#5a1a22", "#6c1e2a"] : ["#fbd876", "#de5a36", "#f4a050", "#f08a4a"]
    implicitWidth: 340
    implicitHeight: col.implicitHeight

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Canvas {
            id: canvas
            Layout.fillWidth: true
            Layout.preferredHeight: width * 1.25
            property real a: n.cpu; property real b: n.mem; property real c: n.disk; property real e: n.gpu
            Behavior on a { NumberAnimation { duration: 2400; easing.type: Easing.InOutSine } }
            Behavior on b { NumberAnimation { duration: 2400; easing.type: Easing.InOutSine } }
            Behavior on c { NumberAnimation { duration: 2400; easing.type: Easing.InOutSine } }
            Behavior on e { NumberAnimation { duration: 2400; easing.type: Easing.InOutSine } }
            onAChanged: requestPaint(); onBChanged: requestPaint(); onCChanged: requestPaint(); onEChanged: requestPaint()
            // idle: now and then the bands' feathered edges breathe, the way a colour field seems to shimmer
            property real breath: 0
            onBreathChanged: requestPaint()
            SequentialAnimation {
                id: breatheA
                NumberAnimation { target: canvas; property: "breath"; to: 1; duration: 2200; easing.type: Easing.InOutSine }
                NumberAnimation { target: canvas; property: "breath"; to: 0; duration: 2600; easing.type: Easing.InOutSine }
            }
            Timer { interval: 14000; running: n.motion; repeat: true; onTriggered: breatheA.restart() }
            function blend(c1, c2, t) { return Qt.rgba(c1.r + (c2.r - c1.r) * t, c1.g + (c2.g - c1.g) * t, c1.b + (c2.b - c1.b) * t, 1) }
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.fillStyle = n.ground; g.fillRect(0, 0, width, height)
                var vals = [a, b, c], wts = [a + 30, b * 0.5 + 12, c + 30]
                if (n.hasGpu) { vals.push(e); wts.push(e * 0.4 + 10) }   // graphics: a thin fourth band at the foot
                var tot = 0; for (var j = 0; j < wts.length; j++) tot += wts[j]
                var m = width * 0.08, gap = height * 0.035, avail = height - 2 * m - (vals.length - 1) * gap, y = m
                for (var i = 0; i < vals.length; i++) {
                    var h = avail * wts[i] / tot
                    var col = blend(Qt.color(n.cold[i]), Qt.color(n.hot[i]), vals[i] / 100)
                    for (var k = 0; k < 9; k++) {   // feathered: nine layers, each a little smaller and stronger
                        var ins = k * (1.6 + 0.5 * breath)
                        g.globalAlpha = 0.17 + 0.03 * breath
                        g.fillStyle = col
                        g.fillRect(m + ins - 6, y + ins - 4, width - 2 * m - 2 * ins + 12, h - 2 * ins + 8)
                    }
                    g.globalAlpha = 1
                    y += h + gap
                }
            }
        }
        Text { Layout.topMargin: 12; text: "No. " + Math.round(n.cpu); color: n.text; font.family: n.face; font.weight: Font.Medium; font.pixelSize: 26 }
        Text { text: (n.hasGpu ? "Processor, Memory, Disk and Graphics" : "Processor, Memory and Disk") + (n.dark ? " on Maroon" : " on Red"); color: n.text; font.family: n.face; font.italic: true; font.pixelSize: 15 }
        Text { text: "oil on canvas · " + Math.round(n.mem) + " / " + Math.round(n.disk) + (n.hasGpu ? " / " + Math.round(n.gpu) : ""); color: n.muted; font.family: n.face; font.pixelSize: 13 }
        Text { visible: n.hasGpu; text: "graphics memory " + P.vram(n.d); color: n.muted; font.family: n.face; font.italic: true; font.pixelSize: 13 }
    }
}
