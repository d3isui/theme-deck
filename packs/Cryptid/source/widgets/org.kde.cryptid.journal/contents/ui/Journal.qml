import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A page torn from a monster hunter's field journal. Today's entry number is the day of the year; the time is in slab
// capitals with an orange extruded edge; a coded line holds today's weekday (each letter shifted three places along the
// alphabet: shift it back to read it); and the machine's readings are logged as anomalies.
Item {
    id: j
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#282018"
    property color muted: "#6e5e48"
    property color accent: "#b04614"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Holtwood One SC"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: page.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: j.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    // idle: like a photo of something that would not hold still, the time's print layers jitter now and then
    property real shake: 0
    SequentialAnimation {
        id: shakeA
        NumberAnimation { target: j; property: "shake"; to: 3; duration: 70 }
        NumberAnimation { target: j; property: "shake"; to: -2; duration: 80 }
        NumberAnimation { target: j; property: "shake"; to: 2.5; duration: 70 }
        NumberAnimation { target: j; property: "shake"; to: 0; duration: 260; easing.type: Easing.OutQuad }
    }
    Timer { interval: 9000; running: j.motion; repeat: true; onTriggered: shakeA.restart() }
    readonly property int doy: Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000)
    function cipher(s) { return s.toUpperCase().replace(/[A-Z]/g, function (c) { return String.fromCharCode((c.charCodeAt(0) - 65 + 3) % 26 + 65) }) }
    readonly property var logs: [
        { n: "Processor", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "Memory", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "Graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "Video memory", s: P.vram(d), f: v(P.vramPct(d)) }] : [])

    Rectangle {
        id: page
        width: parent.width; implicitHeight: col.implicitHeight + 34; radius: 4; color: "#eee4c6"; border.color: "#8a6e46"; border.width: 1.5
        Repeater { model: Math.floor(page.height / 26); Rectangle { x: 12; y: 30 + index * 26; width: page.width - 24; height: 1; color: "#b4a07a"; opacity: 0.5 } }
        Rectangle { x: 40; y: 0; width: 1.5; height: page.height; color: "#c86a4a"; opacity: 0.5 }
        ColumnLayout {
            id: col
            x: 52; y: 14; width: parent.width - 70; spacing: 6
            RowLayout {
                Layout.fillWidth: true
                Text { text: "ENTRY #" + j.doy; color: "#b04614"; font.family: j.face; font.pixelSize: 14 }
                Item { Layout.fillWidth: true }
                Text { text: Qt.formatDate(j.now, "d MMM yyyy"); color: "#6e5e48"; font.family: "serif"; font.italic: true; font.pixelSize: 15 }
            }
            Item {
                Layout.fillWidth: true; implicitHeight: 72
                Text { x: 4 + j.shake * 1.6; y: 5 - j.shake * 0.6; text: Qt.formatTime(j.now, "h:mm"); color: "#e87020"; font.family: j.face; font.pixelSize: 54 }
                Text { x: 2 - j.shake; y: 3 + j.shake * 0.5; text: Qt.formatTime(j.now, "h:mm"); color: "#783210"; font.family: j.face; font.pixelSize: 54 }
                Text { x: 0; y: 0; text: Qt.formatTime(j.now, "h:mm"); color: "#c8d2b4"; style: Text.Outline; styleColor: "#282018"; font.family: j.face; font.pixelSize: 54 }
            }
            Text { text: j.cipher(Qt.formatDate(j.now, "dddd")) + "  ←  shift back three"; color: "#283c3a"; font.family: "monospace"; font.pixelSize: 14; font.bold: true }
            Text { text: "Anomalies observed:"; color: "#6e5e48"; font.family: "serif"; font.italic: true; font.pixelSize: 15 }
            Repeater {
                model: j.logs
                RowLayout {
                    Layout.fillWidth: true; spacing: 8
                    Text { text: "✎ " + modelData.n; color: "#282018"; font.family: "serif"; font.italic: true; font.pixelSize: 16; Layout.preferredWidth: 130 }
                    Item { Layout.fillWidth: true; implicitHeight: 12
                        Rectangle { y: 5; width: parent.width; height: 1.5; color: "#8a6e46" }
                        Repeater { model: 6; Rectangle { x: index * parent.width / 5; y: 1; width: 1.5; height: 9; color: "#8a6e46" } }
                        Rectangle { x: parent.width * modelData.f / 100 - 6; y: -1; width: 12; height: 14; radius: 2; color: modelData.f > 80 ? "#b04614" : "#2a5c58"; rotation: 45 } }
                    Text { text: modelData.s; color: "#282018"; font.family: "serif"; font.bold: true; font.pixelSize: 15; Layout.minimumWidth: 92; horizontalAlignment: Text.AlignRight }
                }
            }
        }
    }
}
