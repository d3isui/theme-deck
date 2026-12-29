import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A battle screen: the foe's plate (processor load) top-left, yours (memory) bottom-right, and the command box.
Item {
    id: b
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#283038"
    property color muted: "#707880"
    property color accent: "#38a848"
    property color link: "#3068c8"
    property color neutral: "#f0b818"
    property color negative: "#e84838"
    property color positive: "#48c050"
    property string px: "Press Start 2P"
    property bool blink: true
    implicitWidth: 500
    implicitHeight: col.implicitHeight
    Timer { interval: 500; running: b.motion; repeat: true; onTriggered: b.blink = !b.blink }
    onMotionChanged: if (!motion) blink = true

    function hpColor(f) { return f > 0.5 ? b.positive : (f > 0.2 ? b.neutral : b.negative) }
    readonly property real cpuHp: isFinite(Number(d.cpu)) ? Math.max(0, 100 - d.cpu) : 100
    readonly property real memHp: isFinite(Number(d.mem)) ? Math.max(0, 100 - d.mem) : 100
    readonly property int days: isFinite(Number(d.uptime)) ? Math.max(1, Math.floor(d.uptime / 86400) + 1) : 1

    component Plate: Rectangle {
        id: pl
        property string who: ""
        property string lv: ""
        property real hp: 100
        property string nums: ""
        property real exp: -1
        implicitWidth: 300; implicitHeight: lay.implicitHeight + 20
        radius: 8; color: Qt.rgba(1, 1, 1, 0.0); border.color: b.text; border.width: 3
        Rectangle { anchors.fill: parent; anchors.margins: 5; radius: 4; color: "transparent"; border.color: b.accent; border.width: 2; opacity: 0.8 }
        ColumnLayout {
            id: lay; anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top; anchors.margins: 12; spacing: 6
            RowLayout {
                Text { text: pl.who; color: b.text; font.family: b.px; font.pixelSize: 12; elide: Text.ElideRight; Layout.fillWidth: true }
                Text { text: pl.lv; color: b.text; font.family: b.px; font.pixelSize: 11 }
            }
            RowLayout {
                spacing: 6
                Rectangle { width: 30; height: 14; radius: 3; color: b.text
                    Text { anchors.centerIn: parent; text: "HP"; color: b.neutral; font.family: b.px; font.pixelSize: 8 } }
                Rectangle {
                    Layout.fillWidth: true; height: 12; radius: 3; color: "transparent"; border.color: b.text; border.width: 2
                    Rectangle { x: 2; y: 2; height: parent.height - 4; radius: 2
                        width: (parent.width - 4) * Math.max(0, Math.min(1, pl.hp / 100)); color: b.hpColor(pl.hp / 100)
                        Behavior on width { NumberAnimation { duration: 700; easing.type: Easing.OutCubic } } }
                }
            }
            Text { visible: pl.nums !== ""; text: pl.nums; color: b.text; font.family: b.px; font.pixelSize: 11; Layout.alignment: Qt.AlignRight }
            Rectangle { visible: pl.exp >= 0; Layout.fillWidth: true; height: 5; color: b.muted; opacity: 0.6
                Rectangle { height: parent.height; width: parent.width * Math.max(0, Math.min(1, pl.exp / 100)); color: b.link } }
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        Plate { who: "WILD LOAD"; lv: "Lv" + Math.min(99, Math.round((Number(b.d.procs) || 0) / 10)); hp: b.cpuHp; Layout.alignment: Qt.AlignLeft }
        Plate { who: String(b.info.host || "you").toUpperCase(); lv: "Lv" + Math.min(99, b.days); hp: b.memHp
                nums: Math.round(b.memHp) + "/100"; exp: Number(b.d.disk); Layout.alignment: Qt.AlignRight }
        Plate { visible: P.hasGpu(b.d); who: "ALLY GPU"; lv: "Lv" + Math.min(99, Math.round((Number(b.d.vramTotal) || 0) / 1073741824))
                hp: isFinite(Number(b.d.gpu)) ? Math.max(0, 100 - b.d.gpu) : 100; nums: "VRAM " + P.vram(b.d); exp: P.vramPct(b.d); Layout.alignment: Qt.AlignLeft }
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 92; radius: 8; color: "transparent"; border.color: b.text; border.width: 3
            Rectangle { anchors.fill: parent; anchors.margins: 5; radius: 4; color: "transparent"; border.color: b.link; border.width: 2; opacity: 0.7 }
            RowLayout {
                anchors.fill: parent; anchors.margins: 16; spacing: 16
                Text { text: "What will\n" + String(b.info.user || "you").toUpperCase() + " do?"; color: b.text; font.family: b.px; font.pixelSize: 11; lineHeight: 1.6; Layout.fillWidth: true }
                GridLayout {
                    columns: 2; rowSpacing: 10; columnSpacing: 14
                    Repeater {
                        model: ["FIGHT", "ITEMS", "PARTY", "RUN"]
                        Text { text: (index === 0 ? (b.blink ? "▶" : " ") : " ") + modelData; color: b.text; font.family: b.px; font.pixelSize: 11 }
                    }
                }
            }
        }
    }
}
