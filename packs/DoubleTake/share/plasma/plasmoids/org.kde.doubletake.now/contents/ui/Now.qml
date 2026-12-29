import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The time, printed big in two passes that didn't quite line up: a hot-pink one a few pixels off, then the ink.
// Underneath, the day and a bar of how much of it has gone, plus what the machine is up to.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#0e0e10"
    property color muted: "#34565c"
    property color accent: "#e23c96"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bungee"
    property date now: new Date()
    readonly property color pink: "#f45ca8"
    readonly property bool dark: text.r > 0.5
    readonly property color ink: dark ? "#46e6e6" : text
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    // idle: a double take: the pink print slips out of register and snaps back
    property real jolt: 0
    SequentialAnimation {
        id: joltA
        NumberAnimation { target: h; property: "jolt"; to: 7; duration: 120; easing.type: Easing.OutQuad }
        NumberAnimation { target: h; property: "jolt"; to: -2; duration: 140 }
        NumberAnimation { target: h; property: "jolt"; to: 4; duration: 110 }
        NumberAnimation { target: h; property: "jolt"; to: 0; duration: 380; easing.type: Easing.OutBack }
    }
    Timer { interval: 10000; running: h.motion; repeat: true; onTriggered: joltA.restart() }
    readonly property real dayDone: (now.getHours() * 60 + now.getMinutes()) / 1440

    component Doubled: Item {
        property string s
        property int size
        property int off: Math.max(2, Math.round(size / 18))
        implicitWidth: a.implicitWidth + off; implicitHeight: a.implicitHeight + off
        Text { x: parent.off + h.jolt; y: parent.off + h.jolt * 0.5; text: parent.s; color: h.pink; font.family: h.face; font.pixelSize: parent.size }
        Text { id: a; text: parent.s; color: h.ink; font.family: h.face; font.pixelSize: parent.size }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Doubled { s: Qt.formatTime(h.now, "h:mm"); size: 96 }
        Doubled { s: Qt.formatDate(h.now, "dddd").toUpperCase(); size: 30 }
        Text { text: Qt.formatDate(h.now, "d MMMM yyyy"); color: h.muted; font.family: h.face; font.pixelSize: 15 }
        Item {   // the day so far: an ink frame with the pink fill printed a bit off
            Layout.fillWidth: true; Layout.topMargin: 14; implicitHeight: 24
            Rectangle { x: 3; y: 3; width: (parent.width - 3) * h.dayDone; height: 18; color: h.pink }
            Rectangle { width: parent.width - 3; height: 18; color: "transparent"; border.color: h.ink; border.width: 2.5 }
        }
        RowLayout {
            Layout.fillWidth: true; Layout.topMargin: 6
            Text { text: Math.round(100 - h.dayDone * 100) + "% OF TODAY LEFT"; color: h.ink; font.family: h.face; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { text: "CPU " + P.pct(h.d.cpu) + "  MEM " + P.pct(h.d.mem); color: h.muted; font.family: h.face; font.pixelSize: 13 }
        }
        RowLayout {
            Layout.fillWidth: true
            visible: P.hasGpu(h.d)
            Text { text: "GPU " + P.pct(h.d.gpu) + "%"; color: h.ink; font.family: h.face; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { text: "VRAM " + P.vram(h.d); color: h.muted; font.family: h.face; font.pixelSize: 13 }
        }
    }
}
