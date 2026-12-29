import QtQuick
import "../code/parse.js" as P

// A grainy black-and-white party at dusk: string lights sway over a crowd in silhouette with raised arms, confetti drifts
// while idle and film grain crawls. Four records spin on a row of turntables — processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card) — faster the higher the reading, each reading printed on its
// label. The time and date are set big in white condensed type with load and uptime.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ececE8"
    property color muted: "#8c8c88"
    property color accent: "#dcdcd8"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Onest"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var recs: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = c.t
            var gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, "#5a5a58"); gr.addColorStop(1, "#1c1c1c"); g.fillStyle = gr; g.fillRect(0, 0, W, H)
            g.strokeStyle = "#b4b4b0"; g.lineWidth = 1; g.beginPath(); g.moveTo(0, 40); g.quadraticCurveTo(W / 2, 90 + Math.sin(t) * 4, W, 40); g.stroke()
            for (var l = 0; l < 14; l++) { var lx = l * W / 13, ly = 40 + 50 * Math.sin(Math.PI * l / 13) + Math.sin(t) * 4 * Math.sin(Math.PI * l / 13); g.fillStyle = "rgba(255,255,250," + (0.6 + 0.4 * Math.sin(t * 3 + l)).toFixed(2) + ")"; g.beginPath(); g.arc(lx, ly + 4, 3, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#0c0c0c"
            for (var p = 0; p < 22; p++) { var px = p * 22 - 6, ph = 150 + (p * 37) % 30, arm = Math.sin(t * 2 + p) * 6
                g.beginPath(); g.arc(px, ph, 10, 0, Math.PI * 2); g.fill(); g.fillRect(px - 12, ph + 8, 24, 80)
                if (p % 3 === 0) { g.lineWidth = 5; g.strokeStyle = "#0c0c0c"; g.beginPath(); g.moveTo(px + 8, ph + 12); g.lineTo(px + 18 + arm, ph - 26); g.stroke() } }
            g.fillStyle = "rgba(240,240,236,0.7)"; for (var cf = 0; cf < 30; cf++) g.fillRect((cf * 61 + Math.sin(t + cf) * 20) % W, (t * 30 + cf * 47) % 240, 3, 2)
            g.fillStyle = "#141414"; g.fillRect(0, 250, W, H - 250)
            for (var gn = 0; gn < 300; gn++) { g.fillStyle = gn % 2 ? "rgba(255,255,255,0.05)" : "rgba(0,0,0,0.15)"; g.fillRect(Math.random() * W, Math.random() * H, 1.4, 1.4) }
        }
    }
    Text { x: 18; y: 176; text: Qt.formatTime(c.now, "HH:mm"); color: "#f6f6f2"; font.family: c.face; font.weight: Font.Black; font.pixelSize: 72; style: Text.Outline; styleColor: "#0c0c0c" }
    Text { x: 230; y: 196; text: Qt.formatDate(c.now, "dddd d MMMM").toUpperCase(); color: "#f6f6f2"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 14; style: Text.Outline; styleColor: "#0c0c0c" }
    Text { x: 230; y: 218; text: "LOAD " + String(c.d.load || "0").split(" ")[0] + "  ·  UP " + P.uptime(c.d.uptime).toUpperCase(); color: "#c8c8c4"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 12; style: Text.Outline; styleColor: "#0c0c0c" }
    Row { x: 14; y: 270; spacing: 12
        Repeater { model: c.recs
            Item { width: 100; height: 150
                Rectangle { width: 100; height: 100; radius: 4; color: "#2a2a2a"; border.color: "#3a3a3a" }
                Rectangle { x: 6; y: 6; width: 88; height: 88; radius: 44; color: "#0c0c0c"; rotation: c.motion ? c.t * (30 + 3 * modelData.f) : 0
                    Repeater { model: 4; Rectangle { anchors.centerIn: parent; width: 76 - index * 12; height: width; radius: width / 2; color: "transparent"; border.color: "#2a2a2a" } }
                    Rectangle { anchors.centerIn: parent; width: 34; height: 34; radius: 17; color: "#e6e6e2"
                        Rectangle { x: 6; y: 15; width: 22; height: 2; color: "#8c8c88" } }
                    Rectangle { anchors.centerIn: parent; width: 4; height: 4; radius: 2; color: "#0c0c0c" } }
                Rectangle { x: 82; y: 10; width: 4; height: 44; color: "#b4b4b0"; rotation: 18; transformOrigin: Item.Top }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 106; text: modelData.n; color: "#8c8c88"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 12; font.letterSpacing: 2 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 124; text: modelData.s; color: "#f6f6f2"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 14 : 18 } } } }
    Timer { interval: 70; running: c.motion; repeat: true; onTriggered: c.t += 0.07 }
}
