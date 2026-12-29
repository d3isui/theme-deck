import QtQuick
import "../code/parse.js" as P

// A field desk, told quietly: a folded map with a dashed route walking inland — the marker moves along it as the day goes —
// a brass compass whose needle settles slowly while idle, and a typed card with the time and date. A row of canvas-strapped
// gauges gives processor, memory, graphics load and video memory used / total (disk and swap without a graphics card),
// plus load and how long the machine has been on duty.
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#24261e"
    property color muted: "#6e6e60"
    property color accent: "#5a6442"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Barlow Condensed"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var gauges: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real dayf: (now.getHours() * 60 + now.getMinutes()) / 1440

    Rectangle { anchors.fill: parent; color: "#5a5c48"; radius: 3 }
    Canvas {   // the map
        x: 14; y: 14; width: 290; height: 210
        property real df: f.dayf; onDfChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#ddd6bc"; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(0,0,0,0.06)"; g.fillRect(W / 3, 0, 1.5, H); g.fillRect(2 * W / 3, 0, 1.5, H); g.fillRect(0, H / 2, W, 1.5)
            g.fillStyle = "#b4c0c6"; g.beginPath(); g.moveTo(0, 0); g.lineTo(60, 0); g.quadraticCurveTo(40, 100, 70, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.strokeStyle = "rgba(90,100,60,0.5)"; g.lineWidth = 1
            for (var i = 0; i < 9; i++) { g.beginPath(); g.moveTo(90 + i * 22, 10 + (i % 3) * 30); g.lineTo(80 + i * 22, H - 10); g.stroke() }
            g.fillStyle = "rgba(90,100,60,0.35)"; for (var o = 0; o < 14; o++) { g.beginPath(); g.arc(120 + (o * 37) % 150, 30 + (o * 53) % 150, 5, 0, Math.PI * 2); g.fill() }
            var pts = [[64, 160], [110, 140], [140, 100], [190, 110], [220, 70], [268, 40]]
            g.strokeStyle = "#5a2e20"; g.lineWidth = 2; g.setLineDash([6, 5]); g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (var p = 1; p < pts.length; p++) g.lineTo(pts[p][0], pts[p][1]); g.stroke(); g.setLineDash([])
            var seg = df * (pts.length - 1), si = Math.min(pts.length - 2, Math.floor(seg)), u = seg - si
            var mx = pts[si][0] + (pts[si + 1][0] - pts[si][0]) * u, my = pts[si][1] + (pts[si + 1][1] - pts[si][1]) * u
            g.fillStyle = "#5a2e20"; g.beginPath(); g.arc(mx, my, 5, 0, Math.PI * 2); g.fill()
            g.strokeStyle = "#5a2e20"; g.lineWidth = 1.4; g.beginPath(); g.arc(268, 40, 8, 0, Math.PI * 2); g.stroke()
        }
    }
    Item {   // compass
        x: 318; y: 20; width: 128; height: 128
        Rectangle { anchors.fill: parent; radius: 64; color: "#aa8c50"; border.color: "#6e5628"; border.width: 2 }
        Rectangle { anchors.fill: parent; anchors.margins: 9; radius: 55; color: "#efe8d4" }
        Repeater { model: 4; Text { property real a: index * Math.PI / 2; x: 64 + Math.sin(a) * 42 - 5; y: 64 - Math.cos(a) * 42 - 10; text: "NESW"[index]; color: "#3a3c30"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 15 } }
        Rectangle { x: 62; y: 24; width: 4; height: 40; color: "#8a2a1c"; transformOrigin: Item.Bottom; rotation: f.motion ? 34 + Math.sin(f.t * 0.7) * 6 * Math.exp(-((f.t % 20) / 6)) : 34
            Rectangle { y: 40; width: 4; height: 40; color: "#3a3c30" } }
        Rectangle { x: 58; y: 58; width: 12; height: 12; radius: 6; color: "#6e5628" }
    }
    Rectangle {   // typed card
        x: 318; y: 158; width: 128; height: 66; color: "#efe8d4"; rotation: 2
        Text { x: 10; y: 0; text: Qt.formatTime(f.now, "HHmm"); color: "#24261e"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 40 }
        Text { x: 10; y: 44; text: Qt.formatDate(f.now, "d MMM yyyy").toUpperCase(); color: "#6e6e60"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 13 }
    }
    Row {
        x: 14; y: 240; spacing: 10
        Repeater { model: f.gauges
            Rectangle { width: 101; height: 150; radius: 4; color: "#3c3e30"; border.color: "#22241a"
                Rectangle { x: 8; y: 10; width: 85; height: 85; radius: 42; color: "#d8d2b8"; border.color: "#8a8460"; border.width: 2
                    Repeater { model: 11; Rectangle { x: 41.5; y: 4; width: 2; height: 7; color: "#3a3c30"; transformOrigin: Item.Bottom; transform: Rotation { origin.x: 1; origin.y: 38.5; angle: -120 + index * 24 } } }
                    Rectangle { x: 41; y: 10; width: 3; height: 33; color: modelData.f > 85 ? "#8a2a1c" : "#24261e"; antialiasing: true
                        transform: Rotation { origin.x: 1.5; origin.y: 32.5; angle: -120 + 240 * modelData.f / 100; Behavior on angle { enabled: f.motion; NumberAnimation { duration: 700 } } } }
                    Rectangle { x: 37; y: 37; width: 11; height: 11; radius: 5.5; color: "#3a3c30" } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 100; text: modelData.n; color: "#c8c4a8"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 14; font.letterSpacing: 2 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 120; text: modelData.s; color: "#efe8d4"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 8 ? 13 : 18 } } }
    }
    Text { x: 16; y: 404; text: "LOAD " + String(f.d.load || "0").split(" ")[0] + "    ON DUTY " + P.uptime(f.d.uptime).toUpperCase(); color: "#d8d2b8"; font.family: f.face; font.weight: Font.Bold; font.pixelSize: 15; font.letterSpacing: 2 }
    Timer { interval: 100; running: f.motion; repeat: true; onTriggered: f.t += 0.1 }
}
