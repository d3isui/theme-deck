import QtQuick
import "../code/parse.js" as P

// Two screens. On the television, four cyan bars for processor, memory, graphics load and video memory used / total
// (disk and swap without a graphics card) over the menu's fine pinstripes; on the chunky handheld pad below, the clock and
// the date. While idle a stylus now and then taps the pad's screen.
Item {
    id: t
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#eceef0"
    property color muted: "#969a9e"
    property color accent: "#00a3d9"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Dosis"
    property date now: new Date()
    readonly property color cyan: "#00a3d9"
    implicitWidth: 440
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var bars: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Rectangle {   // the television
        x: 30; y: 0; width: parent.width - 60; height: 196; radius: 10; color: "#151517"
        border.color: "#3a3a40"; border.width: 1.5
        Rectangle {
            id: tv; x: 10; y: 10; width: parent.width - 20; height: parent.height - 20; radius: 4; color: "#f4f5f6"; clip: true
            Canvas {   // the menu's pinstripes
                anchors.fill: parent
                onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(0,0,0,0.06)"; g.lineWidth = 1
                           for (var x = -height; x < width; x += 6) { g.beginPath(); g.moveTo(x, height); g.lineTo(x + height, 0); g.stroke() } }
            }
            Row {
                x: 16; y: 12; spacing: 12
                Repeater {
                    model: t.bars
                    Column {
                        width: (tv.width - 32 - 36) / 4; spacing: 2
                        Item {
                            width: parent.width; height: 104
                            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 30; height: parent.height; radius: 8; color: "#dfe3e6" }
                            Rectangle {
                                anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; width: 30; radius: 8; color: t.cyan
                                height: Math.max(10, parent.height * modelData.f / 100)
                                Behavior on height { enabled: t.motion; NumberAnimation { duration: 600; easing.type: Easing.OutCubic } }
                            }
                        }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s.split(" / ")[0]; color: "#2c3034"; font.family: t.face; font.pixelSize: 17; font.weight: Font.Bold }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#7a8086"; font.family: t.face; font.pixelSize: 12 }
                    }
                }
            }
        }
    }
    Rectangle { x: parent.width / 2 - 40; y: 196; width: 80; height: 10; color: "#2a2a2e" }   // the stand

    Rectangle {   // the handheld pad
        id: pad
        x: 0; y: 214; width: parent.width; height: 206; radius: 46; color: "#1a1a1c"
        border.color: "#3a3a40"; border.width: 1.5
        Rectangle {   // its screen
            id: lcd; anchors.horizontalCenter: parent.horizontalCenter; y: 18; width: 236; height: 170; radius: 6; color: "#0a0a0c"
            Rectangle {
                x: 8; y: 8; width: parent.width - 16; height: parent.height - 16; radius: 3; color: "#ffffff"; clip: true
                Rectangle { x: 0; y: 0; width: parent.width; height: 26; color: t.cyan
                            Text { x: 10; anchors.verticalCenter: parent.verticalCenter; text: "up " + P.uptime(t.d.uptime); color: "white"; font.family: t.face; font.pixelSize: 14; font.weight: Font.DemiBold } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 26; text: Qt.formatTime(t.now, "h:mm"); color: "#26292c"; font.family: t.face; font.pixelSize: 74; font.weight: Font.DemiBold }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 112; text: Qt.formatDate(t.now, "dddd, MMMM d"); color: "#6a7076"; font.family: t.face; font.pixelSize: 16 }
                Rectangle {   // idle: a stylus taps the screen
                    id: tap; width: 24; height: 24; radius: 12; color: "transparent"; border.color: t.cyan; border.width: 2; opacity: 0; x: 150; y: 70
                    SequentialAnimation {
                        id: tapAnim
                        PropertyAction { target: tap; property: "scale"; value: 0.3 }
                        PropertyAction { target: tap; property: "opacity"; value: 0.9 }
                        ParallelAnimation { NumberAnimation { target: tap; property: "scale"; to: 1.6; duration: 500 }
                                            NumberAnimation { target: tap; property: "opacity"; to: 0; duration: 500 } }
                    }
                    Timer { interval: 5200; running: t.motion; repeat: true
                            onTriggered: { tap.x = 20 + Math.random() * 160; tap.y = 40 + Math.random() * 70; tapAnim.restart() } }
                }
            }
        }
        Rectangle { x: 34; y: 40; width: 40; height: 40; radius: 20; color: "#2c2c30"; border.color: "#0a0a0c"; border.width: 2 }   // sticks
        Rectangle { x: parent.width - 74; y: 40; width: 40; height: 40; radius: 20; color: "#2c2c30"; border.color: "#0a0a0c"; border.width: 2 }
        Grid { x: 30; y: 108; columns: 3; spacing: 0   // the cross pad
            Repeater { model: 9; Rectangle { width: 16; height: 16; color: [1, 3, 4, 5, 7].indexOf(index) >= 0 ? "#3a3a40" : "transparent" } } }
        Grid { x: parent.width - 82; y: 106; columns: 2; spacing: 6   // four keys
            Repeater { model: 4; Rectangle { width: 18; height: 18; radius: 9; color: "#3a3a40" } } }
    }
}
