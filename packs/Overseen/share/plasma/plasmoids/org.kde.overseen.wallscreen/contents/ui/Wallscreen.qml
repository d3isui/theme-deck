import QtQuick
import "../code/parse.js" as P

// A screen set into a concrete wall that cannot be switched off. A huge grey eye fills its top half and slowly looks
// about the room while idle, blinking now and then; scan lines crawl over it. Below, a bulletin of production figures
// announces processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) as
// output against plan, every one triumphantly "ahead of target", with the time, the date, load and uptime as a decree.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dcdcd6"
    property color muted: "#828482"
    property color accent: "#c81e1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Pathway Gothic One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var figs: [ { n: "PROCESSOR OUTPUT", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEMORY ALLOCATION", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                  gpu ? { n: "GRAPHICS OUTPUT", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK ALLOCATION", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VIDEO MEMORY QUOTA", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP RESERVE", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real look: motion ? Math.sin(t * 0.35) * 26 + Math.sin(t * 0.13) * 10 : 0
    readonly property real lid: motion && (t % 7) < 0.25 ? 0.1 : 1
    onTChanged: eye.requestPaint()

    Rectangle { anchors.fill: parent; color: "#5a5c5c"; radius: 2 }
    Repeater { model: 12; Rectangle { y: index * 38; width: w.width; height: 1; color: "#4a4c4c" } }
    Rectangle {
        x: 18; y: 18; width: parent.width - 36; height: parent.height - 36; color: "#0e100f"; border.color: "#2a2c2c"; border.width: 6
        Canvas {
            id: eye; x: 6; y: 6; width: parent.width - 12; height: 170
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height, cx = W / 2, cy = 86, lx = w.look, l = w.lid
                g.fillStyle = "#1a1c1a"; g.fillRect(0, 0, W, H)
                g.save(); g.beginPath(); g.moveTo(cx - 150, cy); g.quadraticCurveTo(cx, cy - 110 * l, cx + 150, cy); g.quadraticCurveTo(cx, cy + 110 * l, cx - 150, cy); g.closePath(); g.clip()
                g.fillStyle = "#d8d8d0"; g.fillRect(0, 0, W, H)
                g.fillStyle = "#5a5e5a"; g.beginPath(); g.arc(cx + lx, cy, 46, 0, Math.PI * 2); g.fill()
                g.fillStyle = "#0c0c0c"; g.beginPath(); g.arc(cx + lx, cy, 20, 0, Math.PI * 2); g.fill()
                g.fillStyle = "rgba(255,255,255,0.7)"; g.beginPath(); g.arc(cx + lx - 12, cy - 14, 7, 0, Math.PI * 2); g.fill(); g.restore()
                g.strokeStyle = "#0c0c0c"; g.lineWidth = 4; g.beginPath(); g.moveTo(cx - 150, cy); g.quadraticCurveTo(cx, cy - 110 * l, cx + 150, cy); g.stroke()
                g.fillStyle = "rgba(0,0,0,0.25)"; for (var y = (w.t * 30) % 4; y < H; y += 4) g.fillRect(0, y, W, 1.4) }
        }
        Rectangle { x: 6; y: 176; width: parent.width - 12; height: 26; color: "#c81e1e"
            Text { anchors.centerIn: parent; text: Qt.formatTime(w.now, "HH:mm") + "  ·  " + Qt.formatDate(w.now, "dddd d MMMM yyyy").toUpperCase(); color: "#f4f0ea"; font.family: w.face; font.pixelSize: 19; font.letterSpacing: 2 } }
        Column { x: 18; y: 212; spacing: 6
            Repeater { model: w.figs
                Item { width: 376; height: 36
                    Text { text: modelData.n; color: "#b4b6b0"; font.family: w.face; font.pixelSize: 16; font.letterSpacing: 1 }
                    Text { anchors.right: parent.right; text: modelData.s; color: "#f0f0ea"; font.family: w.face; font.pixelSize: 18 }
                    Rectangle { y: 22; width: 376; height: 8; color: "#2a2c2a"
                        Rectangle { width: parent.width * modelData.f / 100; height: 8; color: modelData.f > 85 ? "#c81e1e" : "#a0a29a"; Behavior on width { enabled: w.motion; NumberAnimation { duration: 600 } } } }
                    Text { anchors.right: parent.right; y: 30; text: "AHEAD OF TARGET"; color: "#c81e1e"; font.family: w.face; font.pixelSize: 9; font.letterSpacing: 2 } } }
            Text { text: "LOAD " + String(w.d.load || "0").split(" ")[0] + "     CONTINUOUS SERVICE " + P.uptime(w.d.uptime).toUpperCase(); color: "#828482"; font.family: w.face; font.pixelSize: 14; font.letterSpacing: 2 }
        }
    }
    Timer { interval: 70; running: w.motion; repeat: true; onTriggered: w.t += 0.07 }
}
