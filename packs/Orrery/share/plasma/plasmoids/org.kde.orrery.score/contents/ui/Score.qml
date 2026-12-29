import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Your machine as a score: staves of cells (small-caps word, serif number, rule = position).
Item {
    id: sc
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color ink: "#141312"
    property color muted: "#6f6a62"
    property color rule: "#d9d4ca"
    property color cobalt: "#2a4bd7"
    property color vermilion: "#d23a26"
    readonly property string serif: Qt.fontFamilies().indexOf("Instrument Serif") >= 0 ? "Instrument Serif" : "serif"
    readonly property string sans: Qt.fontFamilies().indexOf("Instrument Sans") >= 0 ? "Instrument Sans" : "sans-serif"
    implicitWidth: 420
    implicitHeight: col.implicitHeight

    component Cell: ColumnLayout {
        property string word: ""
        property string value: "--"
        property real pos: NaN          // 0..100 draws the rule
        property bool hot: false
        spacing: 2
        Layout.fillWidth: true
        Layout.preferredWidth: 90
        Layout.minimumWidth: 60
        Layout.maximumWidth: 140
        Layout.alignment: Qt.AlignTop
        Text { text: parent.word.toUpperCase(); color: parent.hot ? sc.vermilion : sc.muted; font.family: sc.sans; font.pixelSize: 11; font.letterSpacing: 2 }
        Text { Layout.fillWidth: true; text: parent.value; color: parent.hot ? sc.vermilion : sc.ink; font.family: sc.serif; font.pixelSize: 24; fontSizeMode: Text.HorizontalFit; minimumPixelSize: 13; elide: Text.ElideRight }
        Item {
            Layout.fillWidth: true; implicitHeight: 3
            visible: isFinite(parent.pos)
            Rectangle { anchors.verticalCenter: parent.verticalCenter; width: parent.width; height: 1; color: sc.rule }
            Rectangle {
                anchors.verticalCenter: parent.verticalCenter
                width: parent.width * Math.max(0, Math.min(100, parent.parent.pos)) / 100; height: 2
                color: parent.parent.hot ? sc.vermilion : sc.cobalt
                Behavior on width { NumberAnimation { duration: 500; easing.type: Easing.OutCubic } }
            }
        }
    }
    component Stave: RowLayout {
        property string numeral: ""
        property string title: ""
        property string sub: ""
        default property alias cells: cellRow.data
        Layout.fillWidth: true
        spacing: 14
        ColumnLayout {
            Layout.preferredWidth: 96
            Layout.alignment: Qt.AlignTop
            spacing: 2
            Text { text: parent.parent.numeral + " · " + parent.parent.title.toUpperCase(); color: sc.ink; font.family: sc.sans; font.pixelSize: 11; font.letterSpacing: 2 }
            Text { Layout.preferredWidth: 96; elide: Text.ElideRight; text: parent.parent.sub; color: sc.muted; font.family: sc.sans; font.pixelSize: 11 }
        }
        RowLayout { id: cellRow; Layout.fillWidth: true; spacing: 14 }
    }
    component Hair: Rectangle { Layout.fillWidth: true; implicitHeight: 1; color: sc.rule }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 12
        Row {
            spacing: 8
            Text { text: "The Score"; color: sc.ink; font.family: sc.serif; font.pixelSize: 30 }
            Text { anchors.baseline: parent.children[0].baseline; text: "— " + (sc.info.host || "your machine"); color: sc.vermilion; font.family: sc.serif; font.italic: true; font.pixelSize: 30 }
        }
        Rectangle {   // idle: a conductor's baton, a small cobalt dot, runs along the rule now and then
            Layout.fillWidth: true; implicitHeight: 1; color: sc.ink
            Rectangle {
                id: baton; width: 7; height: 7; radius: 3.5; y: -3; color: sc.cobalt; opacity: 0
                x: -8
            }
            SequentialAnimation {
                id: batonA
                PropertyAction { target: baton; property: "opacity"; value: 1 }
                NumberAnimation { target: baton; property: "x"; from: -8; to: col.width; duration: 2400; easing.type: Easing.InOutSine }
                PropertyAction { target: baton; property: "opacity"; value: 0 }
            }
            Timer { interval: 12000; running: sc.motion; repeat: true; onTriggered: batonA.restart() }
        }

        Stave {
            numeral: "I"; title: "Processor"; sub: P.tidyCpu(sc.info.cpu_model)
            Cell { word: "Usage"; value: P.pct(sc.d.cpu) + "%"; pos: Number(sc.d.cpu); hot: sc.d.cpu > 85 }
            Cell { word: "Heat"; value: P.temp(sc.d.cpuTemp); hot: sc.d.cpuTemp > 85 }
            Cell { word: "Load"; value: String(sc.d.load || "--").split(" ")[0] }
        }
        Hair {}
        Stave {
            numeral: "II"; title: "Memory"; sub: P.bytes(sc.d.memTotal) + " in all"
            Cell { word: "Used"; value: P.bytes(sc.d.memUsed); pos: Number(sc.d.mem); hot: sc.d.mem > 90 }
            Cell { word: "Swap"; value: sc.d.swapTotal > 0 ? P.bytes(sc.d.swapUsed) : "off" }
            Cell { word: "Procs"; value: sc.d.procs || "--" }
        }
        Hair { visible: P.hasGpu(sc.d) }
        Stave {
            visible: isFinite(sc.d.gpu)
            numeral: "III"; title: "Graphics"; sub: sc.info.gpu_name || ""
            Cell { word: "Busy"; value: P.pct(sc.d.gpu) + "%"; pos: Number(sc.d.gpu); hot: sc.d.gpu > 90 }
            Cell { word: "Heat"; value: P.temp(sc.d.gpuTemp); hot: sc.d.gpuTemp > 88 }
            Cell { word: "VRAM"; value: P.vram(sc.d); pos: P.vramPct(sc.d); hot: P.vramPct(sc.d) > 92 }
        }
        Hair {}
        Stave {
            numeral: "IV"; title: "Network"; sub: "all interfaces"
            Cell { word: "Down"; value: P.rate(sc.d.rx) }
            Cell { word: "Up"; value: P.rate(sc.d.tx) }
        }
        Hair {}
        Stave {
            numeral: "V"; title: "Disk"; sub: "root"
            Cell { word: "Used"; value: P.pct(sc.d.disk) + "%"; pos: Number(sc.d.disk); hot: sc.d.disk > 92 }
            Cell { word: "Free"; value: P.bytes(sc.d.diskTotal - sc.d.diskUsed) }
        }
        Rectangle { Layout.fillWidth: true; implicitHeight: 1; color: sc.ink }
        Text {
            Layout.fillWidth: true; elide: Text.ElideRight
            text: ("Up " + P.uptime(sc.d.uptime) + "  ·  " + (sc.info.kernel || "") + "  ·  " + (sc.info.os || "")).toUpperCase()
            color: sc.muted; font.family: sc.sans; font.pixelSize: 11; font.letterSpacing: 1.5
        }
    }
}
