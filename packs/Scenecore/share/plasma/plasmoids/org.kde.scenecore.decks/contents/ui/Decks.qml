import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A purple DJ controller. The left platter spins with processor load and the right one with the graphics card,
// sixteen arcade pads light up with memory, the right fader is video memory and the BPM is the processor.
Item {
    id: k
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#faeeff"
    property color muted: "#aa96c4"
    property color accent: "#ff56b2"
    property color link: "#28a8ff"
    property color neutral; property color negative; property color positive
    property string face: "Chewy"
    property date now: new Date()
    readonly property color pink: "#ff56b2"
    readonly property color blue: "#28a8ff"
    readonly property color deck: "#7c60e0"
    readonly property color ink: "#0e0c12"
    implicitWidth: 460
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpuOn: P.hasGpu(d)
    property real spinL: 0
    property real spinR: 0
    Timer {   // platters turn at a speed set by their load
        interval: 83; running: k.visible && k.motion; repeat: true
        onTriggered: { k.spinL = (k.spinL + 1.66 + k.v(k.d.cpu) * 0.2) % 360; k.spinR = (k.spinR + 1.66 + k.v(k.gpuOn ? k.d.gpu : k.d.mem) * 0.2) % 360 }
    }

    component Platter: Item {
        property real turn: 0
        property color ring: k.pink
        property string label: ""
        property string value: ""
        width: 140; height: 162
        Rectangle { x: 5; y: 5; width: 130; height: 130; radius: 65; color: k.ink; border.color: parent.ring; border.width: 5 }
        Item {
            x: 5; y: 5; width: 130; height: 130; rotation: parent.turn
            Repeater { model: 3; Rectangle { anchors.centerIn: parent; width: 108 - index * 26; height: width; radius: width / 2; color: "transparent"; border.color: "#2c2838"; border.width: 1 } }
            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 10; width: 4; height: 18; radius: 2; color: "#ffffff" }
            Rectangle { anchors.centerIn: parent; width: 34; height: 34; radius: 17; color: parent.parent.ring
                Rectangle { anchors.centerIn: parent; width: 6; height: 6; radius: 3; color: k.ink } }
        }
        Text { y: 140; width: parent.width; horizontalAlignment: Text.AlignHCenter; text: parent.label + " " + parent.value; color: k.text; font.family: k.face; font.pixelSize: 16 }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true
            Text { text: Qt.formatTime(k.now, "h:mm"); color: k.text; font.family: k.face; font.pixelSize: 44 }
            Item { Layout.fillWidth: true }
            Column {
                Text { anchors.right: parent.right; text: (90 + Math.round(k.v(k.d.cpu) * 0.8)) + " BPM"; color: k.pink; font.family: k.face; font.pixelSize: 24 }
                Text { anchors.right: parent.right; text: Qt.formatDate(k.now, "ddd d MMM"); color: k.muted; font.family: k.face; font.pixelSize: 15 }
            }
        }
        Rectangle {   // the deck
            Layout.fillWidth: true; implicitHeight: 196; radius: 16
            color: k.deck; border.color: k.ink; border.width: 3
            RowLayout {
                anchors.fill: parent; anchors.margins: 10
                spacing: 8
                Platter { turn: k.spinL; ring: k.pink; label: "CPU"; value: P.pct(k.d.cpu) + "%" }
                Grid {   // pads
                    Layout.alignment: Qt.AlignVCenter
                    columns: 4; spacing: 5
                    Repeater {
                        model: 16
                        Rectangle {
                            readonly property bool lit: index < Math.round(k.v(k.d.mem) / 100 * 16)
                            width: 22; height: 22; radius: 5
                            color: lit ? (index % 3 === 0 ? k.blue : k.pink) : Qt.rgba(1, 1, 1, 0.14)
                            border.color: k.ink; border.width: 1.5
                            Rectangle { x: 3; y: 3; width: parent.width - 6; height: 4; radius: 2; color: "white"; opacity: parent.lit ? 0.45 : 0.1 }
                        }
                    }
                }
                Platter { turn: k.spinR; ring: k.blue; label: k.gpuOn ? "GPU" : "MEM"; value: (k.gpuOn ? P.pct(k.d.gpu) : P.pct(k.d.mem)) + "%" }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Text { text: "PADS · MEMORY " + P.pct(k.d.mem) + "%"; color: k.muted; font.family: k.face; font.pixelSize: 15 }
            Item { Layout.fillWidth: true }
            Text { visible: k.gpuOn; text: "VRAM " + P.vram(k.d); color: k.blue; font.family: k.face; font.pixelSize: 15 }
        }
        Item {   // the crossfader, sitting at video memory
            visible: k.gpuOn
            Layout.fillWidth: true; implicitHeight: 18
            Rectangle { anchors.verticalCenter: parent.verticalCenter; width: parent.width; height: 6; radius: 3; color: Qt.rgba(k.text.r, k.text.g, k.text.b, 0.2) }
            Rectangle { x: (parent.width - 30) * Math.max(0, Math.min(1, (P.vramPct(k.d) || 0) / 100)); width: 30; height: 18; radius: 4; color: k.pink; border.color: k.ink; border.width: 2 }
        }
    }
}
