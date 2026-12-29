import QtQuick
import "../code/parse.js" as P

// A detective's corkboard. Four evidence cards are pinned round a central case card — processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card) — each with a "certainty" bar that fills to its reading,
// all joined to the centre with red string that pulls taut as readings rise. A magnifying glass drifts slowly across the
// board while idle. The case card is typed with the time, the date, load and uptime.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1a223c"
    property color muted: "#6a6e7e"
    property color accent: "#d2282e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kode Mono"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cards: [ { n: "EXHIBIT A · CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", x: 16, y: 16, r: -4 },
                                   { n: "EXHIBIT B · MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0), x: 284, y: 22, r: 3 },
                                   gpu ? { n: "EXHIBIT C · GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", x: 20, y: 316, r: 2 } : { n: "EXHIBIT C · DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%", x: 20, y: 316, r: 2 },
                                   gpu ? { n: "EXHIBIT D · VRAM", f: v(P.vramPct(d)), s: P.vram(d), x: 284, y: 312, r: -3 } : { n: "EXHIBIT D · SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), x: 284, y: 312, r: -3 } ]
    onCardsChanged: board.requestPaint()

    Canvas {
        id: board; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#b8905e"; g.fillRect(0, 0, W, H)
            for (var k = 0; k < 900; k++) { g.fillStyle = k % 3 ? "rgba(120,84,46,0.35)" : "rgba(230,200,150,0.3)"; g.fillRect((k * 89) % W, (k * 47) % H, 2, 2) }
            g.strokeStyle = "#6a4a26"; g.lineWidth = 10; g.strokeRect(5, 5, W - 10, H - 10)
            for (var i = 0; i < 4; i++) { var cd = c.cards[i], sx = cd.x + 80, sy = cd.y + 14, ex = 230, ey = 220, sag = 30 * (1 - cd.f / 100)
                g.strokeStyle = "#d2282e"; g.lineWidth = 2; g.beginPath(); g.moveTo(sx, sy); g.quadraticCurveTo((sx + ex) / 2, (sy + ey) / 2 + sag, ex, ey); g.stroke() }
        }
    }
    Repeater { model: c.cards
        Rectangle { x: modelData.x; y: modelData.y; width: 160; height: 96; rotation: modelData.r; color: "#fbf6e8"; border.color: "#d8ceb4"
            Rectangle { x: 74; y: 8; width: 12; height: 12; radius: 6; color: "#1e3264"; Rectangle { x: 2; y: 2; width: 4; height: 4; radius: 2; color: "#ffffff"; opacity: 0.6 } }
            Text { x: 10; y: 24; text: modelData.n; color: "#1a223c"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 10 }
            Text { x: 10; y: 38; text: modelData.s; color: "#d2282e"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 10 ? 13 : 20 }
            Text { x: 10; y: 64; text: "certainty"; color: "#6a6e7e"; font.family: c.face; font.pixelSize: 9 }
            Rectangle { x: 10; y: 76; width: 140; height: 8; color: "#e8e0c8"; Rectangle { width: parent.width * Math.max(0.02, modelData.f / 100); height: 8; color: modelData.f > 85 ? "#d2282e" : "#1e3264" } } } }
    Rectangle { x: 150; y: 160; width: 160; height: 120; color: "#fffdf4"; border.color: "#d2282e"; border.width: 2; rotation: 1
        Rectangle { x: 74; y: -6; width: 12; height: 12; radius: 6; color: "#d2282e" }
        Text { x: 10; y: 8; text: "CASE OPENED"; color: "#6a6e7e"; font.family: c.face; font.pixelSize: 10; font.letterSpacing: 2 }
        Text { x: 8; y: 20; text: Qt.formatTime(c.now, "HH:mm"); color: "#1a223c"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 40 }
        Text { x: 10; y: 70; text: Qt.formatDate(c.now, "ddd dd.MM.yyyy").toUpperCase(); color: "#1a223c"; font.family: c.face; font.pixelSize: 11 }
        Text { x: 10; y: 88; text: "load " + String(c.d.load || "0").split(" ")[0] + "  up " + P.uptime(c.d.uptime); color: "#6a6e7e"; font.family: c.face; font.pixelSize: 10 } }
    Item {   // magnifying glass
        x: c.motion ? 200 + Math.sin(c.t * 0.3) * 150 : 330; y: c.motion ? 170 + Math.sin(c.t * 0.47) * 110 : 220; width: 90; height: 90; rotation: -30
        Rectangle { x: 41; y: 66; width: 10; height: 40; radius: 4; color: "#3a2a1c" }
        Rectangle { width: 70; height: 70; x: 11; radius: 35; color: "#88ffffff"; border.color: "#2a2a30"; border.width: 6 }
        Rectangle { x: 24; y: 12; width: 14; height: 8; radius: 4; color: "#ffffff"; opacity: 0.7; rotation: -30 } }
    Timer { interval: 70; running: c.motion; repeat: true; onTriggered: c.t += 0.07 }
}
