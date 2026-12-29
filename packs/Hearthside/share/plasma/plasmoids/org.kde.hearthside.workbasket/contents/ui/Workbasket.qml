import QtQuick
import "../code/parse.js" as P

// A parlour hearth on a winter evening: the fire crackles while idle, snow falls past the window, and a wicker workbasket
// sits on the rag rug holding four balls of wool — processor, memory, graphics load and video memory used / total (disk
// and swap without a graphics card) — each wound bigger the higher its reading, with knitting needles stuck through one.
// The mantel clock shows the time, and a page of manuscript propped against it gives the date, load and uptime.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2e2228"
    property color muted: "#7c6c6c"
    property color accent: "#6e3250"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lora"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var balls: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#6e3250" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#d28282" },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#5a7a8a" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#5a7a8a" },
                                   gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d), c: "#c8a050" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#c8a050" } ]
    onTChanged: fire.requestPaint()

    Rectangle { anchors.fill: parent; color: "#7a5a5a"; radius: 6 }
    Repeater { model: 10; Rectangle { x: index * 46; width: 2; height: 300; color: "#6a4a4a" } }
    Canvas {   // window with snow
        x: 330; y: 20; width: 110; height: 140; property real tt: h.t; onTtChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#3a4a66"; g.fillRect(0, 0, width, height)
            g.fillStyle = "rgba(255,255,255,0.85)"; for (var i = 0; i < 24; i++) g.fillRect((i * 37 + Math.sin(tt + i) * 6 + 200) % width, (tt * 16 * (1 + i % 3) + i * 29) % height, 2, 2)
            g.fillStyle = "#f4ecdc"; g.fillRect(width / 2 - 2, 0, 4, height); g.fillRect(0, height / 2 - 2, width, 4); g.strokeStyle = "#f4ecdc"; g.lineWidth = 6; g.strokeRect(0, 0, width, height) } }
    Rectangle { x: 30; y: 70; width: 280; height: 16; color: "#5a3a2a" }   // mantel
    Rectangle { x: 50; y: 86; width: 240; height: 180; color: "#8a6a5a"; border.color: "#5a3a2a"; border.width: 4 }
    Canvas {
        id: fire; x: 90; y: 140; width: 160; height: 126
        onPaint: { var g = getContext("2d"); g.reset(); var t = h.t; g.fillStyle = "#1a1010"; g.fillRect(0, 0, width, height)
            for (var k = 0; k < 7; k++) { var fx = 20 + k * 20, fh = 50 + 30 * Math.abs(Math.sin(t * (2 + k * 0.3) + k)), sw = Math.sin(t * 3 + k) * 5
                g.fillStyle = "rgba(240,150,60,0.85)"; g.beginPath(); g.moveTo(fx - 14, 110); g.quadraticCurveTo(fx - 10 + sw, 110 - fh * 0.6, fx + sw, 110 - fh); g.quadraticCurveTo(fx + 10 + sw, 110 - fh * 0.6, fx + 14, 110); g.closePath(); g.fill()
                g.fillStyle = "rgba(255,220,120,0.85)"; g.beginPath(); g.moveTo(fx - 6, 110); g.quadraticCurveTo(fx + sw * 0.5, 110 - fh * 0.5, fx + 6, 110); g.closePath(); g.fill() }
            g.fillStyle = "#3a2216"; g.fillRect(10, 108, 140, 12) }
    }
    Rectangle {   // mantel clock
        x: 120; y: 6; width: 90; height: 66; radius: 30; color: "#5a3a2a"
        Rectangle { x: 15; y: 6; width: 60; height: 54; radius: 27; color: "#f6ecd8" }
        Text { anchors.centerIn: parent; text: Qt.formatTime(h.now, "h:mm"); color: "#2e2228"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 20 } }
    Rectangle {   // manuscript page
        x: 226; y: 2; width: 96; height: 68; color: "#f8f2e4"; rotation: 6; border.color: "#d8ccb4"
        Text { x: 6; y: 4; text: Qt.formatDate(h.now, "ddd d MMM"); color: "#2a2440"; font.family: h.face; font.italic: true; font.pixelSize: 12 }
        Text { x: 6; y: 24; text: "load " + String(h.d.load || "0").split(" ")[0]; color: "#2a2440"; font.family: h.face; font.italic: true; font.pixelSize: 11 }
        Text { x: 6; y: 42; text: P.uptime(h.d.uptime) + " at it"; color: "#2a2440"; font.family: h.face; font.italic: true; font.pixelSize: 11 } }
    Rectangle { x: 0; y: 300; width: parent.width; height: 140; color: "#a07a5a" }
    Rectangle { x: 30; y: 318; width: 400; height: 110; radius: 50; color: "#c8a888"; border.color: "#8a6a50"; border.width: 3 }
    Row {
        x: 46; y: 308; spacing: 14
        Repeater { model: h.balls
            Column { spacing: 2; width: 86
                Item { width: 86; height: 74
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; width: 28 + 40 * modelData.f / 100; height: width; radius: width / 2; color: modelData.c; border.color: Qt.darker(modelData.c, 1.4)
                        Behavior on width { enabled: h.motion; NumberAnimation { duration: 700 } }
                        Repeater { id: wraps; property color pc: modelData.c; model: 3; Rectangle { anchors.centerIn: parent; width: parent.width * 0.8; height: 1.2; color: Qt.darker(wraps.pc, 1.3); rotation: index * 60 - 30 } } }
                    Rectangle { visible: index === 1; x: 30; y: 0; width: 3; height: 60; rotation: 30; color: "#c8b48c" }
                    Rectangle { visible: index === 1; x: 50; y: 0; width: 3; height: 60; rotation: -24; color: "#c8b48c" } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#2e2228"; font.family: h.face; font.pixelSize: 12 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#2e2228"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: modelData.s.length > 6 ? 11 : 14 } } }
    }
    Timer { interval: 80; running: h.motion; repeat: true; onTriggered: h.t += 0.08 }
}
