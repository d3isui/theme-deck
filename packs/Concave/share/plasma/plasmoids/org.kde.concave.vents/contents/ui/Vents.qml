import QtQuick
import "../code/parse.js" as P

// The boxy console seen from above. The clock in heavy Exo 2; under it a slate slab with four banks of vent ribs that fill
// purple from the bottom as far as processor, memory, graphics load and video memory used / total (disk and swap without
// a graphics card), a purple power slider and a lavender reset key. Now and then a soft lavender light sweeps the vents.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e6f0"
    property color muted: "#a09cb0"
    property color accent: "#b6aee0"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Exo 2"
    property date now: new Date()
    readonly property color purple: "#5a4aa6"
    readonly property color lavender: "#b6aee0"
    implicitWidth: 440
    implicitHeight: 380
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var banks: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video mem", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Text { x: 2; y: -10; text: Qt.formatTime(c.now, "h:mm"); color: c.text; font.family: c.face; font.pixelSize: 64; font.weight: Font.Black; font.italic: false }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 4; spacing: 0
        Text { anchors.right: parent.right; text: Qt.formatDate(c.now, "dddd"); color: c.text; font.family: c.face; font.pixelSize: 19; font.weight: Font.Bold }
        Text { anchors.right: parent.right; text: Qt.formatDate(c.now, "MM/dd/yyyy"); color: c.muted; font.family: c.face; font.pixelSize: 16 }
    }

    Rectangle {   // the slab
        id: slab
        x: 0; y: 78; width: parent.width; height: 300; radius: 10; color: "#4b4b52"
        border.color: "#2b2a33"; border.width: 1.5
        Rectangle { x: 6; y: 6; width: parent.width - 12; height: 220; radius: 7; color: "#5a5a63" }   // the raised top face
        Row {
            id: banksRow
            x: 22; y: 20; spacing: 14
            Repeater {
                model: c.banks
                Column {
                    id: bank
                    spacing: 6
                    property real f: modelData.f
                    Behavior on f { enabled: c.motion; NumberAnimation { duration: 700; easing.type: Easing.OutCubic } }
                    property real fill: f
                    Item {
                        width: (slab.width - 44 - 42) / 4; height: 150
                        Row {
                            anchors.fill: parent; spacing: 4
                            Repeater {
                                model: 7
                                Rectangle {   // one rib: a dark slot that fills purple from the bottom
                                    width: (parent.width - 24) / 7; height: parent.height; radius: 3; color: "#2b2a33"; clip: true
                                    Rectangle { anchors.bottom: parent.bottom; width: parent.width; radius: 3
                                                height: parent.height * bank.fill / 100
                                                gradient: Gradient { GradientStop { position: 0; color: "#8f82d8" } GradientStop { position: 1; color: c.purple } } }
                                }
                            }
                        }
                    }
                    Text { text: modelData.s; color: "#f0eef8"; font.family: c.face; font.pixelSize: modelData.s.length > 6 ? 13 : 19; font.weight: Font.Bold }
                    Text { text: modelData.n; color: "#c4c0d6"; font.family: c.face; font.pixelSize: 13 }
                }
            }
        }
        Rectangle {   // idle: a soft lavender light sweeps the vents
            id: sweep; y: 20; height: 150; width: 60; x: -80; opacity: 0.0
            gradient: Gradient { orientation: Gradient.Horizontal
                GradientStop { position: 0; color: "#00b6aee0" } GradientStop { position: 0.5; color: "#55d8d0ff" } GradientStop { position: 1; color: "#00b6aee0" } }
            SequentialAnimation {
                id: sweepAnim
                PropertyAction { target: sweep; property: "x"; value: -80 }
                PropertyAction { target: sweep; property: "opacity"; value: 1 }
                NumberAnimation { target: sweep; property: "x"; to: slab.width + 20; duration: 1800; easing.type: Easing.InOutSine }
                PropertyAction { target: sweep; property: "opacity"; value: 0 }
            }
            Timer { interval: 9000; running: c.motion; repeat: true; onTriggered: sweepAnim.restart() }
        }
        Row {   // the power slider and the reset key
            x: 22; y: 240; spacing: 16
            Rectangle {
                width: 120; height: 34; radius: 17; color: "#2b2a33"
                Rectangle { x: 64; y: 4; width: 52; height: 26; radius: 13; color: c.purple; border.color: "#342870"; border.width: 1 }
                Text { x: 12; anchors.verticalCenter: parent.verticalCenter; text: "power"; color: "#c4c0d6"; font.family: c.face; font.pixelSize: 13 }
            }
            Rectangle {
                width: 84; height: 34; radius: 17; color: c.lavender; border.color: "#7a70b8"; border.width: 1
                Text { anchors.centerIn: parent; text: "reset"; color: "#342870"; font.family: c.face; font.pixelSize: 13; font.weight: Font.Bold }
            }
            Text { anchors.verticalCenter: parent.verticalCenter; text: "up " + P.uptime(c.d.uptime); color: "#c4c0d6"; font.family: c.face; font.pixelSize: 14 }
        }
    }
}
