import QtQuick
import "../code/parse.js" as P

// A grand piano's keyboard in winter light, with a sheet of music on the stand above it. Each of the four staves of the
// sheet carries one meter — processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card) — as a short phrase of notes whose height follows the reading. Keys go down one at a time while idle, one
// for each busy processor core, and snow drifts past a tall window. A candle burns beside the time and date.
Item {
    id: k
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e1c1c"
    property color muted: "#6e6862"
    property color accent: "#781e24"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Yrsa"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : [v(d.cpu)]
    readonly property var staves: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                    gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property int busy: cores.filter(function (c) { return v(c) > 20 }).length
    onTChanged: snow.requestPaint()

    Rectangle { anchors.fill: parent; color: "#2a2a30"; radius: 3 }
    Canvas {   // tall window with snow
        id: snow; x: 330; y: 14; width: 116; height: 220
        onPaint: { var g = getContext("2d"); g.reset(); var gr = g.createLinearGradient(0, 0, 0, height); gr.addColorStop(0, "#8a96aa"); gr.addColorStop(1, "#c8ccd4"); g.fillStyle = gr; g.fillRect(0, 0, width, height)
            g.fillStyle = "rgba(255,255,255,0.9)"; for (var i = 0; i < 30; i++) { var x = (i * 37 + Math.sin(k.t + i) * 8) % width, y = (k.t * 12 * (1 + i % 3) + i * 29) % height; g.beginPath(); g.arc((x + width) % width, y, 1.2 + (i % 2), 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#3a3a40"; g.fillRect(width / 2 - 2, 0, 4, height); g.fillRect(0, height / 2 - 2, width, 4) }
    }
    Rectangle {   // the sheet
        x: 14; y: 14; width: 304; height: 220; color: "#f4eedc"
        Repeater { model: k.staves
            Item { x: 12; y: 12 + index * 50; width: 280; height: 44
                Repeater { model: 5; Rectangle { y: 6 + index * 5; width: 280; height: 1; color: "#5a5450" } }
                Text { x: 0; y: 28; text: modelData.n + "  " + modelData.s; color: "#781e24"; font.family: k.face; font.italic: true; font.pixelSize: 13 }
                Repeater { id: phrase; property real pf: modelData.f; model: 8
                    Item { property real h: Math.max(0, Math.min(1, phrase.pf / 100 + Math.sin(index * 1.7 + phrase.pf) * 0.12)); x: 120 + index * 20; y: 24 - h * 20; width: 10; height: 20
                        Rectangle { width: 8; height: 6; radius: 3; color: "#1e1c1c"; rotation: -20 }
                        Rectangle { x: 7; y: -12; width: 1.4; height: 15; color: "#1e1c1c" } } } } }
    }
    Item {   // candle, time
        x: 14; y: 246; width: 304; height: 70
        Rectangle { x: 10; y: 24; width: 12; height: 40; color: "#f0e8d0" }
        Rectangle { x: 12 + (k.motion ? Math.sin(k.t * 4) : 0); y: 8; width: 8; height: 16 + (k.motion ? Math.sin(k.t * 7) * 2 : 0); radius: 4; color: "#f0c46e" }
        Rectangle { x: -4; y: -6; width: 40; height: 40; radius: 20; color: "#f0c46e"; opacity: 0.18 }
        Text { x: 40; y: -6; text: Qt.formatTime(k.now, "H:mm"); color: "#f4eedc"; font.family: k.face; font.weight: Font.Medium; font.pixelSize: 56 }
        Text { x: 168; y: 10; text: Qt.formatDate(k.now, "dddd"); color: "#c8c2b4"; font.family: k.face; font.pixelSize: 18 }
        Text { x: 168; y: 32; text: Qt.formatDate(k.now, "d MMMM yyyy"); color: "#c8c2b4"; font.family: k.face; font.pixelSize: 16 }
    }
    Text { x: 334; y: 248; text: "load " + String(k.d.load || "0").split(" ")[0]; color: "#c8c2b4"; font.family: k.face; font.pixelSize: 15 }
    Text { x: 334; y: 270; text: "playing " + P.uptime(k.d.uptime); color: "#c8c2b4"; font.family: k.face; font.pixelSize: 15 }
    Item {   // the keyboard
        x: 0; y: 330; width: parent.width; height: 110
        Rectangle { anchors.fill: parent; color: "#141414" }
        Rectangle { y: 0; width: parent.width; height: 6; color: "#781e24" }
        Row { x: 6; y: 6; spacing: 1
            Repeater { model: 22
                Rectangle { property bool down: k.motion && k.busy > 0 && (index * 7 + Math.floor(k.t * 2)) % 22 < k.busy
                    width: 19.8; height: down ? 98 : 102; color: down ? "#d8d0bc" : "#f4eedc"; radius: 2 } } }
        Repeater { model: 22
            Rectangle { visible: [0, 1, 3, 4, 5].indexOf(index % 7) >= 0 && index < 21; x: 6 + index * 20.8 + 14; y: 6; width: 12; height: 60; radius: 1; color: "#141414" } }
    }
    Timer { interval: 80; running: k.motion; repeat: true; onTriggered: k.t += 0.08 }
}
