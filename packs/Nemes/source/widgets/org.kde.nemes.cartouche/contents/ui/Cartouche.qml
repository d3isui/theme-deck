import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The time sealed inside a royal cartouche (a gold-rimmed oval with a bar across its foot), then each reading as a band
// of the striped headdress: cobalt and gold stripes reaching as far as the reading.
Item {
    id: n
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#faf0e0"
    property color muted: "#c8a68c"
    property color accent: "#fad028"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Federo"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: n.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var bands: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEMORY", s: P.vram(d), f: v(P.vramPct(d)) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Item {
            Layout.alignment: Qt.AlignHCenter; implicitWidth: 300; implicitHeight: 104
            Item {   // idle: a glint of gold crosses the cartouche now and then
                anchors.fill: parent; anchors.rightMargin: 14; clip: true; z: 5
                Rectangle {
                    id: gold
                    width: 40; height: parent.height * 1.8; y: -parent.height * 0.4; x: -120; rotation: 20; opacity: 0.35
                    gradient: Gradient { orientation: Gradient.Horizontal
                        GradientStop { position: 0; color: "#00fff4c0" } GradientStop { position: 0.5; color: "#fffff4c0" } GradientStop { position: 1; color: "#00fff4c0" } }
                }
                NumberAnimation { id: goldA; target: gold; property: "x"; from: -120; to: 340; duration: 1800; easing.type: Easing.InOutSine }
                Timer { interval: 10000; running: n.motion; repeat: true; onTriggered: goldA.restart() }
            }
            Rectangle { anchors.fill: parent; anchors.rightMargin: 14; radius: 46; color: "#3e1a12"; border.color: "#fad028"; border.width: 4
                Rectangle { anchors.fill: parent; anchors.margins: 7; radius: 40; color: "transparent"; border.color: "#c4921e"; border.width: 1.5 }
                Text { anchors.centerIn: parent; text: Qt.formatTime(n.now, "h:mm"); color: "#fad028"; font.family: n.face; font.pixelSize: 62; font.letterSpacing: 4 } }
            Rectangle { anchors.right: parent.right; y: 10; width: 8; height: parent.height - 20; radius: 2; color: "#fad028" }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(n.now, "dddd · d MMMM").toUpperCase(); color: n.muted; font.family: n.face; font.pixelSize: 15; font.letterSpacing: 4 }
        Rectangle { Layout.fillWidth: true; height: 2; color: "#c4921e" }
        Repeater {
            model: n.bands
            ColumnLayout {
                Layout.fillWidth: true; spacing: 2
                RowLayout { Layout.fillWidth: true
                    Text { text: modelData.n; color: n.muted; font.family: n.face; font.pixelSize: 14; font.letterSpacing: 2; Layout.fillWidth: true }
                    Text { text: modelData.s; color: n.text; font.family: n.face; font.pixelSize: 17 } }
                Item {
                    Layout.fillWidth: true; implicitHeight: 12
                    Rectangle { anchors.fill: parent; color: "#2a120c"; border.color: "#c4921e"; border.width: 1 }
                    Item { x: 1; y: 1; height: 10; width: (parent.width - 2) * Math.max(0.02, modelData.f / 100); clip: true
                        Row { Repeater { model: 60; Rectangle { width: 8; height: 10; color: index % 2 ? "#fad028" : "#343ec8" } } } }
                }
            }
        }
    }
}
