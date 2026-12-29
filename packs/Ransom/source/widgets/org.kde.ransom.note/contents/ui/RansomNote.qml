import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The time and the machine's readings spelled out in letters cut from different magazines: each one on its own
// scrap (black, white or red), in its own face, a little crooked. The scraps reshuffle when the minute changes.
Item {
    id: n
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ffffff"
    property color muted: "#ac9898"
    property color accent: "#e60018"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Anton"
    property date now: new Date()
    readonly property var faces: ["Anton", "serif", "monospace", "sans-serif"]
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: n.now = new Date() }
    readonly property int salt: now.getHours() * 60 + now.getMinutes()
    // idle: now and then one cut-out letter of the time comes a little loose
    property int jig: -1
    property real jiggle: 0
    SequentialAnimation {
        id: jigA
        NumberAnimation { target: n; property: "jiggle"; to: 14; duration: 120 }
        NumberAnimation { target: n; property: "jiggle"; to: -9; duration: 150 }
        NumberAnimation { target: n; property: "jiggle"; to: 5; duration: 130 }
        NumberAnimation { target: n; property: "jiggle"; to: 0; duration: 200; easing.type: Easing.OutQuad }
    }
    Timer { interval: 5500; running: n.motion; repeat: true; onTriggered: { n.jig = (n.jig + 2) % 5; jigA.restart() } }
    function h(i, s) { var x = Math.sin((i + 1) * 12.9898 + s * 78.233) * 43758.5453; return x - Math.floor(x) }

    component Cutout: Flow {
        property string words: ""
        property int size: 30
        property int seed: 0
        spacing: 3
        Repeater {
            model: parent.words.split("")
            Item {
                readonly property real r: n.h(index, parent.seed + n.salt)
                readonly property real r2: n.h(index + 17, parent.seed + n.salt)
                readonly property bool gap: modelData === " "
                width: gap ? parent.size * 0.35 : t.implicitWidth + 10; height: parent.size * 1.35
                Rectangle {
                    visible: !parent.gap
                    anchors.fill: parent
                    rotation: (parent.r - 0.5) * 10 + (parent.parent.seed === 1 && index === n.jig ? n.jiggle : 0)
                    color: parent.r < 0.34 ? "#0c0a0a" : parent.r < 0.67 ? "#ffffff" : "#e60018"
                    border.color: parent.r < 0.34 ? "#ffffff" : "#0c0a0a"; border.width: parent.r2 < 0.5 ? 1.5 : 0
                    Text {
                        id: t
                        anchors.centerIn: parent
                        text: modelData
                        color: parent.parent.r >= 0.34 && parent.parent.r < 0.67 ? "#0c0a0a" : "#ffffff"
                        font.family: n.faces[Math.floor(parent.parent.r2 * 4)]
                        font.bold: parent.parent.r2 > 0.3
                        font.italic: parent.parent.r2 > 0.8
                        font.pixelSize: parent.parent.parent.size * (0.85 + parent.parent.r2 * 0.3)
                    }
                }
            }
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        Cutout { Layout.fillWidth: true; words: Qt.formatTime(n.now, "hh:mm"); size: 54; seed: 1 }
        Cutout { Layout.fillWidth: true; words: Qt.formatDate(n.now, "dddd").toUpperCase(); size: 22; seed: 2 }
        Rectangle { Layout.fillWidth: true; height: 3; color: n.accent }
        Cutout { Layout.fillWidth: true; words: "CPU " + P.pct(n.d.cpu) + "%  MEM " + P.pct(n.d.mem) + "%"; size: 18; seed: 3 }
        Cutout { Layout.fillWidth: true; visible: P.hasGpu(n.d); words: "GPU " + P.pct(n.d.gpu) + "%  VRAM " + P.vram(n.d).replace(/ /g, ""); size: 18; seed: 4 }
        Text { text: "WE'VE TAKEN " + P.uptime(n.d.uptime).toUpperCase() + " OF YOUR TIME"; color: n.muted; font.family: n.face; font.pixelSize: 14; font.letterSpacing: 1 }
    }
}
