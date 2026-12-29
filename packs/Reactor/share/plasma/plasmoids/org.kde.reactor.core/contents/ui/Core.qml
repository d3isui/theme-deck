import QtQuick
import "../code/parse.js" as P

// A glowing green core feeds four glass tubes, each filled with green as high as its reading: processor, memory,
// graphics load and video memory used / total (disk and swap without a graphics card). The clock in stencilled Black Ops
// One above; the core breathes and bubbles rise in the tubes.
Item {
    id: x_
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2f0d6"
    property color muted: "#8ca07e"
    property color accent: "#8dc63f"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Black Ops One"
    property date now: new Date()
    readonly property color toxic: "#8dc63f"
    readonly property color lime: "#beec6e"
    implicitWidth: 440
    implicitHeight: 408
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: x_.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var tubes: [
        { n: "PROC", f: v(d.cpu), s: P.pct(d.cpu) + "%", x: 18 },
        { n: "MEM", f: v(d.mem), s: P.pct(d.mem) + "%", x: 92 },
        gpu ? { n: "GPU", f: v(d.gpu), s: P.pct(d.gpu) + "%", x: 302 } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%", x: 302 },
        gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed), x: 376 }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), x: 376 }
    ]

    Text { x: 2; y: -6; text: Qt.formatTime(x_.now, "hh:mm"); color: x_.text; font.family: x_.face; font.pixelSize: 56 }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 4; spacing: 1
        Text { anchors.right: parent.right; text: Qt.formatDate(x_.now, "dddd").toUpperCase(); color: x_.lime; font.family: x_.face; font.pixelSize: 16 }
        Text { anchors.right: parent.right; text: Qt.formatDate(x_.now, "d MMM yyyy").toUpperCase(); color: x_.muted; font.family: x_.face; font.pixelSize: 13 }
    }

    Item {
        id: rig
        x: 0; y: 78; width: parent.width; height: 250
        Repeater {   // the pipes from the core to each tube
            model: x_.tubes
            Rectangle { x: modelData.x < 220 ? modelData.x + 23 : 220; y: 118 + (index % 2) * 18; width: modelData.x < 220 ? 220 - modelData.x - 23 : modelData.x + 23 - 220
                        height: 6; radius: 3; color: "#3a3e38"; border.color: "#1a1c18"; border.width: 1 }
        }
        Item {   // the core
            id: core; x: 220 - 56; y: 70; width: 112; height: 112
            Rectangle { anchors.fill: parent; radius: width / 2; color: "#16180f"; border.color: "#3a3e38"; border.width: 3 }
            Rectangle {
                id: glow; anchors.centerIn: parent; width: 96; height: 96; radius: 48; color: x_.toxic; opacity: 0.25
                SequentialAnimation on opacity { running: x_.motion; loops: Animation.Infinite
                    NumberAnimation { to: 0.45; duration: 1700; easing.type: Easing.InOutSine }
                    NumberAnimation { to: 0.22; duration: 1700; easing.type: Easing.InOutSine } }
            }
            Rectangle { anchors.centerIn: parent; width: 64; height: 64; radius: 32
                        gradient: Gradient { GradientStop { position: 0; color: "#e8ffc0" } GradientStop { position: 0.5; color: x_.lime } GradientStop { position: 1; color: "#5a9a1e" } } }
            Rectangle { x: 38; y: 34; width: 16; height: 9; radius: 5; color: "white"; opacity: 0.7 }
            Text { anchors.centerIn: parent; anchors.verticalCenterOffset: 4; text: "up\n" + P.uptime(x_.d.uptime); horizontalAlignment: Text.AlignHCenter
                   color: "#1a3008"; font.family: x_.face; font.pixelSize: 10; lineHeight: 0.9 }
        }
        Repeater {   // the tubes
            model: x_.tubes
            Item {
                id: tube
                x: modelData.x; y: 10; width: 46; height: 226
                property real f: modelData.f
                Behavior on f { enabled: x_.motion; NumberAnimation { duration: 700; easing.type: Easing.OutCubic } }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 0; width: 54; height: 10; radius: 3; color: "#3a3e38" }   // cap
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 10; width: 54; height: 10; radius: 3; color: "#3a3e38" }
                Rectangle {   // the glass
                    id: glass; x: 3; y: 10; width: 40; height: parent.height - 20; radius: 8; color: "#18ffffff"
                    border.color: "#55c8ffa0"; border.width: 1.4; clip: true
                    Rectangle {   // the liquid
                        anchors.bottom: parent.bottom; width: parent.width; height: parent.height * tube.f / 100; radius: 6
                        gradient: Gradient { GradientStop { position: 0; color: "#d6f59a" } GradientStop { position: 0.15; color: x_.toxic } GradientStop { position: 1; color: "#3c6e1a" } }
                    }
                    Repeater {   // idle: bubbles rise through the liquid
                        model: 3
                        Rectangle {
                            id: bub; width: 5; height: 5; radius: 2.5; color: "#e8ffc8"; opacity: 0; x: 8 + index * 11
                            y: glass.height
                            SequentialAnimation {
                                running: x_.motion && tube.f > 8; loops: Animation.Infinite
                                PauseAnimation { duration: 900 * index + 400 * (tube.x % 3) }
                                PropertyAction { target: bub; property: "opacity"; value: 0.75 }
                                NumberAnimation { target: bub; property: "y"; from: glass.height - 8; to: glass.height * (1 - tube.f / 100) + 4; duration: 2400; easing.type: Easing.InQuad }
                                PropertyAction { target: bub; property: "opacity"; value: 0 }
                                PauseAnimation { duration: 1800 }
                            }
                        }
                    }
                    Rectangle { x: 6; y: 8; width: 4; height: parent.height - 16; radius: 2; color: "white"; opacity: 0.25 }   // the glass glint
                }
            }
        }
    }
    Repeater {   // the readouts
        model: x_.tubes
        Column {
            x: modelData.x + 23 - 40; y: 330; width: 80
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: x_.text; font.family: x_.face; font.pixelSize: modelData.s.length > 5 ? 15 : 19 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: x_.toxic; font.family: x_.face; font.pixelSize: 13 }
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 342; text: "LOAD " + String(x_.d.load || "0").split(" ")[0]; color: x_.muted; font.family: x_.face; font.pixelSize: 13 }
}
