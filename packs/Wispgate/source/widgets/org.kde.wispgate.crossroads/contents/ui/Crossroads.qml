import QtQuick
import "../code/parse.js" as P

// A crossroads at dusk on the edge of town: a weathered shrine gate stands open onto a swirling teal other-world, a street
// lamp buzzes, and a vending machine glows by the kerb. Four spirit wisps float in front of the gate, rising higher and
// burning bigger and brighter with their readings — processor, memory, graphics load and video memory used / total (disk and
// swap without a graphics card) — bobbing and trailing while idle. The time glows on the vending machine's display.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2f4f0"
    property color muted: "#78a0a0"
    property color accent: "#78f0e6"
    property color link; property color neutral; property color negative; property color positive
    property string face: "New Rocker"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var wisps: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = w.t
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#1a2a48"); sky.addColorStop(0.55, "#d46a3a"); sky.addColorStop(1, "#3a2a2a"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#14141a"; for (var b = 0; b < 7; b++) g.fillRect(b * 70 - 10, 200 - (b * 37 % 60), 56, 120)
            g.fillStyle = "#2a2a30"; g.fillRect(0, 320, W, H - 320); g.fillStyle = "#4a4a50"; g.fillRect(0, 316, W, 6)
            g.strokeStyle = "rgba(240,240,200,0.6)"; g.lineWidth = 3; g.setLineDash([18, 14]); g.beginPath(); g.moveTo(0, 380); g.lineTo(W, 380); g.stroke(); g.setLineDash([])
            var px = 230, py = 280
            g.save(); g.beginPath(); g.rect(px - 90, py - 190, 180, 194); g.clip()
            for (var s = 0; s < 6; s++) { var rr = 30 + s * 26, rot = t * (0.3 + s * 0.05) * (s % 2 ? 1 : -1)
                g.strokeStyle = "rgba(" + (60 + s * 10) + "," + (200 - s * 10) + "," + (200 - s * 6) + ",0.55)"; g.lineWidth = 10; g.beginPath(); g.arc(px, py - 90, rr, rot, rot + Math.PI * 1.3); g.stroke() }
            g.restore()
            g.fillStyle = "#8a2a24"; g.fillRect(px - 92, py - 190, 14, 200); g.fillRect(px + 78, py - 190, 14, 200)
            g.fillRect(px - 120, py - 200, 240, 14); g.fillRect(px - 104, py - 172, 208, 9)
            g.fillStyle = "#1a1416"; g.fillRect(px - 126, py - 208, 252, 9)
            g.fillStyle = "#3a3a40"; g.fillRect(40, 140, 5, 180); g.fillRect(40, 140, 30, 4)
            var fl = w.motion && Math.sin(t * 13) > 0.85 ? 0.4 : 1
            var lg = g.createRadialGradient(66, 150, 2, 66, 180, 90); lg.addColorStop(0, "rgba(255,240,180," + (0.6 * fl).toFixed(2) + ")"); lg.addColorStop(1, "rgba(255,240,180,0)"); g.fillStyle = lg; g.fillRect(0, 100, 180, 240)
        }
    }
    Repeater { model: w.wisps
        Item { id: wi; property real pf: modelData.f
            x: 150 + index * 54 - 26; y: 250 - pf * 1.4 + (w.motion ? Math.sin(w.t * 1.5 + index * 1.7) * 6 : 0); width: 52; height: 90
            Canvas { width: 52; height: 60; property real sz: 0.5 + wi.pf / 200; property real ph: w.t; onPhChanged: requestPaint()
                onPaint: { var g = getContext("2d"); g.reset(); var cx = 26, cy = 40, r = 14 * sz
                    var gl = g.createRadialGradient(cx, cy, 1, cx, cy, r * 2); gl.addColorStop(0, "rgba(160,255,245,0.55)"); gl.addColorStop(1, "rgba(120,240,230,0)"); g.fillStyle = gl; g.fillRect(0, 0, 52, 60)
                    g.fillStyle = wi.pf > 85 ? "#fa6e28" : "#78f0e6"; g.beginPath(); g.moveTo(cx - r, cy); g.quadraticCurveTo(cx - r, cy + r, cx, cy + r); g.quadraticCurveTo(cx + r, cy + r, cx + r, cy)
                    g.quadraticCurveTo(cx + r * 0.6, cy - r * 1.1, cx + Math.sin(ph * 3) * r * 0.6, cy - r * 2.4); g.quadraticCurveTo(cx - r * 0.6, cy - r * 1.1, cx - r, cy); g.fill()
                    g.fillStyle = "#ffffff"; g.beginPath(); g.arc(cx - r * 0.2, cy + r * 0.2, r * 0.35, 0, Math.PI * 2); g.fill() } }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 60; text: modelData.n; color: "#e2f4f0"; font.family: w.face; font.pixelSize: 12 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 74; text: modelData.s; color: "#ffffff"; font.family: w.face; font.pixelSize: modelData.s.length > 6 ? 10 : 13 } } }
    Rectangle {   // vending machine
        x: 364; y: 170; width: 84; height: 150; radius: 4; color: "#d8dce4"; border.color: "#5a6070"; border.width: 2
        Rectangle { x: 6; y: 8; width: 72; height: 40; color: "#0a1a1c"
            Text { anchors.centerIn: parent; text: Qt.formatTime(w.now, "HH:mm"); color: "#78f0e6"; font.family: w.face; font.pixelSize: 26 } }
        Grid { x: 8; y: 54; columns: 3; spacing: 4
            Repeater { model: 6; Rectangle { width: 20; height: 26; radius: 3; color: ["#e04a3a", "#3a8ae0", "#e0b43a", "#4ab46a", "#e07a3a", "#9a5ae0"][index] } } }
        Text { x: 6; y: 118; text: Qt.formatDate(w.now, "ddd d MMM"); color: "#1a2030"; font.family: w.face; font.pixelSize: 11 }
        Text { x: 6; y: 132; text: "up " + P.uptime(w.d.uptime); color: "#4a5060"; font.family: w.face; font.pixelSize: 10 } }
    Text { x: 16; y: 12; text: Qt.formatTime(w.now, "h:mm"); color: "#e2f4f0"; font.family: w.face; font.pixelSize: 52; style: Text.Outline; styleColor: "#0a1a1c" }
    Text { x: 18; y: 74; text: "load " + String(w.d.load || "0").split(" ")[0]; color: "#e2f4f0"; font.family: w.face; font.pixelSize: 15; style: Text.Outline; styleColor: "#0a1a1c" }
    Timer { interval: 60; running: w.motion; repeat: true; onTriggered: w.t += 0.06 }
}
