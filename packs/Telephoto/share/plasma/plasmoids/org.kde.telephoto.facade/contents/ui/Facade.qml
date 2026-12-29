import QtQuick
import "../code/parse.js" as P

// The brick back wall of the building across the courtyard on a hot evening: rows of open windows, blinds up and down,
// a fire escape zig-zagging down. Lights come on in more windows the more memory is in use. Four of the windows are framed
// by a telephoto viewfinder in turn while idle — one each for processor, memory, graphics load and video memory used /
// total (disk and swap without a graphics card) — and the framed one shows its reading big; a note card pinned at the bottom
// lists all four with the time, date, load and uptime.
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#322018"
    property color muted: "#886c58"
    property color accent: "#a65a40"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rufina"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var watch: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", w: 1 },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0), w: 6 },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", w: 8 } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", w: 8 },
                                   gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), w: 15 } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), w: 15 } ]
    readonly property int focusI: motion ? Math.floor(t / 4) % 4 : 0
    readonly property int lit: Math.round(v(d.mem) / 100 * 20)

    Rectangle { anchors.fill: parent; color: "#9a5640"; radius: 3 }
    Canvas { anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.strokeStyle = "rgba(60,30,20,0.25)"; g.lineWidth = 1
            for (var y = 0; y < height; y += 8) { g.beginPath(); g.moveTo(0, y); g.lineTo(width, y); g.stroke() } } }
    Grid {
        id: wins; x: 20; y: 14; columns: 5; rowSpacing: 18; columnSpacing: 26
        Repeater { model: 20
            Rectangle { width: 62; height: 52; color: index < f.lit ? "#ffd682" : "#3a3436"; border.color: "#ece4d4"; border.width: 3
                Rectangle { x: 3; y: 3; width: 56; height: 14 + ((index * 7) % 4) * 6 + (f.motion ? Math.sin(f.t * 0.3 + index) * 3 : 0); color: "#d8ccb4"; opacity: 0.9
                    Repeater { model: 4; Rectangle { y: 3 + index * 6; width: 56; height: 1; color: "#a89a80" } } }
                Rectangle { anchors.bottom: parent.bottom; width: 62; height: 4; color: "#ece4d4" } } }
    }
    Repeater { model: f.watch
        Item { property int w: modelData.w; property int col: w % 5; property int row: Math.floor(w / 5)
            x: 20 + col * 88 - 8; y: 14 + row * 70 - 8; width: 78; height: 68; visible: index === f.focusI
            Rectangle { anchors.fill: parent; radius: 34; color: "transparent"; border.color: "#141414"; border.width: 4 }
            Rectangle { anchors.centerIn: parent; width: parent.width - 8; height: 1; color: "#141414"; opacity: 0.5 }
            Rectangle { anchors.centerIn: parent; width: 1; height: parent.height - 8; color: "#141414"; opacity: 0.5 }
            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height + 2; width: lab.width + 12; height: 22; radius: 3; color: "#141414"
                Text { id: lab; anchors.centerIn: parent; text: modelData.n + "  " + modelData.s; color: "#ffd682"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 13 } } } }
    Rectangle {   // note card
        x: 14; y: 300; width: parent.width - 28; height: 126; color: "#f6f0e2"; rotation: -0.6
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: -4; width: 10; height: 10; radius: 5; color: "#324a6e" }
        Text { x: 14; y: 2; text: Qt.formatTime(f.now, "h:mm"); color: "#322018"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 48 }
        Text { x: 14; y: 64; text: Qt.formatDate(f.now, "dddd, MMMM d"); color: "#886c58"; font.family: f.face; font.pixelSize: 15 }
        Text { x: 14; y: 90; text: "load " + String(f.d.load || "0").split(" ")[0] + " · watching " + P.uptime(f.d.uptime); color: "#886c58"; font.family: f.face; font.pixelSize: 13 }
        Column { x: 230; y: 12; spacing: 6
            Repeater { model: f.watch
                Row { spacing: 6
                    Text { width: 96; text: modelData.n; color: index === f.focusI ? "#a65a40" : "#322018"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 13 }
                    Text { text: modelData.s; color: "#322018"; font.family: f.face; font.pixelSize: 13 } } } }
    }
    Timer { interval: 100; running: f.motion; repeat: true; onTriggered: f.t += 0.1 }
}
