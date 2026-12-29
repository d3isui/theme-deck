import QtQuick
import "../code/parse.js" as P

// A colonist's command console in riveted gunmetal. Top right, the resource counters: blue crystal (memory in use), green
// gas (graphics load, or disk) and supply (the load over the cores). A square minimap shows purple creep spreading out
// from a hive as the processor works, with a ping sweeping it while idle; a static-filled portrait screen flickers beside
// a green readout of the time; and a row of command-card keys lights one per busy core.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#d6e6da"
    property color muted: "#7e9486"
    property color accent: "#5ae66e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Jura"
    property date now: new Date()
    property real t: 0
    implicitWidth: 480
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 8) : [v(d.cpu)]
    readonly property real ld: parseFloat(String(d.load || "0").split(" ")[0])
    readonly property real cpu: v(d.cpu)
    onTChanged: { mini.requestPaint(); portrait.requestPaint() }

    Rectangle { anchors.fill: parent; radius: 4; color: "#2a3034"; border.color: "#0a0c0e"; border.width: 3
        Repeater { model: 8; Rectangle { width: 6; height: 6; radius: 3; color: "#6a7478"; border.color: "#1a1e20"; x: [8, 466, 8, 466, 236, 236, 8, 466][index]; y: [8, 8, 406, 406, 8, 406, 206, 206][index] } } }
    Rectangle {   // the clock screen
        x: 20; y: 20; width: 250; height: 104; color: "#061008"; border.color: "#5a646a"; border.width: 3
        Text { x: 14; y: 4; text: Qt.formatTime(c.now, "HH:mm"); color: "#5ae66e"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 62 }
        Text { x: 16; y: 74; text: Qt.formatDate(c.now, "ddd d MMM yyyy").toUpperCase(); color: "#3aa04a"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
    }
    Column {   // resources
        x: 290; y: 22; spacing: 8
        Repeater { model: [ { k: "crystal", c: "#6ebefa", t: P.bytes(c.d.memUsed) }, { k: "gas", c: "#50d278", t: c.gpu ? P.pct(c.d.gpu) + "%" : P.pct(c.d.disk) + "%" },
                            { k: "supply", c: "#dcb450", t: c.ld.toFixed(1) + " / " + (c.d.cores && c.d.cores.length ? c.d.cores.length : 1) } ]
            Row { spacing: 10
                Canvas { width: 22; height: 22; anchors.verticalCenter: parent.verticalCenter
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = modelData.c
                        if (modelData.k === "crystal") { g.beginPath(); g.moveTo(11, 1); g.lineTo(18, 9); g.lineTo(11, 21); g.lineTo(4, 9); g.closePath(); g.fill() }
                        else if (modelData.k === "gas") { g.fillRect(5, 4, 12, 16); g.fillStyle = "#1a1e20"; g.fillRect(8, 1, 6, 4) }
                        else { g.beginPath(); g.moveTo(2, 20); g.lineTo(11, 3); g.lineTo(20, 20); g.closePath(); g.fill() } } }
                Text { text: modelData.t; color: "#e6f0e8"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 22 } } }
    }
    Canvas {   // minimap
        id: mini; x: 20; y: 142; width: 200; height: 200
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#283422"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#3a4632"; for (var i = 0; i < 9; i++) g.fillRect((i * 67) % W, (i * 41) % H, 30, 18)
            var hx = 140, hy = 60, r = 20 + 80 * c.cpu / 100
            var cr = g.createRadialGradient(hx, hy, 0, hx, hy, r); cr.addColorStop(0, "rgba(150,70,160,0.95)"); cr.addColorStop(0.8, "rgba(90,40,100,0.85)"); cr.addColorStop(1, "rgba(90,40,100,0)")
            g.fillStyle = cr; g.beginPath(); for (var a = 0; a <= 2 * Math.PI + 0.01; a += 0.2) { var rr = r * (0.85 + 0.15 * Math.sin(a * 5 + c.t)); g.lineTo(hx + rr * Math.cos(a), hy + rr * Math.sin(a)) } g.closePath(); g.fill()
            g.fillStyle = "#c050d0"; g.fillRect(hx - 5, hy - 5, 10, 10)
            g.fillStyle = "#5ae66e"; g.fillRect(40, 150, 10, 10); g.fillRect(56, 160, 6, 6); g.fillRect(36, 166, 6, 6)
            var pr = (c.t * 30) % 160; g.strokeStyle = "rgba(90,230,110," + (1 - pr / 160) + ")"; g.lineWidth = 2; g.beginPath(); g.arc(45, 155, pr, 0, 2 * Math.PI); g.stroke()
            g.strokeStyle = "white"; g.lineWidth = 1; g.strokeRect(60, 90, 70, 50)
            g.strokeStyle = "#5a646a"; g.lineWidth = 3; g.strokeRect(1.5, 1.5, W - 3, H - 3)
        }
    }
    Text { x: 22; y: 346; text: "CREEP " + P.pct(c.d.cpu) + "% · PROCESSOR"; color: "#c080d0"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 12 }
    Canvas {   // portrait static
        id: portrait; x: 236; y: 142; width: 120; height: 120
        onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#061008"; g.fillRect(0, 0, width, height)
            for (var i = 0; i < 260; i++) { var s = (i * 7919 + Math.floor(c.t * 30) * 131) % 997; g.fillStyle = "rgba(90,230,110," + (s % 10) / 30 + ")"; g.fillRect((s * 13) % width, (s * 7 + i) % height, 3, 2) }
            g.fillStyle = "rgba(90,230,110,0.5)"; g.beginPath(); g.arc(60, 50, 22, 0, 2 * Math.PI); g.fill(); g.fillRect(30, 76, 60, 40)
            g.strokeStyle = "#5a646a"; g.lineWidth = 3; g.strokeRect(1.5, 1.5, width - 3, height - 3) } }
    Column { x: 370; y: 146; spacing: 6
        Text { text: "MEMORY"; color: "#7e9486"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 11 }
        Text { text: P.pct(c.d.mem) + "%"; color: "#e6f0e8"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 24 }
        Text { text: c.gpu ? "VIDEO MEM" : "SWAP"; color: "#7e9486"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 11 }
        Text { text: c.gpu ? P.vram(c.d) : P.bytes(c.d.swapUsed, 1); color: "#e6f0e8"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 16 } }
    Grid {   // command card
        x: 236; y: 278; columns: 4; spacing: 6
        Repeater { model: 8
            Rectangle { width: 52; height: 52; color: "#141a1c"; border.color: "#6a7478"; border.width: 2
                property real f: index < c.cores.length ? c.v(c.cores[index]) : -1
                Rectangle { anchors.fill: parent; anchors.margins: 4; color: parent.f > 25 ? "#1e5a2a" : "#1a2022"; visible: parent.f >= 0 }
                Text { anchors.centerIn: parent; text: parent.f >= 0 ? P.pct(parent.f) : ""; color: parent.f > 25 ? "#5ae66e" : "#4a6a52"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 16 } } }
    }
    Timer { interval: 70; running: c.motion; repeat: true; onTriggered: c.t += 0.06 }
}
