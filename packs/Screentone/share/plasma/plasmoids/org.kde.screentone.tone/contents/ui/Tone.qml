import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A manga panel. The time is set in heavy black ink with slash marks, and each reading is a strip shaded with
// screentone: halftone dots that swell from nothing to solid along the strip, as far as the reading reaches.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f6f8fa"
    property color muted: "#96a2b2"
    property color accent: "#b8cce2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Dela Gothic One"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var strips: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d), f: v(P.vramPct(d)) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Item {
            Layout.fillWidth: true; implicitHeight: 112
            Canvas {   // slash marks behind the clock
                id: slashes
                anchors.fill: parent
                transform: Translate { id: slashT }   // idle: the speed slashes swipe back in now and then
                SequentialAnimation {
                    id: swipeA
                    ParallelAnimation {
                        NumberAnimation { target: slashT; property: "x"; from: 0; to: 40; duration: 140; easing.type: Easing.InQuad }
                        NumberAnimation { target: slashes; property: "opacity"; to: 0; duration: 140 }
                    }
                    ParallelAnimation {
                        NumberAnimation { target: slashT; property: "x"; from: -30; to: 0; duration: 320; easing.type: Easing.OutCubic }
                        NumberAnimation { target: slashes; property: "opacity"; to: 1; duration: 260 }
                    }
                }
                Timer { interval: 7000; running: t.motion; repeat: true; onTriggered: swipeA.restart() }
                onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = t.accent
                    for (var i = 0; i < 4; i++) { var x = width - 30 - i * 18; g.beginPath(); g.moveTo(x, 8); g.lineTo(x + 8, 8); g.lineTo(x - 22, 100 - i * 10); g.closePath(); g.fill() } }
            }
            Text { x: 2; y: 4; text: Qt.formatTime(t.now, "h:mm"); color: t.text; font.family: t.face; font.pixelSize: 66 }
            Text { x: 6; y: 90; text: Qt.formatDate(t.now, "dddd d MMMM").toUpperCase(); color: t.muted; font.family: t.face; font.pixelSize: 13; font.letterSpacing: 3 }
        }
        Repeater {
            model: t.strips
            RowLayout {
                Layout.fillWidth: true; spacing: 10
                Text { text: modelData.n; color: t.text; font.family: t.face; font.pixelSize: 18; Layout.preferredWidth: 64 }
                Canvas {
                    Layout.fillWidth: true; height: 26
                    property real f: modelData.f
                    onFChanged: requestPaint(); onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset()
                        g.strokeStyle = t.text; g.lineWidth = 2; g.strokeRect(1, 1, width - 2, height - 2)
                        var reach = (width - 6) * f / 100, step = 6
                        g.fillStyle = t.accent
                        for (var x = 6; x < reach; x += step) {
                            var r = Math.min(3.2, 0.4 + 3.0 * x / Math.max(1, reach))
                            for (var y = 6, row = 0; y < height - 3; y += step, row++) { g.beginPath(); g.arc(x + (row % 2 ? 3 : 0), y, r, 0, 2 * Math.PI); g.fill() }
                        }
                    }
                }
                Text { text: modelData.s; color: t.text; font.family: t.face; font.pixelSize: 16; Layout.minimumWidth: 96; horizontalAlignment: Text.AlignRight }
            }
        }
    }
}
