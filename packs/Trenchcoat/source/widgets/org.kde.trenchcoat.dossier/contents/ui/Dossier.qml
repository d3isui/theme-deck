import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A manila dossier on this machine. The agent's codename is the day of the year; each reading starts blacked out and
// the redaction peels back one line at a time, over and over; a red stamp sits crookedly across the corner.
Item {
    id: dz
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#100e10"
    property color muted: "#64546a"
    property color accent: "#78326a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Boogaloo"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: folder.implicitHeight + 18
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: dz.now = new Date() }
    function v(a) { a = Number(a); return isFinite(a) ? Math.max(0, Math.min(100, a)) : 0 }
    readonly property int doy: Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000)
    readonly property var lines: [
        { n: "Processor activity", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "Memory in use", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "Graphics card load", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "Video memory", s: P.vram(d), f: v(P.vramPct(d)) }] : []).concat([
        { n: "Disk", s: P.pct(d.disk) + "%", f: v(d.disk) }])
    property int shown: lines.length
    Timer { interval: 1400; running: dz.visible && dz.motion; repeat: true; onTriggered: dz.shown = (dz.shown + 1) % (dz.lines.length + 3) }

    Rectangle { x: 18; y: 0; width: 120; height: 26; radius: 6; color: "#d6b06a"; border.color: "#100e10"; border.width: 2 }
    Rectangle {
        id: folder
        y: 18; width: parent.width; implicitHeight: col.implicitHeight + 30; radius: 6; color: "#e6c47e"; border.color: "#100e10"; border.width: 2
        ColumnLayout {
            id: col
            x: 18; y: 14; width: parent.width - 36; spacing: 6
            RowLayout {
                Layout.fillWidth: true
                Column {
                    Text { text: "AGENT FILE № " + dz.doy; color: "#78326a"; font.family: dz.face; font.pixelSize: 18 }
                    Text { text: Qt.formatTime(dz.now, "h:mm"); color: "#100e10"; font.family: dz.face; font.pixelSize: 60 }
                }
                Item { Layout.fillWidth: true }
                Rectangle {   // the stamp
                    width: 140; height: 46; color: "transparent"; border.color: "#cc1e1e"; border.width: 3; radius: 4; rotation: -9; opacity: 0.85
                    Text { anchors.centerIn: parent; text: "TOP SECRET"; color: "#cc1e1e"; font.family: dz.face; font.pixelSize: 24 }
                }
            }
            Text { text: "Subject observed on " + Qt.formatDate(dz.now, "dddd d MMMM") + ":"; color: "#64546a"; font.family: dz.face; font.pixelSize: 16 }
            Repeater {
                model: dz.lines
                RowLayout {
                    Layout.fillWidth: true; spacing: 8
                    Text { text: "• " + modelData.n; color: "#100e10"; font.family: dz.face; font.pixelSize: 18; Layout.fillWidth: true }
                    Item {
                        implicitWidth: Math.max(80, val.implicitWidth + 10); implicitHeight: 22
                        Text { id: val; anchors.right: parent.right; text: modelData.s; color: modelData.f > 80 ? "#cc1e1e" : "#100e10"; font.family: dz.face; font.pixelSize: 19 }
                        Rectangle { anchors.fill: parent; color: "#100e10"; visible: index >= dz.shown }
                    }
                }
            }
        }
    }
}
