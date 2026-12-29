import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A small graveyard on a lime hill under a pale moon. The time is carved on the biggest headstone ("here lies…"),
// and each reading has its own tombstone that rises out of the ground as its value climbs.
Item {
    id: g
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#101010"
    property color muted: "#5a6446"
    property color accent: "#d2281e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Griffy"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 320
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var stones: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)) }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk) }])

    Rectangle { anchors.fill: parent; radius: 10; color: "#8cc63c" }
    Rectangle { x: parent.width - 70; y: 14; width: 44; height: 44; radius: 22; color: "#f2f0e6"; opacity: 0.9 }
    Item {   // the big headstone, sunk into the hill
        x: 14; y: 16; width: 150; height: 290
        Rectangle { anchors.fill: parent; radius: 75; color: "#9aa0b4"; border.color: "#101010"; border.width: 3 }
        Rectangle { y: 75; x: 0; width: parent.width; height: parent.height - 75; color: "#9aa0b4"; border.color: "#101010"; border.width: 3 }
        Rectangle { x: 3; y: 70; width: parent.width - 6; height: 12; color: "#9aa0b4" }
        Column { anchors.horizontalCenter: parent.horizontalCenter; y: 32; spacing: 2
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: "here lies"; color: "#2a2e3a"; font.family: g.face; font.pixelSize: 16 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatTime(g.now, "h:mm"); color: "#101010"; font.family: g.face; font.pixelSize: 42 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatDate(g.now, "ddd d MMM"); color: "#2a2e3a"; font.family: g.face; font.pixelSize: 15 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: "R.I.P."; color: "#d2281e"; font.family: g.face; font.pixelSize: 20 } }
    }
    readonly property real sw: (width - 186) / stones.length
    Repeater {
        model: g.stones
        Rectangle {
            x: 178 + index * g.sw; y: g.height - 46 - (40 + 150 * modelData.f / 100); width: g.sw - 8; height: 300
            radius: width / 2; color: "#b4b8c8"; border.color: "#101010"; border.width: 2.5
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 14; width: parent.width - 8; text: modelData.s; color: "#101010"; font.family: g.face
                font.pixelSize: modelData.s.length > 5 ? 12 : 17; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
        }
    }
    Item {   // idle: now and then a little ghost rises from a grave and fades away
        id: ghost
        width: 22; height: 28; opacity: 0
        x: 178 + Math.max(0, g.stones.length - 1) * g.sw + (g.sw - 8) / 2 - 11; y: g.height - 120
        Rectangle { anchors.fill: parent; radius: 11; color: "#f4f2ea" }
        Rectangle { x: 6; y: 9; width: 3.5; height: 4.5; radius: 2; color: "#101010" }
        Rectangle { x: 12.5; y: 9; width: 3.5; height: 4.5; radius: 2; color: "#101010" }
        SequentialAnimation {
            id: ghostA
            PropertyAction { target: ghost; property: "y"; value: g.height - 120 }
            ParallelAnimation {
                NumberAnimation { target: ghost; property: "opacity"; to: 0.85; duration: 600 }
                NumberAnimation { target: ghost; property: "y"; to: g.height - 170; duration: 1800; easing.type: Easing.OutSine }
            }
            NumberAnimation { target: ghost; property: "opacity"; to: 0; duration: 700 }
        }
        Timer { interval: 14000; running: g.motion; repeat: true; onTriggered: ghostA.restart() }
    }
    Rectangle { x: 0; y: parent.height - 50; width: parent.width; height: 50; radius: 10; color: "#5a9214" }
    Rectangle { x: 0; y: parent.height - 50; width: parent.width; height: 12; color: "#5a9214" }
    Repeater {
        model: g.stones
        Text { x: 178 + index * g.sw; y: g.height - 38; width: g.sw - 8; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: "#f2f0e6"; font.family: g.face; font.pixelSize: 13; fontSizeMode: Text.HorizontalFit; minimumPixelSize: 8 }
    }
}
