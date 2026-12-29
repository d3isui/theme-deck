import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A command-centre readout. Corner brackets frame the screen; a cluster of hexagon gauges fills from the bottom for
// each reading; a trace scrolls the processor's recent history; and a hazard banner flashes when anything passes 85%.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#fae2d2"
    property color muted: "#be8268"
    property color accent: "#f0602c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Share Tech Mono"
    property date now: new Date()
    readonly property color hud: "#f0602c"
    implicitWidth: 440
    implicitHeight: col.implicitHeight + 16
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: { h.now = new Date(); h.tick = !h.tick } }
    property bool tick: true   // idle: the colon blinks with the seconds (monospaced, so nothing shifts)
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    property var hist: []
    property int lastSeq: -1
    onDChanged: {
        if (d.cpu === undefined) return
        if (d.seq !== lastSeq) { lastSeq = d.seq === undefined ? -1 : d.seq; var a = hist.slice(-47); a.push(v((d.raw || d).cpu)); hist = a }   // one point per real sample
        trace.requestPaint(); hexes.requestPaint()
    }
    readonly property var cells: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#f0602c" },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#8c50c4" }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#74e246" },
        { n: "VRAM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#74e246" }] : [])
    readonly property bool crit: cells.some(function (c) { return c.f > 85 })

    Repeater {   // corner brackets
        model: [[0, 0, 1, 1], [1, 0, -1, 1], [0, 1, 1, -1], [1, 1, -1, -1]]
        Canvas { width: 22; height: 22; x: modelData[0] ? h.width - 22 : 0; y: modelData[1] ? h.height - 22 : 0
            property var m: modelData
            onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#f0602c"; var ox = m[2] > 0 ? 0 : 22, oy = m[3] > 0 ? 0 : 22
                g.fillRect(Math.min(ox, ox + m[2] * 18), Math.min(oy, oy + m[3] * 2.5), 18, 2.5); g.fillRect(Math.min(ox, ox + m[2] * 2.5), Math.min(oy, oy + m[3] * 18), 2.5, 18) } }
    }
    ColumnLayout {
        id: col
        x: 14; y: 8; width: parent.width - 28; spacing: 8
        RowLayout {
            Layout.fillWidth: true
            Column {
                Text { text: "SYS TIME"; color: h.muted; font.family: h.face; font.pixelSize: 12 }
                Text { text: Qt.formatTime(h.now, h.tick || !h.motion ? "hh:mm" : "hh mm"); color: h.hud; font.family: h.face; font.pixelSize: 56 }
                Text { text: Qt.formatDate(h.now, "yyyy.MM.dd  ddd").toUpperCase(); color: h.text; font.family: h.face; font.pixelSize: 13 }
            }
            Item { Layout.fillWidth: true }
            Canvas {
                id: hexes; width: 214; height: 150; Layout.preferredWidth: 214; Layout.preferredHeight: 150; Layout.minimumWidth: 214
                onPaint: {
                    var g = getContext("2d"); g.reset(); var R = 34, pos = [[52, 40], [134, 40], [93, 104], [175, 104]]
                    for (var i = 0; i < h.cells.length; i++) {
                        var cx = pos[i][0], cy = pos[i][1], c = h.cells[i]
                        function hp() { g.beginPath(); for (var k = 0; k < 6; k++) { var a = k * Math.PI / 3; g.lineTo(cx + R * Math.cos(a), cy + R * Math.sin(a)) } g.closePath() }
                        g.save(); hp(); g.clip(); g.fillStyle = c.c; g.globalAlpha = 0.55; var top = cy + R - 2 * R * c.f / 100; g.fillRect(cx - R, top, 2 * R, cy + R - top); g.restore()
                        g.strokeStyle = c.c; g.lineWidth = 1.6; hp(); g.stroke()
                        g.fillStyle = "#fae2d2"; g.textAlign = "center"; g.font = "11px '" + h.face + "'"; g.fillText(c.n, cx, cy - 8)
                        g.font = (c.s.length > 5 ? "10px '" : "15px '") + h.face + "'"; g.fillText(c.s, cx, cy + 10)
                    }
                }
            }
        }
        Canvas {
            id: trace; Layout.fillWidth: true; height: 50
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                g.strokeStyle = "rgba(240,96,44,0.25)"; g.lineWidth = 1
                for (var x = 0; x < W; x += 20) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke() }
                g.strokeRect(0.5, 0.5, W - 1, H - 1)
                var a = h.hist; if (a.length < 2) return
                g.strokeStyle = "#74e246"; g.lineWidth = 1.8; g.beginPath()
                for (var i = 0; i < a.length; i++) { var px = W - (a.length - 1 - i) * W / 47, py = H - 3 - a[i] / 100 * (H - 6); if (i) g.lineTo(px, py); else g.moveTo(px, py) }
                g.stroke()
            }
        }
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 26; color: h.crit ? "#e22828" : "transparent"; border.color: h.crit ? "#e22828" : "#963822"; border.width: 1
            SequentialAnimation on opacity { running: h.crit && h.visible && h.motion; loops: Animation.Infinite; NumberAnimation { to: 0.35; duration: 500 } NumberAnimation { to: 1; duration: 500 } }
            Text { anchors.centerIn: parent; text: h.crit ? "⚠  LOAD CRITICAL  ⚠" : "ALL SYSTEMS NOMINAL"; color: h.crit ? "#0a080a" : "#be8268"; font.family: h.face; font.pixelSize: 14 }
        }
    }
}
