import QtQuick
import "../code/parse.js" as P

// The waiting-room menu: four rounded channel tiles — processor, memory, graphics load and video memory used / total
// (disk and swap without a graphics card) — each with its reading and a soft bar, and under them the calm, thin clock with
// the day and date. While idle a glowing blue highlight drifts from tile to tile.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#3c4044"
    property color muted: "#888c92"
    property color accent: "#34beed"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Quicksand"
    property date now: new Date()
    property int focusTile: 0
    readonly property color sky: "#34beed"
    implicitWidth: 440
    implicitHeight: 412
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var tiles: [
        { n: "Processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "Memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "Graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "Disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Grid {
        x: 0; y: 0; columns: 2; spacing: 14
        Repeater {
            model: w.tiles
            Item {
                width: (w.width - 14) / 2; height: 132
                property bool lit: w.motion && w.focusTile === index
                Rectangle {   // the glow when the highlight rests here
                    anchors.fill: parent; anchors.margins: -5; radius: 26; color: "transparent"
                    border.color: w.sky; border.width: 4; opacity: parent.lit ? 0.85 : 0
                    Behavior on opacity { NumberAnimation { duration: 450 } }
                }
                Rectangle {   // the tile
                    anchors.fill: parent; radius: 22; color: "#ffffff"
                    border.color: "#c4c8cc"; border.width: 2
                    Rectangle {   // its little screen
                        x: 12; y: 12; width: parent.width - 24; height: parent.height - 24; radius: 14
                        gradient: Gradient { GradientStop { position: 0; color: "#f6f8f9" } GradientStop { position: 1; color: "#e6eaed" } }
                        Text { x: 14; y: 8; text: modelData.n; color: "#7c8288"; font.family: w.face; font.pixelSize: 14; font.weight: Font.DemiBold }
                        Text { x: 14; y: 28; text: modelData.s; color: "#3c4044"; font.family: w.face; font.weight: Font.Bold
                               font.pixelSize: modelData.s.length > 6 ? 17 : 30 }
                        Rectangle {
                            x: 14; y: parent.height - 20; width: parent.width - 28; height: 8; radius: 4; color: "#d6dade"
                            Rectangle {
                                height: parent.height; radius: 4; color: w.sky; width: Math.max(8, parent.width * modelData.f / 100)
                                Behavior on width { enabled: w.motion; NumberAnimation { duration: 600; easing.type: Easing.OutCubic } }
                            }
                        }
                    }
                }
            }
        }
    }
    Rectangle { x: 0; y: 300; width: parent.width; height: 2; radius: 1; color: "#c4c8cc"; opacity: 0.7 }
    Text {   // the calm thin clock
        anchors.horizontalCenter: parent.horizontalCenter; y: 300
        text: Qt.formatTime(w.now, "h:mm"); color: w.muted; font.family: w.face; font.pixelSize: 72; font.weight: Font.Light
    }
    Text {
        anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom
        text: Qt.formatDate(w.now, "ddd M/d"); color: w.muted; font.family: w.face; font.pixelSize: 18; font.weight: Font.DemiBold
    }
    Timer { interval: 3200; running: w.motion; repeat: true; onTriggered: w.focusTile = (w.focusTile + 1) % 4 }
}
