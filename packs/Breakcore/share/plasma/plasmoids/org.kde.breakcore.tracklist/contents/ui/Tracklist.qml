import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The back of the sleeve. The time sits in sharp blackletter beside a red warning sticker; the tempo (BPM) climbs with
// the processor; and each reading is a track on side A with a waveform as loud as its value.
Item {
    id: b
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0ecf0"
    property color muted: "#b092b4"
    property color accent: "#e22238"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Pirata One"
    property date now: new Date()
    readonly property color red: "#e22238"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var tracks: [
        { n: "Processor", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "Memory", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "Graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "Video Memory", s: P.vram(d), f: v(P.vramPct(d)) }] : []).concat([
        { n: "Disk", s: P.pct(d.disk) + "%", f: v(d.disk) }])
    // idle: the warning sticker double-flashes every few seconds
    SequentialAnimation {
        id: flashA
        NumberAnimation { target: sticker; property: "opacity"; to: 0.35; duration: 90 }
        NumberAnimation { target: sticker; property: "opacity"; to: 1; duration: 90 }
        PauseAnimation { duration: 120 }
        NumberAnimation { target: sticker; property: "opacity"; to: 0.35; duration: 90 }
        NumberAnimation { target: sticker; property: "opacity"; to: 1; duration: 160 }
    }
    Timer { interval: 4500; running: b.motion; repeat: true; onTriggered: flashA.restart() }
    readonly property var wave: [3, 7, 5, 9, 4, 8, 10, 6, 3, 9, 7, 5, 10, 4, 8, 6, 9, 3, 7, 10, 5, 8, 4, 9]

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            Layout.fillWidth: true
            Text { text: Qt.formatTime(b.now, "h:mm"); color: b.text; font.family: b.face; font.pixelSize: 78 }
            Item { Layout.fillWidth: true }
            Column {
                spacing: 4
                Rectangle { id: sticker; width: 148; height: 30; color: b.red
                    Text { anchors.centerIn: parent; text: "⚠ WARNING"; color: "white"; font.family: "monospace"; font.pixelSize: 15; font.bold: true; font.letterSpacing: 2 } }
                Text { anchors.right: parent.right; text: (120 + Math.round(b.v(b.d.cpu) * 0.9)) + " BPM"; color: b.text; font.family: "monospace"; font.pixelSize: 18; font.bold: true }
                Row { anchors.right: parent.right; spacing: 2
                    Repeater { model: [2, 1, 3, 1, 1, 2, 1, 3, 2, 1, 1, 2, 3, 1, 2]; Rectangle { width: modelData; height: 12; color: b.muted } } }
            }
        }
        Text { text: "SIDE A  ·  " + Qt.formatDate(b.now, "ddd d MMM").toUpperCase(); color: b.muted; font.family: "monospace"; font.pixelSize: 12; font.letterSpacing: 3 }
        Rectangle { Layout.fillWidth: true; height: 2; color: b.red }
        Repeater {
            model: b.tracks
            RowLayout {
                Layout.fillWidth: true; spacing: 10
                Text { text: (index < 9 ? "0" : "") + (index + 1); color: b.red; font.family: "monospace"; font.pixelSize: 15; font.bold: true }
                Text { text: modelData.n; color: b.text; font.family: b.face; font.pixelSize: 24; Layout.preferredWidth: 130 }
                Canvas {
                    Layout.fillWidth: true; height: 24
                    property real f: modelData.f
                    onFChanged: requestPaint(); onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var n = Math.floor(width / 5), w = b.wave
                        for (var i = 0; i < n; i++) {
                            var h = Math.max(2, w[(i * 7 + 3) % w.length] * 2.2 * (0.15 + 0.85 * f / 100))
                            g.fillStyle = i / n < f / 100 ? b.red : b.muted
                            g.fillRect(i * 5, (height - h) / 2, 3, h)
                        }
                    }
                }
                Text { text: modelData.s; color: b.text; font.family: "monospace"; font.pixelSize: 14; font.bold: true; Layout.minimumWidth: 96; horizontalAlignment: Text.AlignRight }
            }
        }
    }
}
