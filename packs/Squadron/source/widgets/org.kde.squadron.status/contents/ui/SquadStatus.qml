import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The squad's status screen: the mission clock in italic speed-stripe type, then four wingmen, each holding a
// part of the machine. Their shields drain as the load rises: lead is the processor, two is memory, three the
// graphics card and four its memory. A wingman whose shield runs low calls for help.
Item {
    id: q
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f2f2ff"
    property color muted: "#a2a2cc"
    property color accent: "#ffd600"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Racing Sans One"
    property date now: new Date()
    readonly property color yel: "#ffd600"
    readonly property color red: "#e2242c"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: q.now = new Date() }
    // idle: the speed stripes streak now and then
    property real streak: 0
    SequentialAnimation {
        id: streakA
        NumberAnimation { target: q; property: "streak"; to: 1; duration: 260; easing.type: Easing.OutQuad }
        NumberAnimation { target: q; property: "streak"; to: 0; duration: 520; easing.type: Easing.OutBack }
    }
    Timer { interval: 6500; running: q.motion; repeat: true; onTriggered: streakA.restart() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var wing: [
        { call: "LEAD", role: "processor", load: v(d.cpu), s: P.pct(d.cpu) + "%", c: "#5adcff" },
        { call: "TWO", role: "memory", load: v(d.mem), s: P.pct(d.mem) + "%", c: "#ff8ac8" }
    ].concat(P.hasGpu(d) ? [
        { call: "THREE", role: "graphics", load: v(d.gpu), s: P.pct(d.gpu) + "%", c: "#7cf09a" },
        { call: "FOUR", role: "video memory", load: v(P.vramPct(d)), s: P.vram(d), c: "#c8a0ff" }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Item {   // the mission clock with stripes and a red drop
            Layout.fillWidth: true; implicitHeight: 70
            Column {
                y: 14; spacing: 3
                Repeater { model: [7, 5, 4, 3]; Rectangle { width: (70 - index * 8) * (1 - q.streak * (0.25 + index * 0.15)); height: modelData; color: q.yel; transform: Shear { xFactor: -0.4 } } }
            }
            Text { x: 84; y: 3; text: Qt.formatTime(q.now, "h:mm"); color: q.red; font.family: q.face; font.pixelSize: 58 }
            Text { x: 81; y: 0; text: Qt.formatTime(q.now, "h:mm"); color: q.yel; font.family: q.face; font.pixelSize: 58 }
            Column {
                anchors.right: parent.right; y: 10
                Text { anchors.right: parent.right; text: "MISSION DAY"; color: q.muted; font.family: q.face; font.pixelSize: 13 }
                Text { anchors.right: parent.right; text: Qt.formatDate(q.now, "ddd d MMM").toUpperCase(); color: q.text; font.family: q.face; font.pixelSize: 20 }
            }
        }
        Repeater {
            model: q.wing
            Rectangle {
                Layout.fillWidth: true; implicitHeight: 54; radius: 8
                color: Qt.rgba(1, 1, 1, 0.06); border.color: modelData.load > 85 ? q.red : Qt.rgba(1, 1, 1, 0.15); border.width: modelData.load > 85 ? 2 : 1
                Rectangle { x: 8; y: 8; width: 38; height: 38; radius: 19; color: modelData.c
                    Text { anchors.centerIn: parent; text: modelData.call.charAt(0); color: "#140c24"; font.family: q.face; font.pixelSize: 22 } }
                Text { x: 56; y: 6; text: modelData.call + "  ·  " + modelData.role; color: q.text; font.family: q.face; font.pixelSize: 16 }
                Text { anchors.right: parent.right; anchors.rightMargin: 12; y: 6; text: modelData.s; color: q.text; font.family: q.face; font.pixelSize: 16 }
                Item {   // the shield: full when idle, draining as the load rises
                    x: 56; y: 32; width: parent.width - 70; height: 10
                    Rectangle { anchors.fill: parent; radius: 5; color: Qt.rgba(1, 1, 1, 0.12) }
                    Rectangle { height: parent.height; radius: 5; width: parent.width * Math.max(0.03, 1 - modelData.load / 100); color: modelData.load > 85 ? q.red : modelData.c }
                }
            }
        }
        Text {
            text: (function () { for (var i = 0; i < q.wing.length; i++) if (q.wing[i].load > 85) return q.wing[i].call + ": I could use some help here!"; return "ALL WINGS HOLDING FORMATION" })()
            color: q.muted; font.family: q.face; font.pixelSize: 14
        }
    }
}
