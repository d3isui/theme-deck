import QtQuick
import "../code/parse.js" as P

// A shuttered room where time stopped long ago: a long table under cobwebs with the remains of a great tiered cake, a
// wall of clocks all frozen at twenty to nine — except one, which keeps the real time. Four candles stand on the table,
// burnt down as far as their readings — processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card) — their flames stirring while idle; dust motes drift. The date, load and uptime are written on
// a yellowed card.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ece2c8"
    property color muted: "#9c9074"
    property color accent: "#f0c878"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Libre Caslon Display"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var candles: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                     gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    component Dial: Item { id: dl; property real h: 8; property real m: 40; property bool live: false; width: 64; height: 64
        Rectangle { anchors.fill: parent; radius: 32; color: dl.live ? "#f4ecd4" : "#c8bc98"; border.color: "#5a4a30"; border.width: 3 }
        Rectangle { x: 30; y: 14; width: 4; height: 18; radius: 2; color: "#2a2016"; transformOrigin: Item.Bottom; rotation: (dl.h % 12 + dl.m / 60) * 30 }
        Rectangle { x: 31; y: 8; width: 2; height: 24; color: "#2a2016"; transformOrigin: Item.Bottom; rotation: dl.m * 6 } }

    Rectangle { anchors.fill: parent; color: "#241e16"; radius: 2 }
    Row { x: 18; y: 14; spacing: 10
        Dial { }  Dial { }  Dial { live: true; h: b.now.getHours(); m: b.now.getMinutes() }  Dial { }  Dial { } }
    Text { x: 18; y: 82; text: Qt.formatTime(b.now, "h:mm"); color: "#f0e4c4"; font.family: b.face; font.pixelSize: 44 }
    Text { x: 130; y: 96; text: "all the others stopped at twenty to nine"; color: "#9c9074"; font.family: b.face; font.italic: true; font.pixelSize: 13 }
    Canvas {   // table, cake, cobwebs
        anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.fillStyle = "#e2d6b4"; g.fillRect(0, 300, width, 140); g.fillStyle = "rgba(0,0,0,0.12)"; g.fillRect(0, 300, width, 6)
            g.fillStyle = "#cdbf98"; g.fillRect(300, 230, 120, 74); g.fillRect(316, 192, 88, 40); g.fillRect(334, 162, 52, 32)
            g.fillStyle = "rgba(80,70,50,0.35)"; for (var k = 0; k < 12; k++) g.fillRect(300 + (k * 37) % 120, 236 + (k * 13) % 60, 8, 5)
            g.strokeStyle = "rgba(230,224,206,0.5)"; g.lineWidth = 0.7
            for (var r = 1; r < 6; r++) { g.beginPath(); g.arc(width, 0, r * 26, Math.PI / 2, Math.PI); g.stroke() }
            for (var s = 0; s < 6; s++) { g.beginPath(); g.moveTo(width, 0); g.lineTo(width - 150 * Math.cos(s * Math.PI / 10), 150 * Math.sin(s * Math.PI / 10)); g.stroke() }
            for (var c = 0; c < 4; c++) { g.beginPath(); g.moveTo(300 + c * 40, 162 + c * 10); g.quadraticCurveTo(320 + c * 40, 150, 340 + c * 40, 172); g.stroke() } }
    }
    Row {
        x: 18; y: 160; spacing: 22
        Repeater { model: b.candles
            Column { spacing: 4; width: 52
                Item { width: 52; height: 140
                    Rectangle { x: 20; y: 140 - (20 + 100 * (1 - modelData.f / 100)); width: 12; height: 20 + 100 * (1 - modelData.f / 100); color: "#f4ecd4"
                        Behavior on height { enabled: b.motion; NumberAnimation { duration: 700 } } }
                    Rectangle { x: 21 + (b.motion ? Math.sin(b.t * 4 + index) : 0); y: 140 - (20 + 100 * (1 - modelData.f / 100)) - 16; width: 10; height: 16 + (b.motion ? Math.sin(b.t * 7 + index) * 2 : 0); radius: 5; color: "#f0c878" }
                    Rectangle { x: 6; y: 136; width: 40; height: 6; radius: 3; color: "#a08a5a" } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#3a3020"; font.family: b.face; font.pixelSize: 13 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#3a3020"; font.family: b.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 } } }
    }
    Rectangle { x: 20; y: 360; width: 230; height: 62; color: "#efe4c4"; rotation: -1; border.color: "#b4a47c"
        Text { x: 10; y: 6; text: Qt.formatDate(b.now, "dddd, d MMMM"); color: "#3a3020"; font.family: b.face; font.pixelSize: 16 }
        Text { x: 10; y: 34; text: "load " + String(b.d.load || "0").split(" ")[0] + "  ·  waiting " + P.uptime(b.d.uptime); color: "#6e6046"; font.family: b.face; font.pixelSize: 13 } }
    Canvas { anchors.fill: parent; visible: b.motion; property real tt: b.t; onTtChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "rgba(240,230,200,0.5)"; for (var i = 0; i < 24; i++) g.fillRect((i * 67 + Math.sin(tt * 0.3 + i) * 20) % width, (i * 41 + tt * 4) % height, 1.4, 1.4) } }
    Timer { interval: 90; running: b.motion; repeat: true; onTriggered: b.t += 0.09 }
}
