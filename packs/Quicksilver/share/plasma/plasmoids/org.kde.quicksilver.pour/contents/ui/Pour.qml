import QtQuick
import "../code/parse.js" as P

// A pool of liquid chrome that ripples while idle, reflecting a sky gradient; beads of metal rise out of it and drop back,
// more of them as the processor works. Over everything a red machine-vision overlay: the time in a target box, scan lines
// sweeping, and a readout of processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card) as bracketed bars, plus load and uptime.
Item {
    id: q
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#161c26"
    property color muted: "#606a7a"
    property color accent: "#506482"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Goldman"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: q.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DSK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: pool.requestPaint()

    Rectangle { anchors.fill: parent; radius: 6; gradient: Gradient { GradientStop { position: 0; color: "#1a1e26" } GradientStop { position: 1; color: "#3a4252" } } }
    Canvas {
        id: pool; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = q.t, top = 250
            for (var y = top; y < H; y += 3) { var k = (y - top) / (H - top)
                var off = Math.sin(y * 0.12 + t * 2) * 6 * (1 - k * 0.5)
                var c = Math.round(120 + 110 * Math.abs(Math.sin(y * 0.05 + t * 0.8 + off * 0.05)))
                g.fillStyle = "rgb(" + (c - 10) + "," + c + "," + Math.min(255, c + 14) + ")"; g.fillRect(off, y, W, 3) }
            var n = 3 + Math.round(q.v(q.d.cpu) / 15)
            for (var i = 0; i < n; i++) { var ph = (t * 0.25 + i * 0.29) % 1, bx = 40 + ((i * 113) % (W - 80)), by = top - Math.sin(ph * Math.PI) * (40 + (i % 3) * 30), r = 6 + (i % 3) * 3
                var gr = g.createRadialGradient(bx - r * 0.3, by - r * 0.3, 1, bx, by, r); gr.addColorStop(0, "#ffffff"); gr.addColorStop(0.5, "#b8c2d0"); gr.addColorStop(1, "#56627a")
                g.fillStyle = gr; g.beginPath(); g.ellipse(bx - r, by - r * (1 + ph * 0.3), r * 2, r * 2 * (1 + ph * 0.3)); g.fill() }
        }
    }
    Item {   // machine-vision overlay
        anchors.fill: parent
        Rectangle { anchors.fill: parent; radius: 6; color: "#e61e1e"; opacity: 0.08 }
        Rectangle { y: q.motion ? (q.t * 60) % q.height : 120; width: parent.width; height: 2; color: "#ff4a3a"; opacity: 0.35 }
        Item { x: 20; y: 18; width: 214; height: 86
            Repeater { model: 4; Rectangle { x: index % 2 ? 198 : 0; y: index < 2 ? 0 : 70; width: 16; height: 16; color: "transparent"; border.color: "#ff3a2a"; border.width: 2 } }
            Text { x: 14; y: 6; text: Qt.formatTime(q.now, "HH:mm"); color: "#ff4a3a"; font.family: q.face; font.weight: Font.Bold; font.pixelSize: 56 } }
        Column { x: 256; y: 22; spacing: 2
            Text { text: Qt.formatDate(q.now, "yyyy.MM.dd"); color: "#ff6a5a"; font.family: q.face; font.pixelSize: 16 }
            Text { text: Qt.formatDate(q.now, "dddd").toUpperCase(); color: "#ff6a5a"; font.family: q.face; font.pixelSize: 14 }
            Text { text: "LOAD " + String(q.d.load || "0").split(" ")[0]; color: "#ff8a7a"; font.family: q.face; font.pixelSize: 13 }
            Text { text: "ACTIVE " + P.uptime(q.d.uptime).toUpperCase(); color: "#ff8a7a"; font.family: q.face; font.pixelSize: 13 } }
        Column { x: 22; y: 128; spacing: 6
            Repeater { model: q.rows
                Row { spacing: 8
                    Text { text: modelData.n; color: "#ff5a4a"; font.family: q.face; font.weight: Font.Bold; font.pixelSize: 15; width: 40 }
                    Text { text: "["; color: "#ff5a4a"; font.family: q.face; font.pixelSize: 15 }
                    Rectangle { width: 200; height: 12; y: 4; color: "transparent"
                        Rectangle { width: parent.width * modelData.f / 100; height: 12; color: "#ff3a2a"; opacity: 0.85
                            Behavior on width { enabled: q.motion; NumberAnimation { duration: 500 } } } }
                    Text { text: "]"; color: "#ff5a4a"; font.family: q.face; font.pixelSize: 15 }
                    Text { text: modelData.s; color: "#ff8a7a"; font.family: q.face; font.pixelSize: 13; y: 1 } } }
        }
    }
    Timer { interval: 60; running: q.motion; repeat: true; onTriggered: q.t += 0.06 }
}
