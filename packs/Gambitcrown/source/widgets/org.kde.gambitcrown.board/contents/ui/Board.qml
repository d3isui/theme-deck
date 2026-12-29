import QtQuick
import "../code/parse.js" as P

// A purple-and-onyx chessboard edged in gold. Four ivory pieces stand on the near rank and advance up their files square by
// square as their readings rise — processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card) — toward a lone black king waiting at the far side. A glint of gold light sweeps the board while idle. The
// time is set in a royal serif above, with the date, load and uptime on a gold plaque.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0e8f8"
    property color muted: "#9c8cb0"
    property color accent: "#d6b050"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rozha One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var pieces: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", file: 1 },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1), file: 3 },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", file: 5 } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%", file: 5 },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d), file: 7 } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), file: 7 } ]
    readonly property real sq: 34

    Rectangle { anchors.fill: parent; color: "#120c1a" }
    Text { x: 18; y: 4; text: Qt.formatTime(b.now, "HH:mm"); color: "#d6b050"; font.family: b.face; font.pixelSize: 58 }
    Rectangle { x: 190; y: 22; width: 254; height: 56; color: "#d6b050"; radius: 2
        Rectangle { anchors.fill: parent; anchors.margins: 3; color: "transparent"; border.color: "#7a5a1e"; border.width: 1 }
        Text { x: 12; y: 6; text: Qt.formatDate(b.now, "dddd d MMMM"); color: "#1a1024"; font.family: b.face; font.pixelSize: 17 }
        Text { x: 12; y: 30; text: "load " + String(b.d.load || "0").split(" ")[0] + "   reign " + P.uptime(b.d.uptime); color: "#3a2a4a"; font.family: b.face; font.pixelSize: 13 } }
    Rectangle { x: 88; y: 92; width: b.sq * 8 + 12; height: b.sq * 8 + 12; color: "#d6b050"
        Grid { x: 6; y: 6; columns: 8
            Repeater { model: 64; Rectangle { width: b.sq; height: b.sq; color: (Math.floor(index / 8) + index % 8) % 2 ? "#1a1224" : "#5a2a8c" } } } }
    Rectangle { x: 94; y: 98; width: b.sq * 8; height: b.sq * 8; clip: true; color: "transparent"
        Rectangle { x: b.motion ? ((b.t * 60) % 700) - 300 : -400; y: -80; width: 60; height: 460; rotation: 30; opacity: 0.12
            gradient: Gradient { orientation: Gradient.Horizontal; GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#fff0c0" } GradientStop { position: 1; color: "#00ffffff" } } } }
    Item {   // black king on the far rank
        x: 94 + 4 * b.sq; y: 98 + 2; width: b.sq; height: b.sq
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 12; width: 20; height: 18; radius: 4; color: "#0c0810"; border.color: "#d6b050" }
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 4; width: 4; height: 10; color: "#d6b050" }
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 7; width: 10; height: 3; color: "#d6b050" } }
    Repeater { model: b.pieces
        Item { property int rank: Math.min(6, Math.round(modelData.f / 100 * 6))
            x: 94 + modelData.file * b.sq - b.sq; y: 98 + (7 - rank) * b.sq; width: b.sq * 2; height: b.sq
            Behavior on y { NumberAnimation { duration: 600; easing.type: Easing.OutCubic } }
            Rectangle { x: b.sq / 2 - 11; y: 18; width: 22; height: 12; radius: 3; color: "#f4ecd8"; border.color: "#8a7040" }
            Rectangle { x: b.sq / 2 - 7; y: 6; width: 14; height: 14; radius: 7; color: "#f4ecd8"; border.color: "#8a7040" }
            Rectangle { x: b.sq - 2; y: 4; width: 44; height: 26; radius: 2; color: "#d0120c1a"; border.color: "#d6b050"; border.width: 1
                Text { x: 3; y: 0; text: modelData.n; color: "#d6b050"; font.family: b.face; font.pixelSize: 10 }
                Text { x: 3; y: 11; text: modelData.s; color: "#f4ecd8"; font.family: b.face; font.pixelSize: modelData.s.length > 6 ? 8 : 11 } } } }
    Text { x: 94; y: 392; text: "a  b  c  d  e  f  g  h"; color: "#7a6a90"; font.family: b.face; font.pixelSize: 12; font.letterSpacing: 9 }
    Timer { interval: 60; running: b.motion; repeat: true; onTriggered: b.t += 0.06 }
}
