import QtQuick
import "../code/parse.js" as P

// A grey city wall, freshly pasted: four posters in faded colour, one each for processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card), the reading printed huge across each, a tear in the corner of
// older scraps beneath. The newest poster, with the time and date, is being smoothed down — it unrolls slowly while idle.
// A ladder leans on the wall, a bicycle stands against the kerb and load and uptime are chalked on the bricks.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#222220"
    property color muted: "#6e6c66"
    property color accent: "#b04c3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Quattrocento"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var posters: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#c8b48c", r: -2 },
                                     { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#a8b4b0", r: 1.5 },
                                     gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#c49080", r: 1 } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#c49080", r: 1 },
                                     gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), c: "#b8b8a0", r: -1.5 } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#b8b8a0", r: -1.5 } ]
    readonly property real unroll: motion ? Math.min(1, (t % 14) / 4) : 1

    Canvas {
        anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.fillStyle = "#8a8880"; g.fillRect(0, 0, width, height)
            g.strokeStyle = "rgba(50,50,48,0.25)"; g.lineWidth = 1
            for (var y = 0; y < height; y += 16) { g.beginPath(); g.moveTo(0, y); g.lineTo(width, y); g.stroke(); for (var x = (y / 16) % 2 ? 0 : 20; x < width; x += 40) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 16); g.stroke() } }
            g.fillStyle = "rgba(220,214,196,0.6)"; g.fillRect(30, 30, 90, 60); g.fillRect(340, 260, 80, 50); g.fillStyle = "#4a4a46"; g.fillRect(0, 400, width, 40) }
    }
    Rectangle {   // the newest poster: time and date
        x: 120; y: 16; width: 220; height: 130 * h.unroll; clip: true; color: "#ece6d4"; border.color: "#b8b2a0"
        Rectangle { x: 10; y: 10; width: 200; height: 6; color: "#b04c3c" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 16; text: Qt.formatTime(h.now, "HH:mm"); color: "#222220"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 64 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 92; text: Qt.formatDate(h.now, "dddd d MMMM").toUpperCase(); color: "#4a4844"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 13; font.letterSpacing: 2 }
    }
    Rectangle { x: 118; y: 16 + 130 * h.unroll - 6; width: 224; height: 10; radius: 5; color: "#d8d2c0"; visible: h.unroll < 1 }
    Grid {
        x: 16; y: 160; columns: 4; spacing: 10
        Repeater { model: h.posters
            Rectangle { width: 86; height: 150; color: modelData.c; rotation: modelData.r; border.color: "#6e6c66"
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 8; text: modelData.n.toUpperCase(); color: "#3a3834"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: modelData.n.length > 9 ? 9 : 12; font.letterSpacing: 1 }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 28; width: 62; height: 60; color: "#ece6d4"; opacity: 0.6
                    Rectangle { anchors.bottom: parent.bottom; width: parent.width; height: parent.height * modelData.f / 100; color: modelData.f > 85 ? "#8a2c20" : "#3a3834"; opacity: 0.8
                        Behavior on height { enabled: h.motion; NumberAnimation { duration: 700 } } } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 96; text: modelData.s; color: "#222220"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 7 ? 13 : 24 }
                Rectangle { x: parent.width - 16; y: parent.height - 14; width: 18; height: 18; rotation: 45; color: "#8a8880" } } }
    }
    Item {   // ladder
        x: 400; y: 10; width: 50; height: 390
        Rectangle { x: 4; width: 5; height: 390; color: "#6a5236"; rotation: 4 }
        Rectangle { x: 40; width: 5; height: 390; color: "#6a5236"; rotation: 4 }
        Repeater { model: 11; Rectangle { x: 8 + index * 2.5; y: 20 + index * 34; width: 34; height: 4; color: "#6a5236" } }
    }
    Text { x: 18; y: 410; text: "load " + String(h.d.load || "0").split(" ")[0] + "  ·  on the round " + P.uptime(h.d.uptime); color: "#e8e4d6"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 15 }
    Timer { interval: 80; running: h.motion; repeat: true; onTriggered: h.t += 0.08 }
}
