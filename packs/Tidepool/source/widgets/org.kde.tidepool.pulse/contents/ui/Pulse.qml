import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A terminal-monitor panel: boxes drawn with hairlines, their titles set into the top border.
Item {
    id: u
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ebdbb2"
    property color muted: "#928374"
    property color accent: "#689d6a"
    property color link: "#83a598"
    property color neutral: "#fabd2f"
    property color negative: "#fb4934"
    property color positive: "#b8bb26"
    property color pink: "#d3869b"
    property string mono: "monospace"
    property date now: new Date()
    implicitWidth: 540
    implicitHeight: col.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: u.now = new Date() }
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : []

    component Box: Item {
        id: box
        property string title: ""
        property string note: ""
        property color tint: u.link
        default property alias content: inner.data
        implicitHeight: inner.childrenRect.height + 26
        Layout.fillWidth: true
        Rectangle { y: 8; width: parent.width; height: parent.height - 8; color: "transparent"; border.color: box.tint; border.width: 1; radius: 4; opacity: 0.55 }
        Rectangle {   // idle: a live dot blinks beside the first box title, every second
            visible: box.title === "¹cpu"; x: tl.implicitWidth + 22; y: 5; width: 6; height: 6; radius: 3; color: box.tint
            opacity: !u.motion || u.now.getSeconds() % 2 === 0 ? 1 : 0.2
        }
        Rectangle { x: 10; y: 0; width: tl.implicitWidth + 10; height: 16; color: "transparent"
            Text { id: tl; x: 5; text: box.title; color: box.tint; font.family: u.mono; font.pixelSize: 13; font.bold: true }
        }
        Text { anchors.right: parent.right; anchors.rightMargin: 12; y: 0; text: box.note; color: u.muted; font.family: u.mono; font.pixelSize: 12 }
        Item { id: inner; x: 12; y: 20; width: parent.width - 24; height: childrenRect.height }
    }
    component Meter: RowLayout {
        property string label: ""
        property real v: NaN
        property color tint: u.link
        property string rtext: ""
        width: parent ? parent.width : 200
        spacing: 6
        Text { text: label; color: u.text; font.family: u.mono; font.pixelSize: 12; Layout.preferredWidth: 34 }
        Item {
            Layout.fillWidth: true; implicitHeight: 9
            Rectangle { anchors.fill: parent; color: u.muted; opacity: 0.18; radius: 2 }
            Rectangle { height: parent.height; radius: 2; color: tint
                        width: parent.width * Math.max(0, Math.min(1, (isFinite(v) ? v : 0) / 100))
                        Behavior on width { NumberAnimation { duration: 500; easing.type: Easing.OutCubic } } }
        }
        Text { text: rtext !== "" ? rtext : (isFinite(v) ? Math.round(v) + "%" : "--"); color: u.text; font.family: u.mono; font.pixelSize: 12
               Layout.preferredWidth: 56; horizontalAlignment: Text.AlignRight }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Box {
            title: "¹cpu"; note: Qt.formatTime(u.now, "hh:mm:ss") + (isFinite(Number(u.d.cpuTemp)) ? "  " + Math.round(u.d.cpuTemp) + "°C" : ""); tint: u.link
            Column {
                width: parent.width; spacing: 4
                Meter { label: "CPU"; v: Number(u.d.cpu); tint: u.accent }
                Grid {
                    width: parent.width; columns: 2; columnSpacing: 14; rowSpacing: 2
                    Repeater {
                        model: u.cores.slice(0, 16)
                        Meter { width: (parent.width - 14) / 2; label: "C" + index; v: Number(modelData); tint: u.link }
                    }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true; spacing: 8
            Box {
                title: "²mem"; tint: u.pink
                Column { width: parent.width; spacing: 4
                    Meter { label: "used"; v: Number(u.d.mem); tint: u.pink; rtext: P.bytes(u.d.memUsed, 1) }
                    Meter { label: "swap"; v: u.d.swapTotal > 0 ? 100 * u.d.swapUsed / u.d.swapTotal : NaN; tint: u.pink; rtext: P.bytes(u.d.swapUsed, 1) }
                    Meter { label: "disk"; v: Number(u.d.disk); tint: u.neutral; rtext: P.bytes(u.d.diskUsed, 0) }
                }
            }
            Box {
                title: "³net"; tint: u.accent
                Column { width: parent.width; spacing: 4
                    Text { text: "▼ " + P.rate(u.d.rx); color: u.text; font.family: u.mono; font.pixelSize: 12 }
                    Text { text: "▲ " + P.rate(u.d.tx); color: u.text; font.family: u.mono; font.pixelSize: 12 }
                    Text { text: "up " + P.uptime(u.d.uptime); color: u.muted; font.family: u.mono; font.pixelSize: 12 }
                }
            }
        }
        Box {
            visible: P.hasGpu(u.d)
            title: "⁴gpu"; note: isFinite(Number(u.d.gpuTemp)) ? Math.round(u.d.gpuTemp) + "°C" : ""; tint: u.neutral
            Column { width: parent.width; spacing: 4
                Meter { label: "GPU"; v: Number(u.d.gpu); tint: u.neutral }
                Meter { label: "vram"; v: P.vramPct(u.d); tint: u.neutral; rtext: P.vram(u.d) }
            }
        }
    }
}
