import QtQuick
import "../code/parse.js" as P

// A gunmetal equipment panel. The time sits in a riveted plate; below it, a steel bar with five linked slots, each holding
// a glowing orb that shines as brightly as its reading — green for the processor, blue for memory, yellow for graphics
// load, violet for video memory used / total (disk and swap without a graphics card) and red for system load. An action
// gauge fills and flashes over and over while idle, and a long limit gauge fills with the load.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dce6e2"
    property color muted: "#82928c"
    property color accent: "#5af096"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Quantico"
    property date now: new Date()
    property real atb: 0
    implicitWidth: 460
    implicitHeight: 400
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)
    readonly property var orbs: [
        { c: "#5af096", n: "CPU", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { c: "#3c82f0", n: "MEM", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { c: "#f0d23c", n: "GPU", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { c: "#f0d23c", n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { c: "#b46ef0", n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { c: "#b46ef0", n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) },
        { c: "#e63c32", n: "LOAD", f: loadF, s: String(d.load || "0").split(" ")[0] } ]

    component Plate: Rectangle {
        radius: 4; border.color: "#0a0c0e"; border.width: 2
        gradient: Gradient { GradientStop { position: 0; color: "#3a4246" } GradientStop { position: 1; color: "#22282c" } }
        Repeater { model: 4
            Rectangle { width: 5; height: 5; radius: 2.5; color: "#8a9296"; x: index % 2 ? parent.width - 10 : 5; y: index < 2 ? 5 : parent.height - 10 } }
    }

    Rectangle { anchors.fill: parent; radius: 6; color: "#14181a"; border.color: "#5af096"; border.width: 1 }
    Plate {
        x: 14; y: 14; width: parent.width - 28; height: 110
        Text { x: 22; y: 6; text: Qt.formatTime(m.now, "hh:mm"); color: "#e6fff0"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 64
               style: Text.Outline; styleColor: "#1e6e48" }
        Text { x: 26; y: 80; text: Qt.formatDate(m.now, "dddd d MMMM").toUpperCase(); color: "#82928c"; font.family: m.face; font.pixelSize: 13; font.letterSpacing: 1 }
        Rectangle { anchors.right: parent.right; anchors.rightMargin: 18; y: 24; width: 8; height: 62; radius: 4; color: "#0c1a12"
                    Rectangle { anchors.bottom: parent.bottom; width: 8; radius: 4; height: 62 * m.v(m.d.cpu) / 100; color: "#5af096" } }
    }
    Plate {   // the slotted bar
        x: 14; y: 138; width: parent.width - 28; height: 150
        Rectangle { x: 30; y: 47; width: parent.width - 60; height: 6; color: "#0a0c0e" }   // the links between slots
        Row {
            x: 14; y: 16; spacing: 12
            Repeater {
                model: m.orbs
                Column {
                    width: 74; spacing: 2
                    Item { width: 74; height: 70
                        Rectangle { anchors.centerIn: parent; width: 54; height: 54; radius: 27; color: "#0a0c0e"; border.color: "#8a9296"; border.width: 3 }
                        Rectangle { anchors.centerIn: parent; width: 54 + 20 * modelData.f / 100; height: width; radius: width / 2; color: modelData.c; opacity: 0.12 + 0.25 * modelData.f / 100 }
                        Rectangle {
                            anchors.centerIn: parent; width: 40; height: 40; radius: 20; opacity: 0.35 + 0.65 * modelData.f / 100
                            gradient: Gradient { GradientStop { position: 0; color: Qt.lighter(modelData.c, 1.6) } GradientStop { position: 0.5; color: modelData.c } GradientStop { position: 1; color: Qt.darker(modelData.c, 2.2) } }
                            Behavior on opacity { enabled: m.motion; NumberAnimation { duration: 700 } }
                            Rectangle { x: 9; y: 7; width: 12; height: 8; radius: 4; color: "white"; opacity: 0.7 }
                        } }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#e6fff0"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 7 ? 11 : 16 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#82928c"; font.family: m.face; font.pixelSize: 11 }
                }
            }
        }
    }
    Column {
        x: 14; y: 302; width: parent.width - 28; spacing: 10
        Row { spacing: 12
            Text { width: 60; text: "ACTION"; color: "#82928c"; font.family: m.face; font.pixelSize: 12; anchors.verticalCenter: parent.verticalCenter }
            Rectangle { width: 432 - 72; height: 14; radius: 2; color: "#0a0c0e"; border.color: "#3a4246"
                Rectangle { x: 2; y: 2; height: 10; radius: 1; width: (parent.width - 4) * Math.min(1, m.atb); color: m.atb >= 1 ? "#ffffff" : "#e6d23c"
                            Behavior on color { ColorAnimation { duration: 150 } } } } }
        Row { spacing: 12
            Text { width: 60; text: "LIMIT"; color: "#82928c"; font.family: m.face; font.pixelSize: 12; anchors.verticalCenter: parent.verticalCenter }
            Rectangle { width: 432 - 72; height: 14; radius: 2; color: "#0a0c0e"; border.color: "#3a4246"
                Rectangle { x: 2; y: 2; height: 10; radius: 1; width: (parent.width - 4) * m.loadF / 100
                            gradient: Gradient { orientation: Gradient.Horizontal; GradientStop { position: 0; color: "#a01e3c" } GradientStop { position: 1; color: "#f05a8c" } } } } }
    }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.atb = m.atb >= 1.25 ? 0 : m.atb + 0.006 }
}
