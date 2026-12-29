import QtQuick
import "../code/parse.js" as P

// A rounded grey cartridge. Its paper label carries the clock and the date; under it four stripes in red, yellow, green
// and blue run as long as processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card). Grip ridges at the foot; now and then a gloss slides across the label.
Item {
    id: q
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#28283a"
    property color muted: "#6e6e78"
    property color accent: "#3466c4"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rubik"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 396
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: q.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var stripes: [
        { n: "processor", c: "#d33a2c", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", c: "#f0c419", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", c: "#3aa655", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", c: "#3aa655", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", c: "#3466c4", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", c: "#3466c4", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Rectangle {   // the cartridge shell
        id: shell
        anchors.fill: parent; radius: 22; color: "#cfced4"
        border.color: "#9c9ba4"; border.width: 1.5
        Rectangle { x: 26; y: 0; width: parent.width - 52; height: 10; radius: 4; color: "#b8b7be" }   // the top notch
        Rectangle {   // the label
            id: label
            x: 22; y: 24; width: parent.width - 44; height: 128; radius: 8; color: "#f8f7f3"
            border.color: "#a8a7ae"; border.width: 1; clip: true
            Text { x: 16; y: 6; text: Qt.formatTime(q.now, "h:mm"); color: "#22222e"; font.family: q.face; font.pixelSize: 72; font.weight: Font.Black }
            Column {
                anchors.right: parent.right; anchors.rightMargin: 16; y: 22; spacing: 2
                Text { anchors.right: parent.right; text: Qt.formatDate(q.now, "dddd"); color: "#22222e"; font.family: q.face; font.pixelSize: 19; font.weight: Font.Bold }
                Text { anchors.right: parent.right; text: Qt.formatDate(q.now, "d MMMM"); color: "#6e6e78"; font.family: q.face; font.pixelSize: 16 }
            }
            Row {   // the four colours under the title, as on a box
                x: 16; y: 100; spacing: 4
                Repeater { model: ["#d33a2c", "#f0c419", "#3aa655", "#3466c4"]; Rectangle { width: 26; height: 8; radius: 2; color: modelData } }
            }
            Text { anchors.right: parent.right; anchors.rightMargin: 16; y: 96; text: "up " + P.uptime(q.d.uptime); color: "#6e6e78"; font.family: q.face; font.pixelSize: 14 }
            Rectangle {   // idle: a gloss slides across
                id: gloss; y: -20; width: 40; height: parent.height + 40; rotation: 18; x: -80
                gradient: Gradient { orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#88ffffff" } GradientStop { position: 1; color: "#00ffffff" } }
                SequentialAnimation {
                    id: sweep
                    PropertyAction { target: gloss; property: "x"; value: -80 }
                    NumberAnimation { target: gloss; property: "x"; to: label.width + 40; duration: 1400; easing.type: Easing.InOutQuad }
                }
                Timer { interval: 11000; running: q.motion; repeat: true; onTriggered: sweep.restart() }
            }
        }
        Column {   // the stripes
            x: 22; y: 168; width: parent.width - 44; spacing: 9
            Repeater {
                model: q.stripes
                Item {
                    width: parent.width; height: 34
                    Text { x: 0; y: 0; text: modelData.n; color: "#3a3a46"; font.family: q.face; font.pixelSize: 14; font.weight: Font.Medium }
                    Text { anchors.right: parent.right; y: 0; text: modelData.s; color: "#22222e"; font.family: q.face; font.pixelSize: 14; font.weight: Font.Bold }
                    Rectangle {
                        y: 19; width: parent.width; height: 12; radius: 6; color: "#b4b3ba"
                        Rectangle {
                            height: parent.height; radius: 6; color: modelData.c
                            width: Math.max(12, parent.width * modelData.f / 100)
                            Behavior on width { enabled: q.motion; NumberAnimation { duration: 600; easing.type: Easing.OutCubic } }
                        }
                    }
                }
            }
        }
        Row {   // grip ridges at the foot
            anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 10; spacing: 6
            Repeater { model: 9; Rectangle { width: 22; height: 4; radius: 2; color: "#b4b3ba" } }
        }
    }
}
