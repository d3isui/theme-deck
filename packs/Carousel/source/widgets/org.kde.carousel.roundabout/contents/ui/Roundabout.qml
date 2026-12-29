import QtQuick
import "../code/parse.js" as P

// A carousel in a city park on a rainy December evening. Its red-and-cream canopy and chaser bulbs glow, and four painted
// horses go round and round while idle, each riding up its pole as high as its reading — processor, memory, graphics load
// and video memory used / total (disk and swap without a graphics card). Rain falls in front. A ticket booth with a red
// hunting cap hung on its corner shows the time, date, load and uptime.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#241e1a"
    property color muted: "#786c5e"
    property color accent: "#c82828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rokkitt"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var horses: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#f4ecd8" },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#c8a050" },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#8a5a3a" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#8a5a3a" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d), c: "#5a6e8a" } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#5a6e8a" } ]
    onTChanged: rain.requestPaint()

    Rectangle { anchors.fill: parent; radius: 4; gradient: Gradient { GradientStop { position: 0; color: "#1e2230" } GradientStop { position: 1; color: "#3a3e4a" } } }
    Item {   // the carousel
        x: 10; y: 20; width: 300; height: 330
        Canvas { anchors.fill: parent
            onPaint: { var g = getContext("2d"); g.reset(); var W = width
                for (var k = 0; k < 12; k++) { g.fillStyle = k % 2 ? "#f4ecd8" : "#c82828"; g.beginPath(); g.moveTo(W / 2, 0); g.lineTo(k * 25, 60); g.lineTo(k * 25 + 25, 60); g.closePath(); g.fill() }
                g.fillStyle = "#c82828"; g.fillRect(0, 60, W, 18); for (var s = 0; s < 25; s++) { g.beginPath(); g.arc(6 + s * 12, 78, 6, 0, Math.PI); g.fill() }
                g.fillStyle = "#5a3a2a"; g.fillRect(0, 300, W, 20); g.fillStyle = "#c8a050"; g.fillRect(0, 296, W, 4)
                g.fillStyle = "#c8a050"; g.fillRect(W / 2 - 6, 78, 12, 222) } }
        Repeater { model: 25; Rectangle { x: 4 + index * 12; y: 66; width: 4; height: 4; radius: 2; color: (index + Math.floor(c.t * 4)) % 3 === 0 && c.motion ? "#fff4c8" : "#c8a050" } }
        Repeater { model: c.horses
            Item { property real ph: c.motion ? Math.sin(c.t * 1.2 + index * 1.6) : 0
                x: 20 + index * 70 + ph * 4; y: 84; width: 56; height: 212; z: ph > 0 ? 2 : 1; scale: 0.92 + ph * 0.08
                Rectangle { x: 27; width: 3; height: 212; color: "#d8c070" }
                Item { y: 150 - 130 * modelData.f / 100; width: 56; height: 40
                    Behavior on y { enabled: c.motion; NumberAnimation { duration: 700 } }
                    Rectangle { x: 6; y: 12; width: 40; height: 18; radius: 8; color: modelData.c; border.color: "#3a2a20" }
                    Rectangle { x: 36; y: 0; width: 12; height: 20; radius: 4; rotation: 20; color: modelData.c; border.color: "#3a2a20" }
                    Rectangle { x: 10; y: 28; width: 4; height: 12; color: modelData.c; rotation: -20 }
                    Rectangle { x: 36; y: 28; width: 4; height: 12; color: modelData.c; rotation: 20 }
                    Rectangle { x: 20; y: 14; width: 12; height: 6; color: "#c82828" } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 214; text: modelData.n; color: "#f4ecd8"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 14 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 230; text: modelData.s; color: "#c8a050"; font.family: c.face; font.pixelSize: 12 } } }
    }
    Rectangle {   // ticket booth
        x: 320; y: 120; width: 126; height: 220; color: "#5a2a22"; border.color: "#2a1410"; border.width: 2
        Rectangle { x: -6; y: -16; width: 138; height: 20; color: "#c82828" }
        Rectangle { x: 10; y: 16; width: 106; height: 116; color: "#f4ecd8"
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatTime(c.now, "h:mm"); color: "#241e1a"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 40 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 50; text: Qt.formatDate(c.now, "dddd"); color: "#5a4a3a"; font.family: c.face; font.pixelSize: 15 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 68; text: Qt.formatDate(c.now, "MMMM d"); color: "#5a4a3a"; font.family: c.face; font.pixelSize: 15 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 92; text: "load " + String(c.d.load || "0").split(" ")[0]; color: "#c82828"; font.family: c.face; font.pixelSize: 13 } }
        Text { x: 10; y: 142; text: "open " + P.uptime(c.d.uptime); color: "#f4ecd8"; font.family: c.face; font.pixelSize: 13 }
        Item { x: 76; y: 160; width: 44; height: 34   // the cap
            Rectangle { x: 4; y: 6; width: 36; height: 22; radius: 11; color: "#c82828" }
            Rectangle { x: 0; y: 22; width: 18; height: 8; radius: 3; color: "#a81e1e" }
            Rectangle { x: 26; y: 20; width: 10; height: 14; radius: 3; color: "#a81e1e" } }
    }
    Canvas { id: rain; anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.reset(); var t = c.t; g.strokeStyle = "rgba(210,220,240,0.35)"; g.lineWidth = 1
            for (var i = 0; i < 70; i++) { var x = (i * 41 + t * 20) % (width + 20) - 10, y = ((t * 260 + i * 53) % (height + 30)) - 15; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 2, y + 12); g.stroke() } } }
    Timer { interval: 60; running: c.motion; repeat: true; onTriggered: c.t += 0.06 }
}
