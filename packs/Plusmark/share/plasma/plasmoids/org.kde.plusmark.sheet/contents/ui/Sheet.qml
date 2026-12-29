import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A character reference sheet for the machine. Swatch chips down the side; an "expression" panel whose little face
// changes with the busiest reading (calm, focused, sweating, dizzy); and plus-mark meters that fill pixel by pixel.
Item {
    id: r
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0ecfc"
    property color muted: "#a096c8"
    property color accent: "#f01edc"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Silkscreen"
    property date now: new Date()
    readonly property color cy: "#28e6fa"
    readonly property color mg: "#f01edc"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var stats: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d), f: v(P.vramPct(d)) }] : [])
    // idle: the face blinks now and then
    property bool blinking: false
    Timer { interval: 5200; running: r.motion; repeat: true; onTriggered: { r.blinking = true; unblink.restart() } }
    Timer { id: unblink; interval: 170; onTriggered: r.blinking = false }
    readonly property real peak: Math.max.apply(null, stats.map(function (x) { return x.f }))
    readonly property var mood: peak > 90 ? ["@_@", "dizzy"] : peak > 70 ? [">_<", "sweating"] : peak > 35 ? ["-_-", "focused"] : ["^_^", "chillin"]

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true; spacing: 12
            Column { spacing: 4
                Repeater { model: ["#0e0a1a", "#28e6fa", "#f01edc", "#ece8f8", "#beb4f0"]; Rectangle { width: 16; height: 16; color: modelData; border.color: "#beb4f0"; border.width: 1 } } }
            Column {
                Layout.fillWidth: true; spacing: 2
                Row { spacing: 8
                    Text { text: "+"; color: r.mg; font.family: r.face; font.pixelSize: 40; font.weight: Font.Bold }
                    Text { text: Qt.formatTime(r.now, "h:mm"); color: r.text; font.family: r.face; font.pixelSize: 48; font.weight: Font.Bold } }
                Rectangle { width: 160; height: 3; color: r.mg }
                Text { text: Qt.formatDate(r.now, "ddd d MMM").toUpperCase(); color: r.muted; font.family: r.face; font.pixelSize: 13 }
            }
            Rectangle {   // the expression panel
                width: 104; height: 104; color: "transparent"; border.color: r.cy; border.width: 2
                Column { anchors.centerIn: parent; spacing: 4
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: r.blinking ? r.mood[0].replace(/[^_]/g, "-") : r.mood[0]; color: r.mg; font.family: r.face; font.pixelSize: 26; font.weight: Font.Bold }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: r.mood[1]; color: r.cy; font.family: r.face; font.pixelSize: 11 } }
            }
        }
        Repeater {
            model: r.stats
            RowLayout {
                Layout.fillWidth: true; spacing: 8
                readonly property int lit: Math.round(modelData.f / 5)
                Text { text: "+" + modelData.n; color: index % 2 ? r.mg : r.cy; font.family: r.face; font.pixelSize: 14; font.weight: Font.Bold; Layout.preferredWidth: 64 }
                Row {
                    Layout.fillWidth: true; spacing: 2
                    Repeater { model: 20; Rectangle { width: 9; height: 14; color: index < parent.parent.lit ? ((index % 2) ? "#f01edc" : "#28e6fa") : "transparent"; border.color: "#4a3e78"; border.width: 1 } }
                }
                Text { text: modelData.s; color: r.text; font.family: r.face; font.pixelSize: 12; Layout.minimumWidth: 88; horizontalAlignment: Text.AlignRight }
            }
        }
    }
}
