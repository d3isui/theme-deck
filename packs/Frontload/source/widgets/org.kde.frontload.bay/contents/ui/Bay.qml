import QtQuick
import "../code/parse.js" as P

// The grey front-loader, face on. The light upper half holds the clock in red pixel figures on a black window, a power
// and a reset key and a red power light that breathes; the dark lower half is ribbed, and each of its four ribs fills red
// as far as its reading: processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card).
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#181818"
    property color muted: "#606060"
    property color accent: "#cc1e1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Jersey 10"
    property date now: new Date()
    readonly property color red: "#e0281e"
    implicitWidth: 440
    implicitHeight: 372
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var ribs: [
        { n: "PROCESSOR", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "MEMORY", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "GRAPHICS", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "VIDEO MEMORY", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Rectangle {   // the upper half: light grey
        id: upper
        x: 0; y: 0; width: parent.width; height: 150; radius: 6; color: "#c4c4c2"
        border.color: "#8a8a88"; border.width: 1
        Rectangle {   // the clock window
            x: 16; y: 16; width: 236; height: 92; radius: 3; color: "#121212"
            Text { anchors.centerIn: parent; text: Qt.formatTime(f.now, "hh:mm"); color: f.red; font.family: f.face; font.pixelSize: 96 }
        }
        Column {
            x: 268; y: 18; spacing: 2
            Text { text: Qt.formatDate(f.now, "dddd").toUpperCase(); color: "#1c1c1c"; font.family: f.face; font.pixelSize: 26 }
            Text { text: Qt.formatDate(f.now, "MMM d yyyy").toUpperCase(); color: "#505050"; font.family: f.face; font.pixelSize: 22 }
        }
        Row {   // power and reset keys with the power light
            x: 268; y: 76; spacing: 10
            Repeater {
                model: ["POWER", "RESET"]
                Column {
                    spacing: 2
                    Rectangle { width: 50; height: 16; radius: 2; color: "#d6d6d4"; border.color: "#6a6a68"; border.width: 1 }
                    Text { text: modelData; color: "#3a3a3a"; font.family: f.face; font.pixelSize: 14 }
                }
            }
            Rectangle {
                id: led; width: 12; height: 12; radius: 6; color: f.red; border.color: "#5a0e0e"; border.width: 1
                SequentialAnimation on opacity {
                    running: f.motion; loops: Animation.Infinite
                    NumberAnimation { to: 0.4; duration: 1600; easing.type: Easing.InOutSine }
                    NumberAnimation { to: 1.0; duration: 1600; easing.type: Easing.InOutSine }
                }
            }
        }
        Rectangle { x: 16; y: 120; width: parent.width - 32; height: 16; radius: 2; color: "#a8a8a6"   // the cartridge flap
                    Text { anchors.centerIn: parent; text: "UP " + P.uptime(f.d.uptime).toUpperCase() + "   ·   LOAD " + String(f.d.load || "0").split(" ")[0]
                           color: "#2a2a2a"; font.family: f.face; font.pixelSize: 15 } }
    }

    Rectangle {   // the dark, ribbed lower half
        x: 0; y: 156; width: parent.width; height: 216; radius: 6; color: "#4a4a4a"
        border.color: "#2a2a2a"; border.width: 1
        Column {
            x: 16; y: 14; width: parent.width - 32; spacing: 8
            Repeater {
                model: f.ribs
                Item {
                    width: parent.width; height: 42
                    Text { x: 0; y: 0; text: modelData.n; color: "#cfcfcd"; font.family: f.face; font.pixelSize: 18 }
                    Text { anchors.right: parent.right; y: 0; text: modelData.s; color: "#ffffff"; font.family: f.face; font.pixelSize: 18 }
                    Rectangle {   // the rib: a black stripe that fills red
                        y: 22; width: parent.width; height: 14; radius: 2; color: "#141414"
                        Rectangle {
                            x: 2; y: 2; height: parent.height - 4; radius: 1; color: f.red
                            width: Math.max(0, (parent.width - 4) * modelData.f / 100)
                            Behavior on width { enabled: f.motion; NumberAnimation { duration: 600; easing.type: Easing.OutCubic } }
                        }
                        Repeater {   // the ridges across the rib
                            model: 24
                            Rectangle { x: 6 + index * (parent.width - 12) / 24; y: 2; width: 1; height: parent.height - 4; color: "#000000"; opacity: 0.35 }
                        }
                    }
                }
            }
        }
    }
}
