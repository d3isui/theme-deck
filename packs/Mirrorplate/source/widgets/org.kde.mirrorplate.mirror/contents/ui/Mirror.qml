import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A perfectly symmetrical armour graphic. Mirrored lilac, plum and orange plates frame the time at the centre; below,
// each reading is a pair of lime bars growing outward from the middle in both directions at once.
Item {
    id: m
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f2f0fa"
    property color muted: "#aaa0c8"
    property color accent: "#befa00"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bebas Neue"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    // idle: power pulses along the lime traces now and then
    property real pulse: 0
    onPulseChanged: plates.requestPaint()
    SequentialAnimation {
        id: pulseA
        NumberAnimation { target: m; property: "pulse"; to: 1; duration: 240; easing.type: Easing.OutQuad }
        NumberAnimation { target: m; property: "pulse"; to: 0; duration: 900; easing.type: Easing.InQuad }
    }
    Timer { interval: 6000; running: m.motion; repeat: true; onTriggered: pulseA.restart() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var pairs: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEMORY", s: P.vram(d), f: v(P.vramPct(d)) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {
            Layout.fillWidth: true; implicitHeight: 120
            Canvas {
                id: plates
                anchors.fill: parent
                onWidthChanged: requestPaint()
                onPaint: {
                    var g = getContext("2d"); g.reset(); var W = width, H = height
                    function side(sx) {
                        function X(x) { return sx > 0 ? x : W - x }
                        function poly(pts, c) { g.fillStyle = c; g.beginPath(); for (var i = 0; i < pts.length; i++) g.lineTo(X(pts[i][0]), pts[i][1]); g.closePath(); g.fill() }
                        poly([[0, 0], [70, 0], [110, 40], [110, 70], [60, 70], [60, 40], [0, 40]], "#9262ce")
                        poly([[0, 50], [40, 50], [70, 80], [70, 112], [0, 112]], "#8a2870")
                        poly([[78, 84], [112, 84], [124, 96], [124, 112], [90, 112], [78, 100]], "#fc8c0a")
                        g.strokeStyle = Qt.rgba(0.745, 0.98, 0, 0.55 + 0.45 * m.pulse); g.lineWidth = 1.4 + 1.2 * m.pulse; g.beginPath(); g.moveTo(X(118), 10); g.lineTo(X(130), 22); g.lineTo(X(130), 60); g.lineTo(X(142), 72); g.stroke()
                        g.beginPath(); g.arc(X(142), 76, 3.5, 0, 2 * Math.PI); g.stroke()
                    }
                    side(1); side(-1)
                }
            }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: Qt.formatTime(m.now, "hh:mm"); color: m.text; font.family: m.face; font.pixelSize: 84 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 94; text: Qt.formatDate(m.now, "ddd · d MMM").toUpperCase(); color: "#befa00"; font.family: m.face; font.pixelSize: 20; font.letterSpacing: 3 }
        }
        Repeater {
            model: m.pairs
            ColumnLayout {
                Layout.fillWidth: true; spacing: 1
                Text { Layout.alignment: Qt.AlignHCenter; text: modelData.n + "  ·  " + modelData.s; color: m.muted; font.family: m.face; font.pixelSize: 16; font.letterSpacing: 2 }
                Item {
                    Layout.fillWidth: true; implicitHeight: 10
                    Rectangle { anchors.fill: parent; color: "transparent"; border.color: "#3c3250"; border.width: 1 }
                    Rectangle { anchors.right: parent.horizontalCenter; y: 2; height: 6; width: (parent.width / 2 - 2) * modelData.f / 100; color: "#befa00" }
                    Rectangle { anchors.left: parent.horizontalCenter; y: 2; height: 6; width: (parent.width / 2 - 2) * modelData.f / 100; color: "#befa00" }
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 2; height: parent.height; color: "#fc8c0a" }
                }
            }
        }
    }
}
