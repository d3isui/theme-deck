import QtQuick
import "../code/parse.js" as P

// A desert homestead at the end of the day: two suns, one large and pale and one small and orange, sinking toward the
// dunes as the evening comes on (their height follows the hour). White domes and four tall moisture towers stand on the
// sand — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — each
// tower's water gauge filled to its reading. Heat shimmer wavers while idle. The time and date sit on a sun-bleached
// console panel with the load and uptime.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#382818"
    property color muted: "#887052"
    property color accent: "#c86e32"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Khand"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var towers: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real sunk: Math.max(0, Math.min(1, ((now.getHours() + now.getMinutes() / 60) - 6) / 14))
    onTChanged: land.requestPaint()

    Canvas {
        id: land; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = b.t, s = b.sunk
            var sky = g.createLinearGradient(0, 0, 0, 230); sky.addColorStop(0, s > 0.8 ? "#5a6a96" : "#a8c4da"); sky.addColorStop(1, s > 0.7 ? "#f8b878" : "#f4e2c0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            var y1 = 60 + s * 150, y2 = 80 + s * 150
            g.fillStyle = "rgba(255,226,150,0.35)"; g.beginPath(); g.arc(300, y1, 46, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#ffe08a"; g.beginPath(); g.arc(300, y1, 26, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#fa9650"; g.beginPath(); g.arc(360, y2, 16, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#d8b480"; g.beginPath(); g.moveTo(0, 230); g.quadraticCurveTo(120, 200, 230, 224); g.quadraticCurveTo(350, 246, W, 214); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.fillStyle = "#e6c690"; g.beginPath(); g.moveTo(0, 290); g.quadraticCurveTo(200, 250, W, 280); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.fillStyle = "#ece6d8"; g.beginPath(); g.arc(70, 236, 34, Math.PI, 0); g.fill(); g.beginPath(); g.arc(130, 240, 20, Math.PI, 0); g.fill()
            g.fillStyle = "#3c3228"; g.beginPath(); g.arc(70, 236, 12, Math.PI, 0); g.fill()
            if (b.motion) { g.fillStyle = "rgba(255,240,210,0.12)"; for (var h = 0; h < 6; h++) g.fillRect(0, 214 + h * 4 + Math.sin(t * 3 + h) * 2, W, 1.4) }
        }
    }
    Row {
        x: 190; y: 150; spacing: 22
        Repeater { model: b.towers
            Column { spacing: 2
                Item { width: 40; height: 150
                    Rectangle { x: 18; y: 0; width: 4; height: 150; color: "#8a8478" }
                    Rectangle { x: 6; y: 20; width: 28; height: 6; color: "#8a8478" }
                    Rectangle { x: 10; y: 8; width: 20; height: 4; color: "#8a8478" }
                    Rectangle { x: 10; y: 40; width: 20; height: 100; radius: 3; color: "#4a4438"; border.color: "#2a261e"
                        Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 2; x: 2; width: 16; height: 96 * modelData.f / 100; radius: 2; color: modelData.f > 85 ? "#e05a3c" : "#8cc8e6"
                            Behavior on height { enabled: b.motion; NumberAnimation { duration: 700 } } } } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#382818"; font.family: b.face; font.weight: Font.DemiBold; font.pixelSize: 15 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#5a4028"; font.family: b.face; font.pixelSize: modelData.s.length > 7 ? 12 : 16 } } }
    }
    Rectangle {   // console
        x: 14; y: 300; width: 168; height: 126; radius: 8; color: "#c8bca4"; border.color: "#8a7c62"; border.width: 2
        Rectangle { x: 8; y: 8; width: 152; height: 60; radius: 4; color: "#2a2620"
            Text { anchors.centerIn: parent; text: Qt.formatTime(b.now, "HH:mm"); color: "#f8d890"; font.family: b.face; font.weight: Font.DemiBold; font.pixelSize: 50 } }
        Text { x: 12; y: 72; text: Qt.formatDate(b.now, "dddd d MMMM"); color: "#382818"; font.family: b.face; font.weight: Font.DemiBold; font.pixelSize: 15 }
        Text { x: 12; y: 92; text: "load " + String(b.d.load || "0").split(" ")[0] + " · up " + P.uptime(b.d.uptime); color: "#5a4a34"; font.family: b.face; font.pixelSize: 14 }
    }
    Timer { interval: 80; running: b.motion; repeat: true; onTriggered: b.t += 0.08 }
}
