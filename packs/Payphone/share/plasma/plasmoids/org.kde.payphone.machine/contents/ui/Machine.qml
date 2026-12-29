import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An answering machine on a dirty kitchen counter. The time is chrome brush lettering; the tape reels turn faster as
// the processor works; the red light blinks when any reading is over 80%; and each reading waits as a message.
Item {
    id: m
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#faeefa"
    property color muted: "#c896c8"
    property color accent: "#ec1482"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kaushan Script"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var msgs: [
        { n: "the processor", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "memory", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "the graphics card", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "video memory", s: P.vram(d), f: v(P.vramPct(d)) }] : [])
    readonly property bool hot: msgs.some(function (x) { return x.f > 80 })
    property real spin: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (m.visible) && m.motion
        onTriggered: { var lo = 0, span = (360) - lo; m.spin = lo + ((m.spin - lo) + span * 83 / (Math.max(500, 4000 - m.v(m.d.cpu) * 35))) % span }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Canvas {   // chrome brush clock
            id: chrome
            Layout.fillWidth: true; height: 92
            property string s: Qt.formatTime(m.now, "h:mm")
            onSChanged: requestPaint()
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.font = "80px '" + m.face + "'"
                g.fillStyle = "#320f46"; g.fillText(s, 10, 78)
                var gr = g.createLinearGradient(0, 14, 0, 74)
                gr.addColorStop(0, "#28dcd6"); gr.addColorStop(0.45, "#f8f4ff"); gr.addColorStop(0.55, "#ec1482"); gr.addColorStop(1, "#ffb43c")
                g.fillStyle = gr; g.fillText(s, 6, 74)
            }
        }
        Rectangle {   // the machine
            Layout.fillWidth: true; implicitHeight: 96; radius: 8; color: "#241030"; border.color: "#6a3c7a"; border.width: 2
            Repeater {
                model: 2
                Item {
                    x: 24 + index * 110; y: 16; width: 64; height: 64
                    Rectangle { anchors.fill: parent; radius: 32; color: "#140818"; border.color: "#f0ecfa"; border.width: 3 }
                    Repeater { model: 3; Rectangle { x: 30; y: 6; width: 4; height: 22; radius: 2; color: "#f0ecfa"; transformOrigin: Item.Bottom
                        transform: Rotation { origin.x: 2; origin.y: 26; angle: m.spin + index * 120 } } }
                    Rectangle { anchors.centerIn: parent; width: 14; height: 14; radius: 7; color: "#ec1482" }
                }
            }
            Rectangle { x: 56; y: 77; width: 110; height: 3; color: "#5a4030"; z: -1 }
            Column {
                anchors.right: parent.right; anchors.rightMargin: 16; anchors.verticalCenter: parent.verticalCenter; spacing: 6
                Rectangle { anchors.right: parent.right; width: 64; height: 36; radius: 4; color: "#0c1a0c"; border.color: "#3a5a3a"
                    Text { anchors.centerIn: parent; text: String(m.msgs.length).padStart(2, "0"); color: "#baec3c"; font.family: "monospace"; font.pixelSize: 26; font.bold: true } }
                Row { anchors.right: parent.right; spacing: 6
                    Text { text: "NEW"; color: m.muted; font.family: "monospace"; font.pixelSize: 12; font.bold: true }
                    Rectangle { id: led; width: 12; height: 12; radius: 6; color: m.hot ? "#ff2040" : "#5a1a2a"
                        SequentialAnimation on opacity { running: m.hot && m.visible && m.motion; loops: Animation.Infinite; NumberAnimation { to: 0.2; duration: 400 } NumberAnimation { to: 1; duration: 400 } } } }
            }
        }
        Repeater {
            model: m.msgs
            RowLayout {
                Layout.fillWidth: true; spacing: 8
                Text { text: "▶ " + (index + 1); color: m.accent; font.family: "monospace"; font.pixelSize: 14; font.bold: true }
                Text { text: "It's " + modelData.n + "…"; color: m.text; font.family: m.face; font.pixelSize: 19; Layout.fillWidth: true }
                Text { text: modelData.s; color: modelData.f > 80 ? "#ff4060" : "#28dcd6"; font.family: "monospace"; font.pixelSize: 15; font.bold: true }
            }
        }
    }
}
