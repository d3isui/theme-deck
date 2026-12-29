import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Everything drawn in hairline neon. The time sits in big white stencil numerals between two long white rules with
// slanted ends; behind it a pink hairline triangle; below, each reading is an outlined gauge filled by a single
// neon line, violet for the processor and memory, green for the graphics card.
Item {
    id: v
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#fafafc"
    property color muted: "#9692b0"
    property color accent: "#f01860"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Big Shoulders Stencil Display"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: v.now = new Date() }
    // idle: the pink hairline triangle glows up now and then
    property real glow: 0
    onGlowChanged: lines.requestPaint()
    SequentialAnimation {
        id: glowA
        NumberAnimation { target: v; property: "glow"; to: 1; duration: 380; easing.type: Easing.OutQuad }
        NumberAnimation { target: v; property: "glow"; to: 0; duration: 1100; easing.type: Easing.InOutSine }
    }
    Timer { interval: 7000; running: v.motion; repeat: true; onTriggered: glowA.restart() }
    function f(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var gauges: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%", f: f(d.cpu), c: "#7460e2" },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: f(d.mem), c: "#7460e2" }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: f(d.gpu), c: "#56e280" },
        { n: "VIDEO MEMORY", s: P.vram(d), f: f(P.vramPct(d)), c: "#56e280" }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Item {
            Layout.fillWidth: true; implicitHeight: 128
            Canvas {
                id: lines
                anchors.fill: parent
                onWidthChanged: requestPaint()
                onPaint: {
                    var g = getContext("2d"); g.reset(); var W = width
                    g.fillStyle = v.text
                    g.beginPath(); g.moveTo(0, 10); g.lineTo(W * 0.3, 10); g.lineTo(W * 0.3 - 6, 16); g.lineTo(0, 16); g.closePath(); g.fill()
                    g.beginPath(); g.moveTo(W * 0.7 + 6, 10); g.lineTo(W, 10); g.lineTo(W, 16); g.lineTo(W * 0.7, 16); g.closePath(); g.fill()
                    g.strokeStyle = "#f01860"; g.lineWidth = 1.4 + 2.2 * v.glow; g.shadowColor = "#f01860"; g.shadowBlur = 10 * v.glow; g.beginPath(); g.moveTo(W * 0.2, 40); g.lineTo(W * 0.8, 40); g.lineTo(W * 0.5, 126); g.closePath(); g.stroke()
                }
            }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatDate(v.now, "ddd").toUpperCase().split("").join("  "); color: v.text; font.family: v.face; font.pixelSize: 22; font.weight: Font.ExtraBold }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 22; text: Qt.formatTime(v.now, "hh:mm"); color: v.text; font.family: v.face; font.pixelSize: 86; font.weight: Font.ExtraBold }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(v.now, "d MMMM yyyy").toUpperCase(); color: v.muted; font.family: v.face; font.pixelSize: 15; font.weight: Font.Bold; font.letterSpacing: 4 }
        Repeater {
            model: v.gauges
            RowLayout {
                Layout.fillWidth: true; spacing: 10
                Text { text: modelData.n; color: v.muted; font.family: v.face; font.pixelSize: 16; font.weight: Font.Bold; font.letterSpacing: 2; Layout.preferredWidth: 124 }
                Item {
                    Layout.fillWidth: true; implicitHeight: 14
                    Rectangle { anchors.fill: parent; color: "transparent"; border.color: modelData.c; border.width: 1 }
                    Rectangle { x: 3; anchors.verticalCenter: parent.verticalCenter; height: 2; width: Math.max(2, (parent.width - 6) * modelData.f / 100); color: modelData.c }
                    Rectangle { x: 3 + (parent.width - 6) * modelData.f / 100 - 1; anchors.verticalCenter: parent.verticalCenter; width: 2; height: 10; color: "#f01860" }
                }
                Text { text: modelData.s; color: v.text; font.family: v.face; font.pixelSize: 18; font.weight: Font.Bold; font.letterSpacing: 1.5; Layout.minimumWidth: 96; horizontalAlignment: Text.AlignRight }
            }
        }
    }
}
