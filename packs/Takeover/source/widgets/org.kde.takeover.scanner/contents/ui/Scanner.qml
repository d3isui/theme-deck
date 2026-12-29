import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An alien lab monitor analysing this puny Earth machine. Two antennas sit on a bolted lavender frame; inside, a beam
// sweeps the magenta screen over the readings, and a tube on the side fills with fizzing purple goo as memory fills.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f4ecfa"
    property color muted: "#b09cc4"
    property color accent: "#e61e8c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rubik Glitch"
    property date now: new Date()
    readonly property color mag: "#e61e8c"
    readonly property color tox: "#3ce646"
    readonly property color lav: "#beaadc"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var probes: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEMORY", s: P.vram(d), f: v(P.vramPct(d)) }] : [])
    property real sweep: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (s.visible) && s.motion
        onTriggered: { var lo = 0, span = (1) - lo; s.sweep = lo + ((s.sweep - lo) + span * 83 / (2600)) % span }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {   // the clock with a toxic glow behind magenta
            Layout.fillWidth: true; implicitHeight: 84
            Text { x: 5; y: 3; text: Qt.formatTime(s.now, "h:mm"); color: s.tox; opacity: 0.7; font.family: s.face; font.pixelSize: 68 }
            Text { x: 2; y: 0; text: Qt.formatTime(s.now, "h:mm"); color: s.mag; font.family: s.face; font.pixelSize: 68 }
            Column { anchors.right: parent.right; y: 14
                Text { anchors.right: parent.right; text: "EARTH DAY"; color: s.muted; font.family: s.face; font.pixelSize: 13 }
                Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "ddd d MMM").toUpperCase(); color: s.text; font.family: s.face; font.pixelSize: 20 } }
        }
        RowLayout {
            Layout.fillWidth: true; spacing: 10
            Rectangle {   // the monitor
                Layout.fillWidth: true; implicitHeight: list.implicitHeight + 46; radius: 10; color: "#beaadc"
                Repeater { model: [[10, 10], [-1, 10], [10, -1], [-1, -1]]
                    Rectangle { x: modelData[0] < 0 ? parent.width - 16 : modelData[0] - 4; y: modelData[1] < 0 ? parent.height - 16 : modelData[1] - 4; width: 8; height: 8; radius: 4; color: "#7a6496" } }
                Rectangle {
                    id: screen; anchors.fill: parent; anchors.margins: 14; radius: 6; color: "#1a0618"; clip: true; border.color: s.tox; border.width: 1.5
                    Rectangle { width: parent.width; height: 24; y: s.sweep * (parent.height + 24) - 24
                        gradient: Gradient { GradientStop { position: 0; color: "transparent" } GradientStop { position: 1; color: Qt.rgba(0.9, 0.12, 0.55, 0.45) } } }
                    ColumnLayout {
                        id: list; x: 10; y: 8; width: parent.width - 20; spacing: 4
                        Text { text: "ANALYSING EARTH MACHINE…"; color: s.tox; font.family: "monospace"; font.pixelSize: 12; font.bold: true }
                        Repeater { model: s.probes
                            ColumnLayout { Layout.fillWidth: true; spacing: 1
                                RowLayout { Layout.fillWidth: true
                                    Text { text: modelData.n; color: s.lav; font.family: "monospace"; font.pixelSize: 12; font.bold: true; Layout.fillWidth: true }
                                    Text { text: modelData.s; color: "white"; font.family: "monospace"; font.pixelSize: 13; font.bold: true } }
                                Rectangle { Layout.fillWidth: true; height: 6; radius: 3; color: "#3a1034"
                                    Rectangle { width: parent.width * Math.max(0.02, modelData.f / 100); height: 6; radius: 3; color: s.mag; border.color: s.tox; border.width: 1 } } } }
                    }
                }
            }
            Item {   // the goo tube
                implicitWidth: 40; Layout.fillHeight: true
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 0; width: 34; height: 10; radius: 3; color: "#7a6496" }
                Rectangle {
                    id: tube; anchors.horizontalCenter: parent.horizontalCenter; y: 8; width: 26; height: parent.height - 16; radius: 13; color: "#1a0618"; border.color: "#beaadc"; border.width: 2; clip: true
                    Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 2; x: 2; width: parent.width - 4; radius: 11; height: Math.max(6, (parent.height - 4) * s.v(s.d.mem) / 100); color: "#9632dc"
                        Repeater { model: 4; Rectangle { x: 4 + (index * 5) % 12; y: parent.height - 10 - ((s.sweep * 60 + index * 23) % Math.max(10, parent.height - 10)); width: 4; height: 4; radius: 2; color: "#e6b4ff"; opacity: 0.8 } } }
                }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; width: 34; height: 10; radius: 3; color: "#7a6496" }
            }
        }
    }
}
