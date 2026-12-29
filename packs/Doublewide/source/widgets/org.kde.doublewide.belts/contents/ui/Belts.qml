import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Out back by the trailers. Mustard siding behind a white polka-dot card with the time in loopy script, and a row of
// brown studded belts, one per reading (processor, memory, graphics load, video memory used / total): the strap is
// dyed in one of the three hair colours up to a big square buckle that slides along as the reading climbs.
Item {
    id: b
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#241c18"
    property color muted: "#786c60"
    property color accent: "#c82e24"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Pacifico"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 340
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: yard.requestPaint()
    // idle: a glint runs across the buckles now and then
    property real shine: 0
    SequentialAnimation {
        id: shineA
        NumberAnimation { target: b; property: "shine"; from: 0; to: 1; duration: 900; easing.type: Easing.InOutSine }
    }
    Timer { interval: 8000; running: b.motion; repeat: true; onTriggered: shineA.restart() }
    onShineChanged: yard.requestPaint()
    readonly property var belts: [
        { n: "cpu", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#f0d040" },
        { n: "memory", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#e2552a" }
    ].concat(P.hasGpu(d) ? [
        { n: "graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#2e5ee0" },
        { n: "video memory", s: P.vram(d), f: v(P.vramPct(d)), c: "#b7d0ec" }] : [])

    Canvas {
        id: yard; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#e8c24a"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#c49c2c"; for (var y = 10; y < H; y += 14) g.fillRect(0, y, W, 1.5)
            g.fillStyle = "#3c8a3a"; g.fillRect(0, H - 12, W, 12)
            // polka-dot card
            g.fillStyle = "#fffcf6"; g.fillRect(16, 14, W - 32, 100); g.strokeStyle = "#1c1612"; g.lineWidth = 2.5; g.strokeRect(16, 14, W - 32, 100)
            g.fillStyle = "#d8392c"
            for (var r = 0; r < 4; r++) for (var c = 0; c < 6; c++) {
                var dx = W - 32 - 150 + c * 26 + (r % 2) * 13, dy = 26 + r * 24
                if (dx < W - 24) { g.beginPath(); g.arc(dx, dy, 5, 0, 2 * Math.PI); g.fill() }
            }
            // belts
            var n = b.belts.length, x0 = 24, x1 = W - 24, bw = x1 - x0
            for (var i = 0; i < n; i++) {
                var by = 150 + i * 44, f = b.belts[i].f, bx = x0 + 6 + (bw - 34) * f / 100
                g.fillStyle = "#704828"; g.fillRect(x0, by, bw, 16)
                g.fillStyle = b.belts[i].c; g.fillRect(x0, by, bx - x0, 16)
                g.fillStyle = "#aa784c"; g.fillRect(x0, by + 3, bw, 1.2); g.fillRect(x0, by + 12, bw, 1.2)
                g.fillStyle = "#1c1612"; for (var h = bx + 30; h < x1 - 6; h += 16) { g.beginPath(); g.arc(h, by + 8, 2.4, 0, 2 * Math.PI); g.fill() }
                g.strokeStyle = "#1c1612"; g.lineWidth = 2; g.strokeRect(x0, by, bw, 16)
                g.fillStyle = "#d6d6cc"; g.fillRect(bx, by - 5, 26, 26); g.fillStyle = b.belts[i].c; g.fillRect(bx + 6, by + 1, 14, 14)
                if (b.shine > 0 && b.shine < 1) { g.save(); g.beginPath(); g.rect(bx, by - 5, 26, 26); g.clip(); g.fillStyle = "rgba(255,255,255,0.75)"; g.beginPath(); var sx = bx - 10 + 46 * b.shine; g.moveTo(sx, by - 5); g.lineTo(sx + 6, by - 5); g.lineTo(sx - 6, by + 21); g.lineTo(sx - 12, by + 21); g.closePath(); g.fill(); g.restore() }
                g.fillStyle = "#d6d6cc"; g.fillRect(bx + 3, by + 7, 20, 2.5)
                g.strokeRect(bx, by - 5, 26, 26); g.strokeRect(bx + 6, by + 1, 14, 14)
            }
        }
    }
    Text { x: 30; y: 4; text: Qt.formatTime(b.now, "h:mm"); color: "#1c1612"; font.family: b.face; font.pixelSize: 54 }
    Text { x: 32; y: 82; text: Qt.formatDate(b.now, "dddd, d MMMM"); color: "#c82e24"; font.family: b.face; font.pixelSize: 15 }
    Repeater {
        model: b.belts
        Text { x: 26; y: 124 + index * 44; text: modelData.n + "  ·  " + modelData.s; color: "#1c1612"; font.family: b.face; font.pixelSize: 15 }
    }
}
