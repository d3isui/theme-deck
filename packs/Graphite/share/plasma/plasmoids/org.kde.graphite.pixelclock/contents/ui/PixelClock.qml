import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Blocky digits over a row of bars, one per processor core, like an audio visualiser.
Item {
    id: p
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e4e4e4"
    property color muted: "#848484"
    property color accent: "#e4e4e4"
    property color link: "#c4c4c4"
    property color neutral: "#decc92"
    property color negative: "#e8867c"
    property color positive: "#b0ceb0"
    property string pixel: "Silkscreen"
    property date now: new Date()
    implicitWidth: 520
    implicitHeight: col.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : [0, 0, 0, 0, 0, 0, 0, 0]

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        RowLayout {
            Layout.fillWidth: true
            Row {   // idle: the colon blinks with the seconds (its own glyph, so the digits stay put)
                Text { text: Qt.formatTime(p.now, "hh"); color: p.text; font.family: p.pixel; font.pixelSize: 92; lineHeight: 0.85 }
                Text { text: ":"; color: p.text; font.family: p.pixel; font.pixelSize: 92; lineHeight: 0.85; opacity: !p.motion || p.now.getSeconds() % 2 === 0 ? 1 : 0.15 }
                Text { text: Qt.formatTime(p.now, "mm"); color: p.text; font.family: p.pixel; font.pixelSize: 92; lineHeight: 0.85 }
            }
            Item { Layout.fillWidth: true }
            ColumnLayout {
                spacing: 2; Layout.alignment: Qt.AlignBottom; Layout.bottomMargin: 14
                Text { text: Qt.formatDate(p.now, "yyyy-MM-dd"); color: p.muted; font.family: p.pixel; font.pixelSize: 14; Layout.alignment: Qt.AlignRight }
                Text { text: (isFinite(Number(p.d.cpu)) ? Math.round(p.d.cpu) : "--") + "% cpu"; color: p.text; font.family: p.pixel; font.pixelSize: 14; Layout.alignment: Qt.AlignRight }
            }
        }
        Rectangle { Layout.fillWidth: true; height: 1; color: p.text; opacity: 0.25 }
        Item {
            Layout.fillWidth: true
            implicitHeight: 120
            Row {
                anchors.fill: parent; anchors.topMargin: 8
                spacing: 6
                Repeater {
                    model: p.cores
                    Item {
                        width: (parent.width - (p.cores.length - 1) * 6) / p.cores.length
                        height: parent.height
                        readonly property real v: isFinite(Number(modelData)) ? Number(modelData) : 0
                        Rectangle {
                            anchors.bottom: parent.bottom
                            width: parent.width
                            height: Math.max(3, parent.height * v / 100)
                            color: p.text; opacity: 0.9
                            Behavior on height { NumberAnimation { duration: 450; easing.type: Easing.OutCubic } }
                            Rectangle { width: parent.width; height: 3; color: p.text; opacity: 0.6; anchors.bottom: parent.top; anchors.bottomMargin: 2 }
                        }
                    }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Text { text: "mem " + P.pct(p.d.mem) + "%"; color: p.muted; font.family: p.pixel; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { visible: P.hasGpu(p.d); text: "gpu " + P.pct(p.d.gpu) + "% · vram " + P.vram(p.d); color: p.muted; font.family: p.pixel; font.pixelSize: 12 }
            Item { Layout.fillWidth: true; visible: P.hasGpu(p.d) }
            Text { text: "up " + P.uptime(p.d.uptime); color: p.muted; font.family: p.pixel; font.pixelSize: 12 }
        }
    }
}
