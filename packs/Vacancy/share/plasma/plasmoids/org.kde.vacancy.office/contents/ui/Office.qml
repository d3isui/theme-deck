import QtQuick
import "../code/parse.js" as P

// A roadside motel on a rainy night, in black and white with one colour: the neon sign, which buzzes and stutters while
// idle. Up on the hill an old house shows one lit window. Inside the office, a pegboard of twelve room keys on diamond fobs
// — a key is gone for every twelfth of memory in use — and the guest register open on the counter, with a line each for
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card), plus load and
// uptime. The time is on the office clock above the board.
Item {
    id: o
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e4e4e2"
    property color muted: "#8c8c8c"
    property color accent: "#f03c46"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Damion"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: o.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lines: [ { n: "Processor", s: Math.round(v(d.cpu)) + "%", f: v(d.cpu) },
                                   { n: "Memory", s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0), f: v(d.mem) },
                                   gpu ? { n: "Graphics", s: Math.round(v(d.gpu)) + "%", f: v(d.gpu) } : { n: "Disk", s: Math.round(v(d.disk)) + "%", f: v(d.disk) },
                                   gpu ? { n: "Video memory", s: P.vram(d), f: v(P.vramPct(d)) } : { n: "Swap", s: P.bytes(d.swapUsed, 1), f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0 } ]
    readonly property int taken: Math.round(v(d.mem) / 100 * 12)
    readonly property bool neon: !motion || (Math.sin(t * 13) > -0.85 && Math.floor(t * 3) % 11 !== 0)
    onTChanged: night.requestPaint()

    Canvas {
        id: night; x: 0; y: 0; width: parent.width; height: 170
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, t = o.t
            g.fillStyle = "#18181a"; g.fillRect(0, 0, W, 170)
            g.fillStyle = "#2a2a2c"; g.beginPath(); g.moveTo(0, 120); g.quadraticCurveTo(160, 60, 320, 90); g.lineTo(W, 110); g.lineTo(W, 170); g.lineTo(0, 170); g.closePath(); g.fill()
            g.fillStyle = "#0c0c0e"; g.fillRect(220, 30, 70, 56); g.beginPath(); g.moveTo(212, 32); g.lineTo(255, 6); g.lineTo(298, 32); g.closePath(); g.fill(); g.fillRect(270, 14, 10, 20)
            g.fillStyle = "rgba(240,230,200,0.85)"; g.fillRect(262, 44, 10, 14)
            g.strokeStyle = "rgba(200,200,200,0.3)"; g.lineWidth = 1
            for (var i = 0; i < 60; i++) { var x = (i * 41 + t * 30) % (W + 30) - 15, y = ((t * 200 + i * 37) % 190) - 20; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 3, y + 12); g.stroke() }
        }
    }
    Rectangle {   // the sign
        x: 18; y: 14; width: 170; height: 56; radius: 4; color: "#101012"; border.color: "#3a3a3c"; border.width: 2
        Text { anchors.centerIn: parent; text: "Vacancy"; color: o.neon ? "#ff4a56" : "#3a1a1e"; font.family: o.face; font.pixelSize: 38; style: Text.Outline; styleColor: o.neon ? "#80141c" : "#1a0a0c" }
    }
    Rectangle { x: 18; y: 70; width: 170; height: 60; color: "#f03c46"; opacity: o.neon ? 0.10 : 0; radius: 30 }
    Rectangle { x: 0; y: 170; width: parent.width; height: 270; color: "#2c2c2e" }
    Rectangle {   // clock
        x: 22; y: 182; width: 150; height: 54; radius: 3; color: "#1a1a1c"; border.color: "#5a5a5c"
        Text { anchors.centerIn: parent; text: Qt.formatTime(o.now, "h:mm AP"); color: "#e4e4e2"; font.family: o.face; font.pixelSize: 36 }
    }
    Rectangle {   // pegboard of keys
        x: 22; y: 246; width: 150; height: 180; radius: 2; color: "#5a4a36"; border.color: "#3a2e20"; border.width: 2
        Grid { x: 10; y: 10; columns: 4; rowSpacing: 10; columnSpacing: 12
            Repeater { model: 12
                Item { width: 23; height: 44
                    Rectangle { x: 10; y: 0; width: 4; height: 4; radius: 2; color: "#c8aa5a" }
                    Rectangle { visible: index >= o.taken; x: 11; y: 4; width: 2; height: 12; color: "#c8aa5a" }
                    Rectangle { visible: index >= o.taken; x: 4; y: 16; width: 16; height: 16; rotation: 45; color: index % 3 === 0 ? "#c82832" : (index % 3 === 1 ? "#326e46" : "#325082") }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 32; text: index + 1; color: "#e8dcc4"; font.family: o.face; font.pixelSize: 12 } } } }
    }
    Rectangle {   // guest register
        x: 188; y: 182; width: 258; height: 244; color: "#ece8de"; border.color: "#8a8478"
        Rectangle { x: 128; width: 2; height: parent.height; color: "#c8c2b4" }
        Text { x: 12; y: 4; text: "Register"; color: "#2a2a2a"; font.family: o.face; font.pixelSize: 24 }
        Text { anchors.right: parent.right; anchors.rightMargin: 12; y: 10; text: Qt.formatDate(o.now, "ddd d MMM"); color: "#5a5a5a"; font.family: o.face; font.pixelSize: 16 }
        Column { x: 12; y: 44; spacing: 4
            Repeater { model: o.lines
                Item { width: 234; height: 32
                    Rectangle { y: 31; width: 234; height: 1; color: "#b8c4d0" }
                    Text { y: 6; text: modelData.n; color: "#1e2a46"; font.family: o.face; font.pixelSize: 18 }
                    Text { anchors.right: parent.right; y: 8; text: modelData.s; color: modelData.f > 85 ? "#aa2830" : "#1e2a46"; font.family: o.face; font.pixelSize: modelData.s.length > 9 ? 13 : 18 } } }
            Item { width: 1; height: 4 }
            Text { text: "load " + String(o.d.load || "0").split(" ")[0] + "  ·  open " + P.uptime(o.d.uptime); color: "#5a5a5a"; font.family: o.face; font.pixelSize: 16 }
        }
    }
    Timer { interval: 60; running: o.motion; repeat: true; onTriggered: o.t += 0.06 }
}
