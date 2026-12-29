import QtQuick
import "../code/parse.js" as P

// A card of blessings, framed in gold and the Greek key. The clock in wide, carved Julius Sans One; four boons in the
// colours of the gods, each with an emblem, a level and a bar for its reading — processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card). Embers drift up from the foot while idle.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f6e2c8"
    property color muted: "#b48c82"
    property color accent: "#e8b446"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Julius Sans One"
    property date now: new Date()
    readonly property color gold: "#e8b446"
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var boons: [
        { n: "PROCESSOR", f: v(d.cpu), s: P.pct(d.cpu) + "%", c: "#e8483c", g: "✦" },
        { n: "MEMORY", f: v(d.mem), s: P.pct(d.mem) + "%", c: "#4ab0e8", g: "☽" },
        gpu ? { n: "GRAPHICS", f: v(d.gpu), s: P.pct(d.gpu) + "%", c: "#6ad05a", g: "☀" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%", c: "#6ad05a", g: "☀" },
        gpu ? { n: "VIDEO MEMORY", f: v(P.vramPct(d)), s: P.vram(d), c: "#b47ae8", g: "❖" }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#b47ae8", g: "❖" }
    ]

    Rectangle {
        id: card
        anchors.fill: parent; radius: 4; color: "#1a0a0e"; border.color: s.gold; border.width: 3; clip: true
        Rectangle { anchors.fill: parent; anchors.margins: 6; color: "transparent"; border.color: "#7a5418"; border.width: 1 }
        Canvas {   // the Greek key along the top and foot
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); g.strokeStyle = "#e8b446"; g.lineWidth = 1.6
                function key(y) { for (var x = 14; x + 12 <= width - 14; x += 12) { g.beginPath(); g.moveTo(x, y + 8); g.lineTo(x, y); g.lineTo(x + 9, y); g.lineTo(x + 9, y + 6); g.lineTo(x + 3, y + 6); g.lineTo(x + 3, y + 2); g.lineTo(x + 6, y + 2); g.lineTo(x + 6, y + 4); g.stroke() }
                                  g.beginPath(); g.moveTo(14, y + 8); g.lineTo(width - 14, y + 8); g.stroke() }
                key(14); key(height - 24)
            }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 30; text: Qt.formatTime(s.now, "h:mm"); color: "#fae0a0"; font.family: s.face; font.pixelSize: 58 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 100; text: Qt.formatDate(s.now, "dddd · d MMMM").toUpperCase(); color: "#c89a72"; font.family: s.face; font.pixelSize: 13; font.letterSpacing: 2 }
        Column {
            x: 24; y: 132; width: parent.width - 48; spacing: 10
            Repeater {
                model: s.boons
                Item {
                    width: parent.width; height: 54
                    Rectangle {   // the emblem
                        width: 50; height: 50; radius: 25; color: "#0c0406"; border.color: modelData.c; border.width: 3
                        Rectangle { anchors.centerIn: parent; width: 40; height: 40; radius: 20; color: "transparent"; border.color: s.gold; border.width: 1 }
                        Text { anchors.centerIn: parent; text: modelData.g; color: modelData.c; font.pixelSize: 22 }
                    }
                    Text { x: 64; y: 2; text: modelData.n; color: "#f6e2c8"; font.family: s.face; font.pixelSize: 14; font.letterSpacing: 1 }
                    Text { anchors.right: parent.right; y: 0; text: "LV. " + Math.max(1, Math.ceil(modelData.f / 10)); color: s.gold; font.family: s.face; font.pixelSize: 14 }
                    Text { x: 64; y: 20; text: modelData.s; color: modelData.c; font.family: s.face; font.pixelSize: 15 }
                    Rectangle {
                        x: 64; y: 42; width: parent.width - 64; height: 6; color: "#3a1418"; border.color: "#7a5418"; border.width: 1
                        Rectangle { x: 1; y: 1; height: 4; color: modelData.c; width: Math.max(2, (parent.width - 2) * modelData.f / 100)
                                    Behavior on width { enabled: s.motion; NumberAnimation { duration: 600; easing.type: Easing.OutCubic } } }
                    }
                }
            }
        }
        Repeater {   // idle: embers
            model: 9
            Rectangle {
                id: ember; width: 3; height: 3; radius: 1.5; color: index % 2 ? "#ff8a3a" : "#ffd27a"; opacity: 0
                x: 30 + (index * 47) % (card.width - 60); y: card.height - 30
                SequentialAnimation { running: s.motion; loops: Animation.Infinite
                    PauseAnimation { duration: (index * 613) % 4000 }
                    ParallelAnimation {
                        NumberAnimation { target: ember; property: "y"; from: card.height - 30; to: card.height - 150; duration: 3200 }
                        SequentialAnimation { NumberAnimation { target: ember; property: "opacity"; to: 0.9; duration: 600 }
                                              NumberAnimation { target: ember; property: "opacity"; to: 0; duration: 2600 } } } }
            }
        }
    }
}
