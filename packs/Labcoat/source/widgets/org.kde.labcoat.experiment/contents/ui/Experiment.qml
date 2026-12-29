import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The lab console. The time glows green on a chunky round-bezel monitor with the experiment number (the day of the
// year); below it a rack of test tubes fills and bubbles, one per reading.
Item {
    id: e
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#10141e"
    property color muted: "#546882"
    property color accent: "#7c3cb0"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Freckle Face"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: e.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property int doy: Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000)
    readonly property var tubes: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#d62828" },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#8ccc3c" }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#5a96ce" },
        { n: "VIDEO MEM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#7c3cb0" }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#fce428" }])
    property real bub: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (e.visible) && e.motion
        onTriggered: { var lo = 0, span = (1) - lo; e.bub = lo + ((e.bub - lo) + span * 83 / (2400)) % span }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        Rectangle {   // the monitor
            Layout.fillWidth: true; implicitHeight: 118; radius: 26; color: "#aac8e2"; border.color: "#10141e"; border.width: 2.5
            Rectangle {
                anchors.fill: parent; anchors.margins: 14; radius: 16; color: "#0c1a14"; border.color: "#10141e"; border.width: 2
                Text { x: 16; anchors.verticalCenter: parent.verticalCenter; text: Qt.formatTime(e.now, "h:mm"); color: "#8ccc3c"; font.family: e.face; font.pixelSize: 62 }
                Column { anchors.right: parent.right; anchors.rightMargin: 16; anchors.verticalCenter: parent.verticalCenter; spacing: 2
                    Text { anchors.right: parent.right; text: "EXPERIMENT #" + e.doy; color: "#fce428"; font.family: e.face; font.pixelSize: 18 }
                    Text { anchors.right: parent.right; text: Qt.formatDate(e.now, "ddd d MMM"); color: "#8ccc3c"; font.family: e.face; font.pixelSize: 16 } }
            }
        }
        Row {
            Layout.alignment: Qt.AlignHCenter; spacing: 22
            Repeater {
                model: e.tubes
                Column {
                    spacing: 4
                    Item {
                        anchors.horizontalCenter: parent.horizontalCenter; width: 30; height: 120
                        Rectangle { x: 0; y: 0; width: 30; height: 120; radius: 15; color: Qt.rgba(1, 1, 1, 0.55); border.color: "#10141e"; border.width: 2; clip: true
                            Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 3; x: 3; width: parent.width - 6; radius: 12; height: Math.max(8, (parent.height - 6) * modelData.f / 100); color: modelData.c
                                Repeater { model: 3; Rectangle { x: 5 + index * 6; y: parent.height - 6 - ((e.bub + index * 0.33) % 1) * Math.max(6, parent.height - 10); width: 4; height: 4; radius: 2; color: "white"; opacity: 0.7 } } } }
                        Rectangle { x: -5; y: 18; width: 40; height: 6; radius: 2; color: "#5a96ce"; border.color: "#10141e"; border.width: 1.5 }
                    }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: e.text; font.family: e.face; font.pixelSize: 15 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: e.muted; font.family: e.face; font.pixelSize: 12 }
                }
            }
        }
    }
}
