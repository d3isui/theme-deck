import QtQuick
import "../code/parse.js" as P

// An evening's dance card, folded open on a ballroom table beside a candle and a sealed letter. The card is engraved with
// the time and date, and each dance is promised to one meter — processor, memory, graphics load and video memory used /
// total (disk and swap without a graphics card) — with a little ribbon filled to its reading. The candle flame stirs while
// idle and a slow waltz turns the chandelier's light across the table. Load and uptime are written on the letter.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#322828"
    property color muted: "#82706c"
    property color accent: "#aa505a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sorts Mill Goudy"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var dances: [ { n: "the Processor", k: "cotillion", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "the Memory", k: "quadrille", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                    gpu ? { n: "the Graphics", k: "reel", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "the Disk", k: "reel", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "the Video memory", k: "waltz", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "the Swap", k: "waltz", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]

    Rectangle { anchors.fill: parent; radius: 6; gradient: Gradient { GradientStop { position: 0; color: "#e8dccb" } GradientStop { position: 1; color: "#d4c2aa" } } }
    Rectangle { x: c.motion ? 60 + Math.sin(c.t * 0.3) * 120 : 120; y: -60; width: 260; height: 260; radius: 130; color: "#fff4d8"; opacity: 0.35 }
    Rectangle {   // the card
        x: 22; y: 22; width: 280; height: 396; radius: 3; color: "#fbf8f0"; border.color: "#c8aa64"; border.width: 2; rotation: -1.5
        Rectangle { anchors.fill: parent; anchors.margins: 7; color: "transparent"; border.color: "#c8aa64"; border.width: 0.6 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 16; text: "this evening"; color: "#aa505a"; font.family: c.face; font.italic: true; font.pixelSize: 16 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 34; text: Qt.formatTime(c.now, "h:mm"); color: "#322828"; font.family: c.face; font.pixelSize: 64 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 108; text: Qt.formatDate(c.now, "dddd, the d") + " of " + Qt.formatDate(c.now, "MMMM"); color: "#5a4a46"; font.family: c.face; font.pixelSize: 16 }
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 136; width: 160; height: 1; color: "#c8aa64" }
        Column { x: 24; y: 150; spacing: 10
            Repeater { model: c.dances
                Column { spacing: 2
                    Row { spacing: 6
                        Text { text: (index + 1) + ".  " + modelData.k; color: "#82706c"; font.family: c.face; font.italic: true; font.pixelSize: 14; width: 104 }
                        Text { text: "with " + modelData.n; color: "#322828"; font.family: c.face; font.pixelSize: 14 } }
                    Row { spacing: 8; x: 22
                        Rectangle { width: 130; height: 6; radius: 3; color: "#f0e4dc"; anchors.verticalCenter: parent.verticalCenter
                            Rectangle { width: parent.width * modelData.f / 100; height: 6; radius: 3; color: modelData.f > 85 ? "#962832" : "#8ca082"
                                Behavior on width { enabled: c.motion; NumberAnimation { duration: 700 } } } }
                        Text { text: modelData.s; color: "#5a4a46"; font.family: c.face; font.pixelSize: 13 } } } }
        }
    }
    Rectangle {   // letter
        x: 318; y: 250; width: 128; height: 90; color: "#f4ecdc"; rotation: 6; border.color: "#d8c8ae"
        Rectangle { anchors.centerIn: parent; width: 22; height: 22; radius: 11; color: "#962832" }
        Text { x: 8; y: 6; text: "load " + String(c.d.load || "0").split(" ")[0]; color: "#5a4a46"; font.family: c.face; font.italic: true; font.pixelSize: 13 }
        Text { x: 8; y: 66; text: "since " + P.uptime(c.d.uptime); color: "#5a4a46"; font.family: c.face; font.italic: true; font.pixelSize: 13 }
    }
    Item {   // candle
        x: 360; y: 60; width: 40; height: 170
        Rectangle { x: 6; y: 150; width: 28; height: 10; radius: 3; color: "#c8aa64" }
        Rectangle { x: 13; y: 60; width: 14; height: 92; color: "#fbf6e8" }
        Rectangle { x: 15 + (c.motion ? Math.sin(c.t * 4) : 0); y: 40; width: 10; height: 20 + (c.motion ? Math.sin(c.t * 7) * 2 : 0); radius: 5; color: "#f8c860" }
        Rectangle { x: -14; y: 16; width: 68; height: 68; radius: 34; color: "#fff0c0"; opacity: 0.25 }
    }
    Timer { interval: 80; running: c.motion; repeat: true; onTriggered: c.t += 0.08 }
}
