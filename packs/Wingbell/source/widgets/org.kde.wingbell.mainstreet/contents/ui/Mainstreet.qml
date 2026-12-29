import QtQuick
import "../code/parse.js" as P

// A small-town main street at night in the snow. A row of shopfronts with lit windows — the more memory in use, the more
// windows glow — under a big town clock. A tree by the corner is hung with little gold bells, one per processor core;
// every so often while idle one rings and swings. Snow falls. A ledger card in the corner keeps processor, memory,
// graphics load and video memory used / total (disk and swap without a graphics card), plus load and uptime.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0ece2"
    property color muted: "#969cb0"
    property color accent: "#e4ba5a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Mountains of Christmas"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 8) : [v(d.cpu)]
    readonly property var ledger: [ { n: "Processor", s: Math.round(v(d.cpu)) + "%", f: v(d.cpu) },
                                    { n: "Memory", s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0), f: v(d.mem) },
                                    gpu ? { n: "Graphics", s: Math.round(v(d.gpu)) + "%", f: v(d.gpu) } : { n: "Disk", s: Math.round(v(d.disk)) + "%", f: v(d.disk) },
                                    gpu ? { n: "Video mem.", s: P.vram(d), f: v(P.vramPct(d)) } : { n: "Swap", s: P.bytes(d.swapUsed, 1), f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0 } ]
    readonly property int ringing: motion ? Math.floor(t / 3) % Math.max(1, cores.length) : -1
    readonly property real swing: motion ? Math.sin((t % 3) * 6) * Math.max(0, 1 - (t % 3) / 1.6) * 28 : 0
    onTChanged: snow.requestPaint()

    Rectangle { anchors.fill: parent; radius: 6; gradient: Gradient { GradientStop { position: 0; color: "#0e1428" } GradientStop { position: 1; color: "#26304e" } } }
    Rectangle {   // the town clock
        anchors.horizontalCenter: parent.horizontalCenter; anchors.horizontalCenterOffset: -60; y: 14; width: 220; height: 110; radius: 10; color: "#1c2238"; border.color: "#e4ba5a"; border.width: 2
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 4; text: Qt.formatTime(m.now, "h:mm"); color: "#fff0cc"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 64 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 78; text: Qt.formatDate(m.now, "dddd, MMMM d"); color: "#e4ba5a"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 17 }
    }
    Row {   // shopfronts
        x: 0; y: 150; spacing: 0
        Repeater { model: 5
            Rectangle { property int s: index; width: 64; height: 140 - (index % 2) * 24; y: (index % 2) * 24; color: ["#5a2a2a", "#2a4a3a", "#4a3a2a", "#3a3a5a", "#5a3a2a"][index]
                Rectangle { y: -6; width: parent.width; height: 8; color: "#f0f4fa" }
                Grid { x: 8; y: 14; columns: 2; spacing: 8
                    Repeater { model: 4
                        Rectangle { width: 20; height: 22; color: (parent.parent.s * 4 + index) < Math.round(m.v(m.d.mem) / 5) ? "#ffce78" : "#1a1e2e"; border.color: "#0e1220"
                            Rectangle { anchors.centerIn: parent; width: 1; height: parent.height; color: "#0e1220"; opacity: 0.6 } } } }
                Rectangle { x: 22; y: parent.height - 32; width: 20; height: 32; color: "#1a1208" } } }
    }
    Item {   // the tree of bells
        x: 334; y: 140; width: 110; height: 160
        Canvas { anchors.fill: parent
            onPaint: { var g = getContext("2d"); g.fillStyle = "#285a3c"
                for (var k = 0; k < 3; k++) { g.beginPath(); g.moveTo(55, 6 + k * 36); g.lineTo(10 + k * -2, 70 + k * 36); g.lineTo(100 + k * 2, 70 + k * 36); g.closePath(); g.fill() }
                g.fillStyle = "#3a2414"; g.fillRect(48, 140, 14, 20); g.fillStyle = "#f0f4fa"; g.fillRect(0, 154, 110, 6) } }
        Repeater { model: m.cores
            Item { property real bx: 30 + (index % 3) * 26 + (Math.floor(index / 3) % 2) * 10; x: bx - 8; y: 40 + Math.floor(index / 3) * 36; width: 16; height: 20
                transformOrigin: Item.Top; rotation: index === m.ringing ? m.swing : 0
                Canvas { anchors.fill: parent; property real f: m.v(modelData); onFChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = f > 50 ? "#ffd47a" : "#e4ba5a"; g.beginPath(); g.moveTo(1, 15); g.quadraticCurveTo(3, 13, 3, 8)
                        g.quadraticCurveTo(3, 1, 8, 1); g.quadraticCurveTo(13, 1, 13, 8); g.quadraticCurveTo(13, 13, 15, 15); g.closePath(); g.fill()
                        g.fillStyle = "#8a6a28"; g.beginPath(); g.arc(8, 16.5, 2, 0, Math.PI * 2); g.fill() } } } }
    }
    Canvas {
        id: snow; anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.reset(); var t = m.t; g.fillStyle = "rgba(250,252,255,0.85)"
            for (var i = 0; i < 70; i++) { var x = ((i * 67) + Math.sin(t + i) * 12) % width, y = ((t * 18 * (1 + i % 3) + i * 41) % (height + 10)) - 5
                g.beginPath(); g.arc((x + width) % width, y, 1 + (i % 3) * 0.6, 0, Math.PI * 2); g.fill() } }
    }
    Rectangle {   // ledger card
        x: 14; y: 300; width: parent.width - 28; height: 126; radius: 4; color: "#f6f0e2"; border.color: "#b4242c"; border.width: 2
        Rectangle { x: 0; y: 28; width: parent.width; height: 1; color: "#b4242c"; opacity: 0.5 }
        Text { x: 12; y: 4; text: "Ledger"; color: "#b4242c"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 17 }
        Text { anchors.right: parent.right; anchors.rightMargin: 12; y: 6; text: "load " + String(m.d.load || "0").split(" ")[0] + "  ·  open " + P.uptime(m.d.uptime); color: "#5a5a50"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 14 }
        Grid { x: 12; y: 36; columns: 2; columnSpacing: 22; rowSpacing: 6
            Repeater { model: m.ledger
                Item { width: 196; height: 38
                    Text { text: modelData.n; color: "#28322a"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 15 }
                    Text { anchors.right: parent.right; text: modelData.s; color: modelData.f > 85 ? "#b4242c" : "#285a3c"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 10 ? 12 : 15 }
                    Rectangle { y: 24; width: parent.width; height: 4; radius: 2; color: "#e2d8c2"
                        Rectangle { width: parent.width * modelData.f / 100; height: 4; radius: 2; color: modelData.f > 85 ? "#b4242c" : "#285a3c"
                            Behavior on width { enabled: m.motion; NumberAnimation { duration: 700 } } } } } } }
    }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.t += 0.06 }
}
