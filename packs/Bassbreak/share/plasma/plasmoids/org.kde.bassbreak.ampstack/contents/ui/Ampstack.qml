import QtQuick
import "../code/parse.js" as P

// A stage at a gig shot in grainy black and white: film grain crawls and a strobe flickers while idle. A battered amp stack
// faces you with four VU meters across its face — processor, memory, graphics load and video memory used / total (disk and
// swap without a graphics card) — their needles kicking, jumping harder as the processor works. The time and date are slapped
// across the top in big blocky letters, the hours in hot pink and the minutes in green; load and uptime are on gaffer tape.
Item {
    id: a
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ececE8"
    property color muted: "#8c8c88"
    property color accent: "#f05096"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bowlby One SC"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var meters: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: grain.requestPaint()

    Rectangle { anchors.fill: parent; color: "#1a1a1a" }
    Rectangle { anchors.fill: parent; color: "#ffffff"; opacity: a.motion && (a.t % 3.7) < 0.12 ? 0.12 : 0 }
    Row { x: 16; y: 4; spacing: 0
        Text { text: Qt.formatTime(a.now, "HH"); color: "#f05096"; font.family: a.face; font.pixelSize: 84 }
        Text { text: ":" + Qt.formatTime(a.now, "mm"); color: "#3cc85a"; font.family: a.face; font.pixelSize: 84 } }
    Text { x: 20; y: 112; text: Qt.formatDate(a.now, "dddd d MMMM").toUpperCase(); color: "#ececE8"; font.family: a.face; font.pixelSize: 14 }
    Rectangle {   // amp
        x: 16; y: 150; width: 428; height: 230; radius: 6; color: "#222222"; border.color: "#3a3a3a"; border.width: 3
        Rectangle { x: 12; y: 12; width: 404; height: 108; radius: 3; color: "#2a2a2a"
            Row { x: 8; y: 8; spacing: 8
                Repeater { model: a.meters
                    Item { width: 92; height: 92
                        Rectangle { anchors.fill: parent; radius: 4; color: "#e8e2cc" }
                        Canvas { anchors.fill: parent
                            onPaint: { var g = getContext("2d"); g.strokeStyle = "#1a1a1a"; g.lineWidth = 1; g.beginPath(); g.arc(46, 84, 60, Math.PI * 1.2, Math.PI * 1.8); g.stroke()
                                g.strokeStyle = "#c82828"; g.lineWidth = 3; g.beginPath(); g.arc(46, 84, 60, Math.PI * 1.65, Math.PI * 1.8); g.stroke()
                                for (var k = 0; k <= 10; k++) { var an = Math.PI * (1.2 + 0.06 * k); g.beginPath(); g.moveTo(46 + Math.cos(an) * 56, 84 + Math.sin(an) * 56); g.lineTo(46 + Math.cos(an) * 62, 84 + Math.sin(an) * 62); g.stroke() } } }
                        Rectangle { x: 45; y: 24; width: 2; height: 60; color: "#1a1a1a"; antialiasing: true; transformOrigin: Item.Bottom
                            rotation: -54 + 108 * modelData.f / 100 + (a.motion ? Math.sin(a.t * (6 + a.v(a.d.cpu) / 10) + index * 2) * (2 + a.v(a.d.cpu) / 20) : 0) }
                        Text { x: 6; y: 70; text: modelData.n; color: "#1a1a1a"; font.family: a.face; font.pixelSize: 10 } } } } }
        Row { x: 20; y: 128; spacing: 14
            Repeater { model: a.meters
                Column { width: 86
                    Text { text: modelData.s; color: index % 2 ? "#3cc85a" : "#f05096"; font.family: a.face; font.pixelSize: modelData.s.length > 6 ? 13 : 20 } } } }
        Grid { x: 20; y: 166; columns: 26; spacing: 4; Repeater { model: 26 * 4; Rectangle { width: 11; height: 11; radius: 5.5; color: "#141414" } } }
    }
    Rectangle { x: 26; y: 392; width: 260; height: 26; color: "#c8c4b4"; rotation: -2
        Text { anchors.centerIn: parent; text: "LOAD " + String(a.d.load || "0").split(" ")[0] + "  ·  ON " + P.uptime(a.d.uptime).toUpperCase(); color: "#1a1a1a"; font.family: a.face; font.pixelSize: 12 } }
    Canvas { id: grain; anchors.fill: parent; visible: a.motion
        onPaint: { var g = getContext("2d"); g.reset(); for (var i = 0; i < 260; i++) { g.fillStyle = (i % 2) ? "rgba(255,255,255,0.06)" : "rgba(0,0,0,0.12)"; g.fillRect(Math.random() * width, Math.random() * height, 1.6, 1.6) } } }
    Timer { interval: 80; running: a.motion; repeat: true; onTriggered: a.t += 0.08 }
}
