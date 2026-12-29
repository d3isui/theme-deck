import QtQuick
import "../code/parse.js" as P

// A polished brass samovar on a lace-covered table by a frosted window onto a birch wood in the snow. Steam curls from its
// crown while idle. In front, four glasses of tea in silver holders — processor, memory, graphics load and video memory
// used / total (disk and swap without a graphics card) — are each poured as full as their readings. The time is engraved
// on the samovar's medallion, and the date, load and uptime on a calling card.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e222e"
    property color muted: "#686e7c"
    property color accent: "#966e28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Oranienbaum"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var glasses: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                     gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: steam.requestPaint()

    Rectangle { anchors.fill: parent; color: "#eae6dc"; radius: 4 }
    Canvas {   // window onto the birch wood
        x: 250; y: 14; width: 196; height: 190
        onPaint: { var g = getContext("2d"); var gr = g.createLinearGradient(0, 0, 0, height); gr.addColorStop(0, "#8ca4c0"); gr.addColorStop(1, "#e8eef4"); g.fillStyle = gr; g.fillRect(0, 0, width, height)
            for (var k = 0; k < 9; k++) { var x = 10 + k * 22; g.fillStyle = "#f0f0ea"; g.fillRect(x, 20 + (k % 3) * 10, 6, height); g.fillStyle = "#2a2a2a"; for (var m = 0; m < 6; m++) g.fillRect(x, 40 + m * 24 + (k * 7) % 12, 4 + (m % 2) * 2, 2) }
            g.fillStyle = "#f8fafc"; g.fillRect(0, height - 26, width, 26)
            g.strokeStyle = "#c8a050"; g.lineWidth = 6; g.strokeRect(0, 0, width, height); g.fillStyle = "#c8a050"; g.fillRect(width / 2 - 3, 0, 6, height) } }
    Canvas {   // samovar
        x: 20; y: 30; width: 220; height: 260
        onPaint: { var g = getContext("2d"); var gr = g.createLinearGradient(30, 0, 190, 0); gr.addColorStop(0, "#8a6424"); gr.addColorStop(0.35, "#f0cc78"); gr.addColorStop(0.6, "#c4964a"); gr.addColorStop(1, "#6e4c1c")
            g.fillStyle = gr; g.beginPath(); g.moveTo(80, 40); g.lineTo(140, 40); g.quadraticCurveTo(200, 70, 190, 150); g.quadraticCurveTo(180, 200, 140, 210); g.lineTo(80, 210); g.quadraticCurveTo(40, 200, 30, 150); g.quadraticCurveTo(20, 70, 80, 40); g.closePath(); g.fill()
            g.fillRect(96, 20, 28, 22); g.fillRect(86, 12, 48, 10); g.fillRect(90, 210, 40, 20); g.fillRect(60, 228, 100, 14)
            g.fillStyle = "#6e4c1c"; g.fillRect(186, 140, 34, 8); g.fillRect(212, 140, 8, 20)
            g.strokeStyle = "#6e4c1c"; g.lineWidth = 6; g.beginPath(); g.arc(24, 100, 16, Math.PI * 0.5, Math.PI * 1.5); g.stroke(); g.beginPath(); g.arc(196, 100, 16, -Math.PI * 0.5, Math.PI * 0.5); g.stroke() } }
    Rectangle {   // medallion
        x: 70; y: 110; width: 120; height: 76; radius: 38; color: "#f4ecd4"; border.color: "#8a6424"; border.width: 3
        Text { anchors.centerIn: parent; text: Qt.formatTime(s.now, "HH:mm"); color: "#2a1e0c"; font.family: s.face; font.pixelSize: 40 } }
    Canvas { id: steam; x: 80; y: -10; width: 100; height: 60; visible: s.motion
        onPaint: { var g = getContext("2d"); g.reset(); var t = s.t; for (var k = 0; k < 4; k++) { var ph = (t * 0.3 + k * 0.25) % 1; g.fillStyle = "rgba(255,255,255," + (0.6 * (1 - ph)).toFixed(2) + ")"; g.beginPath(); g.arc(50 + Math.sin(t + k) * 10, 50 - ph * 50, 6 + ph * 10, 0, Math.PI * 2); g.fill() } } }
    Rectangle { x: 0; y: 300; width: parent.width; height: 140; color: "#f6f4ee" }
    Repeater { model: 23; Rectangle { x: index * 20; y: 296; width: 14; height: 8; radius: 7; color: "#f6f4ee"; border.color: "#d8d2c4" } }
    Row {
        x: 20; y: 300; spacing: 16
        Repeater { model: s.glasses
            Column { spacing: 2; width: 66
                Item { width: 66; height: 84
                    Rectangle { x: 13; y: 6; width: 40; height: 60; color: "#e8eef2"; opacity: 0.7; border.color: "#b8c0c8" }
                    Rectangle { x: 14; y: 65 - 58 * modelData.f / 100; width: 38; height: 58 * modelData.f / 100; color: modelData.f > 85 ? "#8a2a14" : "#b8642a"; opacity: 0.85
                        Behavior on height { enabled: s.motion; NumberAnimation { duration: 700 } } }
                    Rectangle { x: 10; y: 40; width: 46; height: 34; color: "#c0c4c8"; border.color: "#8a9096" }
                    Repeater { model: 3; Rectangle { x: 14 + index * 14; y: 44; width: 8; height: 26; radius: 4; color: "#e8eaec" } }
                    Rectangle { x: 54; y: 44; width: 10; height: 20; radius: 5; color: "transparent"; border.color: "#8a9096"; border.width: 3 } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#1e222e"; font.family: s.face; font.pixelSize: 13 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#966e28"; font.family: s.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 } } }
    }
    Rectangle {   // calling card
        x: 336; y: 314; width: 110; height: 110; color: "#fbfaf6"; border.color: "#c8a050"; rotation: 4
        Text { x: 8; y: 8; text: Qt.formatDate(s.now, "dddd"); color: "#1e222e"; font.family: s.face; font.pixelSize: 16 }
        Text { x: 8; y: 30; text: Qt.formatDate(s.now, "d MMMM"); color: "#1e222e"; font.family: s.face; font.pixelSize: 16 }
        Text { x: 8; y: 58; text: "load " + String(s.d.load || "0").split(" ")[0]; color: "#686e7c"; font.family: s.face; font.pixelSize: 13 }
        Text { x: 8; y: 78; text: P.uptime(s.d.uptime); color: "#686e7c"; font.family: s.face; font.pixelSize: 13 } }
    Timer { interval: 80; running: s.motion; repeat: true; onTriggered: s.t += 0.08 }
}
