import QtQuick
import "../code/parse.js" as P

// A contact sheet drying under a red safelight. Four frames show the same sunny hillside of stacked painted houses, each
// frame developed as far as its reading — processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card) — so a busy meter comes up darker and richer. The safelight pulses faintly while idle and a drip
// falls from the corner of the sheet. The time, date, load and uptime are written on the sheet's margin in grease pencil.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#341e0e"
    property color muted: "#8c643c"
    property color accent: "#ce6032"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Chivo"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var frames: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]

    Rectangle { anchors.fill: parent; color: "#1a0604"; radius: 4 }
    Rectangle { anchors.fill: parent; radius: 4; color: "#c81e18"; opacity: c.motion ? 0.16 + 0.04 * Math.sin(c.t * 1.3) : 0.18 }
    Rectangle {   // the sheet
        x: 22; y: 18; width: parent.width - 44; height: 360; color: "#f4ece0"; rotation: -0.8
        Text { x: 14; y: 4; text: Qt.formatTime(c.now, "HH:mm"); color: "#c81e18"; font.family: c.face; font.weight: Font.Black; font.pixelSize: 50 }
        Text { x: 170; y: 14; text: Qt.formatDate(c.now, "ddd d MMM").toUpperCase(); color: "#c81e18"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 16; rotation: -3 }
        Text { x: 170; y: 36; text: "LOAD " + String(c.d.load || "0").split(" ")[0] + " · ROLL " + P.uptime(c.d.uptime).toUpperCase(); color: "#8c2a1c"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 12 }
        Grid { x: 14; y: 72; columns: 2; spacing: 12
            Repeater { model: c.frames
                Column { spacing: 3
                    Rectangle { width: 176; height: 102; color: "#141210"
                        Canvas { anchors.fill: parent; anchors.margins: 6; property real f: modelData.f; onFChanged: requestPaint()
                            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height, k = 0.35 + 0.65 * f / 100
                                g.fillStyle = "rgb(" + Math.round(255 - 40 * k) + "," + Math.round(240 - 80 * k) + "," + Math.round(200 - 140 * k) + ")"; g.fillRect(0, 0, W, H)
                                var cols = ["206,96,50", "40,170,170", "236,120,150", "150,190,60", "246,196,60"]
                                for (var r = 0; r < 4; r++) for (var i = 0; i < 9; i++) { var hw = 16 + (i * 7 + r * 3) % 10, hh = 12 + (i * 5 + r) % 8
                                    var hx = i * 19 - (r % 2) * 8, hy = H - 18 - r * 20 - Math.max(0, 40 - Math.abs(i - 4) * 12) * 0.5
                                    g.fillStyle = "rgba(" + cols[(i + r) % 5] + "," + k.toFixed(2) + ")"; g.fillRect(hx, hy, hw, hh)
                                    g.fillStyle = "rgba(30,20,10," + (k * 0.8).toFixed(2) + ")"; g.fillRect(hx + hw / 2 - 2, hy + 3, 4, 4) } } } }
                    Row { spacing: 8
                        Text { text: modelData.n; color: "#ce6032"; font.family: c.face; font.weight: Font.Black; font.pixelSize: 14 }
                        Text { text: modelData.s; color: "#341e0e"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 14 } } } }
        }
        Repeater { model: 22; Rectangle { x: 4 + index * 18.6; y: parent.height - 10; width: 10; height: 6; radius: 1; color: "#d8ccbc" } }
    }
    Rectangle { x: parent.width - 34; y: 376 + (c.motion ? (c.t * 30) % 60 : 0); width: 4; height: 7; radius: 2; color: "#c8b8a0"; opacity: c.motion ? 1 - ((c.t * 30) % 60) / 60 : 0 }
    Rectangle { x: 0; y: 410; width: parent.width; height: 30; color: "#2a0c08" }
    Timer { interval: 70; running: c.motion; repeat: true; onTriggered: c.t += 0.07 }
}
