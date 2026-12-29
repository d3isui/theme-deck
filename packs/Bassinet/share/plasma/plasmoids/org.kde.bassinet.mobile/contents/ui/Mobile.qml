import QtQuick
import "../code/parse.js" as P

// A crib mobile hanging against stark white: a gold crossbar with four charms on threads — a star, a moon, a crown and a
// heart — turning slowly while idle. Each charm hangs lower the higher its reading: processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card). Below, the time in heavy black type and the date,
// load and uptime in small caps, like a sleeve.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#0e0e0e"
    property color muted: "#6e6e6a"
    property color accent: "#0e0e0e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Anybody"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var charms: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", k: 0 },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1), k: 1 },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", k: 2 } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%", k: 2 },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d), k: 3 } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), k: 3 } ]

    Rectangle { anchors.fill: parent; color: "#fafaf8"; border.color: "#e4e4e0" }
    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 0; width: 2; height: 30; color: "#8a8a86" }
    Item {
        anchors.horizontalCenter: parent.horizontalCenter; y: 30; width: 360; height: 220
        transform: Rotation { origin.x: 180; origin.y: 0; axis { x: 0; y: 1; z: 0 } angle: m.motion ? Math.sin(m.t * 0.4) * 28 : 0 }
        Rectangle { x: 20; y: 0; width: 320; height: 4; radius: 2; color: "#d6aa3c" }
        Repeater { model: m.charms
            Item { x: 30 + index * 96; y: 4; width: 60; height: 216
                property real drop: 40 + 110 * modelData.f / 100
                Rectangle { x: 29; width: 1; height: parent.drop; color: "#8a8a86" }
                Canvas { x: 6; y: parent.drop; width: 48; height: 48; property int k: modelData.k
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#0e0e0e"; g.strokeStyle = "#d6aa3c"; g.lineWidth = 2; g.beginPath()
                        if (k === 0) { for (var i = 0; i < 10; i++) { var r = i % 2 ? 9 : 22, a = -Math.PI / 2 + i * Math.PI / 5; g.lineTo(24 + r * Math.cos(a), 24 + r * Math.sin(a)) } g.closePath() }
                        else if (k === 1) { g.arc(24, 24, 20, 0.5, Math.PI * 2 - 0.5); g.arc(32, 20, 16, Math.PI * 2 - 0.9, 0.9, true); g.closePath() }
                        else if (k === 2) { g.moveTo(4, 40); g.lineTo(6, 12); g.lineTo(16, 24); g.lineTo(24, 6); g.lineTo(32, 24); g.lineTo(42, 12); g.lineTo(44, 40); g.closePath() }
                        else { g.moveTo(24, 42); g.bezierCurveTo(-4, 22, 10, 2, 24, 16); g.bezierCurveTo(38, 2, 52, 22, 24, 42); g.closePath() }
                        g.fill(); g.stroke() } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.drop + 52; text: modelData.n + " " + modelData.s; color: "#0e0e0e"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 11 } } }
    }
    Text { x: 22; y: 286; text: Qt.formatTime(m.now, "HH:mm"); color: "#0e0e0e"; font.family: m.face; font.weight: Font.Black; font.pixelSize: 96 }
    Text { x: 26; y: 392; text: Qt.formatDate(m.now, "dddd d MMMM").toUpperCase(); color: "#0e0e0e"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 13; font.letterSpacing: 3 }
    Text { x: 26; y: 412; text: "LOAD " + String(m.d.load || "0").split(" ")[0] + "   UP " + P.uptime(m.d.uptime).toUpperCase(); color: "#6e6e6a"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 11; font.letterSpacing: 3 }
    Timer { interval: 80; running: m.motion; repeat: true; onTriggered: m.t += 0.08 }
}
