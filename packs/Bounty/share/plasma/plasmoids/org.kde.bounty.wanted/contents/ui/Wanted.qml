import QtQuick
import "../code/parse.js" as P

// A wanted poster tacked up outside the sheriff's office. A slab-serif WANTED header over the time, a woodcut of mesas
// under a sundown where the outlaw's portrait would be, a reward in big type (memory in use), and the particulars in
// handbill lines — processor, graphics load, video memory used / total (disk and swap without a graphics card), load and
// uptime. A tumbleweed rolls along the bottom edge while idle.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#342418"
    property color muted: "#766046"
    property color accent: "#aa461e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sancreek"
    property date now: new Date()
    property real roll: 0
    readonly property color ink: "#342418"
    implicitWidth: 420
    implicitHeight: 460
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)

    Rectangle {   // the poster
        id: paper; x: 10; y: 6; width: parent.width - 20; height: parent.height - 36; rotation: -1.2; antialiasing: true
        gradient: Gradient { GradientStop { position: 0; color: "#ecdcb4" } GradientStop { position: 1; color: "#d8bc88" } }
        border.color: "#a88454"; border.width: 1
        Canvas { anchors.fill: parent   // foxing and a burnt edge
                 onPaint: { var g = getContext("2d"); g.reset()
                            for (var i = 0; i < 26; i++) { g.fillStyle = "rgba(120,80,30," + (0.05 + (i % 4) * 0.02) + ")"; g.beginPath(); g.arc((i * 97) % width, (i * 151) % height, 4 + (i * 7) % 12, 0, 2 * Math.PI); g.fill() }
                            var e = g.createLinearGradient(0, 0, 0, 18); e.addColorStop(0, "rgba(90,50,20,0.45)"); e.addColorStop(1, "rgba(90,50,20,0)"); g.fillStyle = e; g.fillRect(0, 0, width, 18) } }
        Repeater { model: 2
            Rectangle { x: index ? parent.width - 18 : 10; y: 8; width: 8; height: 8; radius: 4; color: "#8a6a30"; border.color: "#3a2a10" } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 10; text: "WANTED"; color: w.ink; font.family: w.face; font.pixelSize: 52 }
        Rectangle { x: 20; y: 74; width: parent.width - 40; height: 2; color: w.ink }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 80; text: Qt.formatTime(w.now, "h:mm AP"); color: w.ink; font.family: w.face; font.pixelSize: 30 }
        Canvas {   // woodcut: sundown over mesas
            x: 40; y: 122; width: parent.width - 80; height: 120
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                g.fillStyle = "#e8a060"; g.fillRect(0, 0, W, H)
                g.fillStyle = "#e26e28"; g.beginPath(); g.arc(W / 2, H * 0.72, 34, Math.PI, 2 * Math.PI); g.fill()
                g.strokeStyle = "#e26e28"; g.lineWidth = 2
                for (var r = 0; r < 9; r++) { var a = Math.PI + r * Math.PI / 8; g.beginPath(); g.moveTo(W / 2 + 42 * Math.cos(a), H * 0.72 + 42 * Math.sin(a)); g.lineTo(W / 2 + 60 * Math.cos(a), H * 0.72 + 60 * Math.sin(a)); g.stroke() }
                g.fillStyle = w.ink
                g.beginPath(); g.moveTo(0, H); g.lineTo(0, H * 0.55); g.lineTo(20, H * 0.55); g.lineTo(30, H * 0.4); g.lineTo(80, H * 0.4); g.lineTo(92, H * 0.66); g.lineTo(W * 0.62, H * 0.7)
                g.lineTo(W * 0.68, H * 0.48); g.lineTo(W * 0.86, H * 0.48); g.lineTo(W * 0.92, H * 0.62); g.lineTo(W, H * 0.62); g.lineTo(W, H); g.closePath(); g.fill()
                g.strokeStyle = "rgba(52,36,24,0.5)"; g.lineWidth = 1
                for (var y = 6; y < H * 0.5; y += 6) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
                g.strokeStyle = w.ink; g.lineWidth = 3; g.strokeRect(1.5, 1.5, W - 3, H - 3)
            }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 248; text: "REWARD"; color: "#aa461e"; font.family: w.face; font.pixelSize: 20 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 270; text: "$" + P.bytes(w.d.memUsed); color: w.ink; font.family: w.face; font.pixelSize: 38 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 316; text: "in memory · " + P.pct(w.d.mem) + "% of the safe"; color: "#766046"; font.family: "serif"; font.italic: true; font.pixelSize: 13 }
        Grid {
            x: 30; y: 344; columns: 2; columnSpacing: 24; rowSpacing: 2
            Repeater {
                model: [
                    ["PROCESSOR", P.pct(w.d.cpu) + "%"],
                    w.gpu ? ["GRAPHICS", P.pct(w.d.gpu) + "%"] : ["DISK", P.pct(w.d.disk) + "%"],
                    w.gpu ? ["VIDEO MEM", P.vram(w.d)] : ["SWAP", P.bytes(w.d.swapUsed, 1)],
                    ["LOAD", String(w.d.load || "0").split(" ")[0]],
                    ["AT LARGE", P.uptime(w.d.uptime)],
                    ["DATE", Qt.formatDate(w.now, "d MMM")] ]
                Row { width: 162; spacing: 6
                    Text { text: modelData[0]; color: "#766046"; font.family: w.face; font.pixelSize: 11; anchors.baseline: val.baseline }
                    Text { id: val; text: modelData[1]; color: w.ink; font.family: w.face; font.pixelSize: 15 } }
            }
        }
    }
    Item {   // tumbleweed
        id: weed; width: 30; height: 30; y: parent.height - 32
        x: -40 + (parent.width + 80) * w.roll
        rotation: w.roll * 1440; visible: w.motion
        Canvas { anchors.fill: parent
                 onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "#8a6a3a"; g.lineWidth = 1.2
                            for (var i = 0; i < 9; i++) { g.beginPath(); g.ellipse(4 + (i % 3) * 2, 4 + (i * 2) % 6, 20 - (i % 3) * 3, 20 - (i % 2) * 4); g.stroke() } } }
    }
    Timer { interval: 40; running: w.motion; repeat: true; onTriggered: w.roll = w.roll >= 1.6 ? 0 : w.roll + 0.0035 }
}
