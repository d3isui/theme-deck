import QtQuick
import "../code/parse.js" as P

// A front page in black and white. A heavy masthead and a banner headline give the time and date; below, columns of print
// report the readings as sub-headlines — processor, memory, graphics load, video memory used / total (disk and swap without
// a graphics card) and the load. Beside the columns sits a glass snow globe holding a tiny snowy cabin, its snow swirling
// harder the busier the processor and settling while idle.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#141414"
    property color muted: "#626260"
    property color accent: "#1e1e1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Old Standard TT"
    property date now: new Date()
    property real t: 0
    implicitWidth: 440
    implicitHeight: 460
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    onTChanged: globe.requestPaint()

    Rectangle { anchors.fill: parent; color: "#ece8dc"; border.color: "#b4b0a6" }
    Column {
        x: 18; y: 12; width: parent.width - 36; spacing: 4
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "THE MORNING CHRONICLE"; color: "#141414"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: 24; font.letterSpacing: 1 }
        Rectangle { width: parent.width; height: 3; color: "#141414" }
        Row { width: parent.width
            Text { width: parent.width / 2; text: Qt.formatDate(s.now, "dddd, MMMM d, yyyy"); color: "#3a3a38"; font.family: s.face; font.italic: true; font.pixelSize: 12 }
            Text { width: parent.width / 2; horizontalAlignment: Text.AlignRight; text: "LATE EDITION"; color: "#3a3a38"; font.family: s.face; font.pixelSize: 12 } }
        Rectangle { width: parent.width; height: 1; color: "#141414" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatTime(s.now, "h:mm AP"); color: "#141414"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: 62 }
        Rectangle { width: parent.width; height: 1; color: "#141414" }
    }
    Column {
        x: 18; y: 154; width: 200; spacing: 10
        Repeater { model: [ ["PROCESSOR AT " + P.pct(s.d.cpu) + "%", s.cpu > 50 ? "Machine labours through the night" : "A quiet day at the works"],
                            ["MEMORY " + P.pct(s.d.mem) + "% FULL", P.bytes(s.d.memUsed) + " held in the vaults"],
                            s.gpu ? ["GRAPHICS AT " + P.pct(s.d.gpu) + "%", "Video memory " + P.vram(s.d)] : ["DISK " + P.pct(s.d.disk) + "% FULL", "Swap stands at " + P.bytes(s.d.swapUsed, 1)],
                            ["LOAD " + String(s.d.load || "0").split(" ")[0], "Up " + P.uptime(s.d.uptime) + " without rest"] ]
            Column { width: 200; spacing: 2
                Text { width: 200; wrapMode: Text.WordWrap; text: modelData[0]; color: "#141414"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: 16 }
                Text { width: 200; wrapMode: Text.WordWrap; text: modelData[1]; color: "#4a4a48"; font.family: s.face; font.italic: true; font.pixelSize: 13 }
                Repeater { model: 3; Rectangle { width: [196, 180, 120][index]; height: 2; color: "#b4b0a6" } } } }
    }
    Rectangle { x: 230; y: 154; width: 1; height: 290; color: "#141414" }
    Canvas {
        id: globe; x: 240; y: 160; width: 190; height: 280
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = 95, cy = 110, R = 82
            g.fillStyle = "#1e1814"; g.beginPath(); g.moveTo(cx - 70, cy + 70); g.lineTo(cx + 70, cy + 70); g.lineTo(cx + 84, cy + 130); g.lineTo(cx - 84, cy + 130); g.closePath(); g.fill()
            g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.clip()
            var gl = g.createRadialGradient(cx - 30, cy - 30, 10, cx, cy, R); gl.addColorStop(0, "#f4f6f8"); gl.addColorStop(1, "#a8b0b4"); g.fillStyle = gl; g.fillRect(0, 0, 190, 280)
            g.fillStyle = "#fbfbfa"; g.beginPath(); g.ellipse(cx - R, cy + 30, 2 * R, 70); g.fill()
            g.fillStyle = "#3a3632"; g.fillRect(cx - 24, cy + 10, 48, 30); g.beginPath(); g.moveTo(cx - 30, cy + 12); g.lineTo(cx, cy - 14); g.lineTo(cx + 30, cy + 12); g.closePath(); g.fill()
            g.fillStyle = "#fbfbfa"; g.beginPath(); g.moveTo(cx - 30, cy + 12); g.lineTo(cx, cy - 14); g.lineTo(cx + 30, cy + 12); g.lineTo(cx + 24, cy + 8); g.lineTo(cx, cy - 8); g.lineTo(cx - 24, cy + 8); g.closePath(); g.fill()
            g.fillStyle = "#e8dcb0"; g.fillRect(cx - 6, cy + 20, 10, 10)
            g.fillStyle = "#2a2622"; g.beginPath(); g.moveTo(cx + 46, cy + 36); g.lineTo(cx + 54, cy + 6); g.lineTo(cx + 62, cy + 36); g.closePath(); g.fill()
            var n = 30 + Math.round(70 * s.cpu / 100), tt = s.t
            for (var i = 0; i < n; i++) { var ph = (tt * (0.2 + (i % 5) * 0.06) + i * 0.37) % 1, sx = cx - R + ((i * 47) % (2 * R)) + 10 * Math.sin(tt + i), sy = cy - R + ph * 2 * R
                g.fillStyle = "rgba(255,255,255,0.95)"; g.beginPath(); g.arc(sx, sy, 1.6 + (i % 3) * 0.6, 0, 2 * Math.PI); g.fill() }
            g.restore()
            g.strokeStyle = "#141414"; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.stroke()
            g.strokeStyle = "rgba(255,255,255,0.8)"; g.lineWidth = 4; g.beginPath(); g.arc(cx, cy, R - 10, Math.PI * 1.1, Math.PI * 1.35); g.stroke()
        }
    }
    Timer { interval: 60; running: s.motion; repeat: true; onTriggered: s.t += 0.03 }
}
