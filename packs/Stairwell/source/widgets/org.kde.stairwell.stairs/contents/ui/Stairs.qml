import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A staircase that only goes down. The time sits up on the lawn in wide classical capitals, with a black bar laid
// across its brow; each reading below is a step lower and further right, a concrete tread whose shadow (the fill)
// grows with the load.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1a201e"
    property color muted: "#606a64"
    property color accent: "#34783c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Marcellus"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    property int climb: -1
    Timer { id: climbStep; interval: 260; repeat: true; onTriggered: { s.climb--; if (s.climb < 0) stop() } }
    Timer { interval: 10000; running: s.motion; repeat: true; onTriggered: { s.climb = s.treads.length - 1; climbStep.restart() } }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var treads: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEMORY", s: P.vram(d), f: v(P.vramPct(d)) }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk) }])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 0
        Item {
            Layout.fillWidth: true; implicitHeight: 92
            Rectangle { x: 0; y: 88; width: parent.width; height: 4; color: "#568c3e" }   // the lawn edge
            Text { id: clock; x: 2; y: 4; text: Qt.formatTime(s.now, "h:mm"); color: s.text; font.family: s.face; font.pixelSize: 64; font.letterSpacing: 4 }
            Rectangle { x: clock.x - 2; y: clock.y + clock.height - 8; width: clock.width + 6; height: 5; color: s.text; opacity: 0.85 }   // the nosing of the top step
            Column {
                anchors.right: parent.right; y: 22
                Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "dddd").toUpperCase(); color: s.muted; font.family: s.face; font.pixelSize: 14; font.letterSpacing: 3 }
                Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "d MMMM").toUpperCase(); color: s.text; font.family: s.face; font.pixelSize: 20; font.letterSpacing: 2 }
            }
        }
        Repeater {
            model: s.treads
            Item {
                Layout.fillWidth: true; implicitHeight: 40
                readonly property real inset: index * 26
                Rectangle { x: parent.inset; y: 0; width: parent.width - parent.inset; height: 40; color: Qt.rgba(s.text.r, s.text.g, s.text.b, 0.05 + index * 0.025) }
                Rectangle { x: parent.inset; y: 0; width: parent.width - parent.inset; height: 1.5; color: s.text; opacity: 0.55 }
                Rectangle { x: parent.inset; y: 0; width: 1.5; height: 40; color: s.text; opacity: 0.55 }
                Rectangle {   // idle: a little light climbs the stairs now and then, one step at a time
                    x: parent.inset + 6; y: 30; width: 8; height: 8; radius: 4; color: s.accent
                    opacity: index === s.climb ? 1 : 0
                    Behavior on opacity { NumberAnimation { duration: 180 } }
                }
                Rectangle { x: parent.inset; y: 36; height: 4; width: (parent.width - parent.inset) * modelData.f / 100; color: s.accent }
                Text { x: parent.inset + 10; y: 9; text: modelData.n; color: s.text; opacity: 0.78; font.family: s.face; font.pixelSize: 15; font.letterSpacing: 2 }
                Text { anchors.right: parent.right; anchors.rightMargin: 8; y: 6; text: modelData.s; color: s.text; font.family: s.face; font.pixelSize: 20 }
            }
        }
    }
}
