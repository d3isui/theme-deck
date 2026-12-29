import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A villain announcing the state of the machine at great, and redundant, length. A striped dome gauge fills with the
// processor; beside it the time, which is the time, is declared; below, every reading gets its own speech.
Item {
    id: m
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f4f0fa"
    property color muted: "#b4a0ce"
    property color accent: "#a0d628"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Titan One"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: gauge.requestPaint()
    // idle: the gauge makes a flourish, as a speaker does
    property real flourish: 0
    onFlourishChanged: gauge.requestPaint()
    SequentialAnimation {
        id: flourishA
        NumberAnimation { target: m; property: "flourish"; to: 0.12; duration: 260; easing.type: Easing.OutQuad }
        NumberAnimation { target: m; property: "flourish"; to: 0; duration: 700; easing.type: Easing.OutElastic }
    }
    Timer { interval: 8000; running: m.motion; repeat: true; onTriggered: flourishA.restart() }
    readonly property var speech: [
        "The processor, which processes, is processing at " + P.pct(d.cpu) + " percent!",
        "Memory, which I remember, remembers " + P.pct(d.mem) + " percent of itself!"
    ].concat(P.hasGpu(d) ? [
        "The graphics card, of graphics, is graphing at " + P.pct(d.gpu) + " percent!",
        "Video memory, the memory for video, holds " + P.vram(d).replace(" / ", " of ") + "!"] : []).concat([
        "The disk, which is a disk, is " + P.pct(d.disk) + " percent full of disk!"])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true; spacing: 12
            Canvas {
                id: gauge; width: 150; height: 86
                onPaint: {
                    var g = getContext("2d"); g.reset(); var cx = 75, cy = 80, r = 70, f = Math.min(1, m.v(m.d.cpu) / 100 + m.flourish)
                    g.fillStyle = "#f8f6fc"; g.beginPath(); g.arc(cx, cy, r, Math.PI, 0); g.closePath(); g.fill()
                    g.strokeStyle = "#9678c4"; g.lineWidth = 8
                    for (var k = 0; k < 3; k++) { g.beginPath(); g.arc(cx, cy, r * (0.78 - k * 0.26), Math.PI, 0); g.stroke() }
                    g.strokeStyle = "#a0d628"; g.lineWidth = 8; g.beginPath(); g.arc(cx, cy, r * 0.78, Math.PI, Math.PI + Math.PI * Math.max(0.01, f)); g.stroke()
                    g.strokeStyle = "#100a16"; g.lineWidth = 2.5; g.beginPath(); g.arc(cx, cy, r, Math.PI, 0); g.closePath(); g.stroke()
                    g.fillStyle = "#100a16"; g.fillRect(cx - r - 3, cy - 2, 2 * r + 6, 8)
                }
            }
            Column {
                Layout.fillWidth: true; spacing: 0
                Text { text: "THE TIME, WHICH IS NOW, IS"; color: m.muted; font.family: m.face; font.pixelSize: 12 }
                Text { text: Qt.formatTime(m.now, "h:mm"); color: m.text; font.family: m.face; font.pixelSize: 54 }
                Text { text: "on " + Qt.formatDate(m.now, "dddd") + ", the day of " + Qt.formatDate(m.now, "dddd") + "!"; color: m.accent; font.pixelSize: 13; font.bold: true }
            }
        }
        Rectangle { Layout.fillWidth: true; height: 3; color: "#a0d628" }
        Repeater {
            model: m.speech
            Text { Layout.fillWidth: true; text: "“" + modelData + "”"; color: m.text; font.pixelSize: 14; wrapMode: Text.WordWrap; font.italic: index % 2 === 1 }
        }
        Text { Layout.alignment: Qt.AlignRight; text: "— and so on, and so forth!"; color: m.muted; font.family: m.face; font.pixelSize: 13 }
    }
}
