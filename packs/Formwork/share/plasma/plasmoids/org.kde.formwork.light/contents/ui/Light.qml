import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A concrete panel. Each tie hole is a processor core and fills with light as the core works; a slit of light
// moves across the panel from morning (left) to night (right).
Item {
    id: f
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#222222"
    property color muted: "#686864"
    property color accent: "#ce8c34"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Space Grotesk"
    property date now: new Date()
    readonly property bool dark: text.r > 0.5
    readonly property color well: dark ? "#0e0e0e" : "#464644"
    readonly property color lit: dark ? "#ffd68c" : "#ffe2ae"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 10000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 16) : []

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {
            Layout.fillWidth: true
            implicitHeight: 150
            // the slit: its position is the time of day
            readonly property real dayPos: (f.now.getHours() * 60 + f.now.getMinutes()) / 1440
            Rectangle {   // idle: the slit of daylight breathes
                id: glow; x: parent.width * parent.dayPos - 12; width: 26; height: parent.height; color: f.lit; opacity: 0.12
                SequentialAnimation {
                    id: glowA
                    NumberAnimation { target: glow; property: "opacity"; to: 0.34; duration: 1400; easing.type: Easing.InOutSine }
                    NumberAnimation { target: glow; property: "opacity"; to: 0.12; duration: 1800; easing.type: Easing.InOutSine }
                }
                Timer { interval: 7000; running: f.motion; repeat: true; onTriggered: glowA.restart() }
            }
            Rectangle { x: parent.width * parent.dayPos - 1; width: 3; height: parent.height; color: f.lit; opacity: 0.95 }
            Grid {
                anchors.centerIn: parent
                columns: Math.max(4, Math.ceil(Math.max(f.cores.length, 8) / 2))
                columnSpacing: 34; rowSpacing: 42
                Repeater {
                    model: Math.max(f.cores.length, 8)
                    Item {
                        width: 22; height: 22
                        readonly property real load: index < f.cores.length ? Math.max(0, Math.min(100, Number(f.cores[index]))) / 100 : 0
                        Rectangle { anchors.centerIn: parent; anchors.verticalCenterOffset: 1.5; width: 26; height: 26; radius: 13; color: Qt.lighter(f.dark ? "#2a2a2a" : "#d4d2cc", 1.12) }
                        Rectangle { anchors.centerIn: parent; width: 22; height: 22; radius: 11; color: f.well }
                        Rectangle { anchors.centerIn: parent; width: 22; height: 22; radius: 11; color: f.lit; opacity: parent.load
                            Behavior on opacity { NumberAnimation { duration: 800 } } }
                        Rectangle { anchors.centerIn: parent; width: 36; height: 36; radius: 18; color: f.lit; opacity: parent.load * 0.22 }
                    }
                }
            }
        }
        Text { Layout.topMargin: 10; text: Qt.formatTime(f.now, "HH:mm"); color: f.text; font.family: f.face; font.weight: Font.Light; font.pixelSize: 56; font.letterSpacing: 2 }
        Rectangle { Layout.fillWidth: true; height: 1; color: f.text; opacity: 0.15 }
        GridLayout {   // the readings: a small label over a large light numeral
            Layout.fillWidth: true; Layout.topMargin: 6
            columns: 3; columnSpacing: 18; rowSpacing: 10
            Repeater {
                model: [["processor", P.pct(f.d.cpu) + "%"], ["memory", P.pct(f.d.mem) + "%"], ["disk", P.pct(f.d.disk) + "%"]]
                    .concat(P.hasGpu(f.d) ? [["graphics", P.pct(f.d.gpu) + "%"], ["video memory", P.vram(f.d)]] : [])
                    .concat([["up", P.uptime(f.d.uptime)]])
                ColumnLayout {
                    spacing: 0; Layout.fillWidth: true
                    Text { text: modelData[0].toUpperCase(); color: f.muted; font.family: f.face; font.weight: Font.Medium; font.pixelSize: 12; font.letterSpacing: 2.4 }
                    Text { text: modelData[1]; color: f.text; font.family: f.face; font.weight: Font.Light; font.pixelSize: modelData[1].length > 8 ? 18 : 24 }
                }
            }
        }
    }
}
