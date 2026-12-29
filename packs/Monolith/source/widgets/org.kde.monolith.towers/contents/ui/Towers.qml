import QtQuick
import "../code/parse.js" as P

// Four translucent towers rise from a dark blue grid, each as tall as its reading: processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card). The clock in wide, airy Lexend Exa above them; motes
// of light drift slowly upwards.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2e8f4"
    property color muted: "#8c96aa"
    property color accent: "#3c78ff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lexend Exa"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 412
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var towers: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video mem", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    property var shown: [0, 0, 0, 0]
    onTowersChanged: { var s = []; for (var i = 0; i < 4; i++) s.push(towers[i].f); shown = s; scene.requestPaint() }

    Text { x: 0; y: 0; text: Qt.formatTime(m.now, "hh:mm"); color: m.text; font.family: m.face; font.pixelSize: 52; font.weight: Font.Light; font.letterSpacing: 4 }
    Text { anchors.right: parent.right; y: 12; text: Qt.formatDate(m.now, "ddd d MMM").toLowerCase(); color: m.muted; font.family: m.face; font.pixelSize: 15; font.letterSpacing: 2 }

    Rectangle {   // the scene's night
        id: night
        x: 0; y: 76; width: parent.width; height: 280; radius: 4; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#02030a" } GradientStop { position: 1; color: "#0a1640" } }
        Canvas {
            id: scene
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, hz = 150, vx = W / 2
                // the floor grid in perspective
                g.strokeStyle = "rgba(80,130,255,0.35)"; g.lineWidth = 1
                for (var i = -10; i <= 10; i++) { g.beginPath(); g.moveTo(vx + i * 8, hz); g.lineTo(vx + i * 70, H); g.stroke() }
                for (var k = 0; k < 9; k++) { var t = Math.pow(k / 8, 1.8), y = hz + (H - hz) * t; g.globalAlpha = 0.25 + 0.6 * t; g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
                g.globalAlpha = 1
                // the towers: a front face, a side face and a lit top, translucent
                for (var j = 0; j < 4; j++) {
                    var cx = 70 + j * (W - 140) / 3, base = 236, w = 44, dep = 14, h = 12 + 170 * m.shown[j] / 100
                    var grd = g.createLinearGradient(0, base - h, 0, base)
                    grd.addColorStop(0, "rgba(120,170,255,0.75)"); grd.addColorStop(1, "rgba(40,90,240,0.18)")
                    g.fillStyle = grd; g.fillRect(cx - w / 2, base - h, w, h)
                    g.fillStyle = "rgba(30,70,200,0.35)"   // side
                    g.beginPath(); g.moveTo(cx + w / 2, base - h); g.lineTo(cx + w / 2 + dep, base - h - dep * 0.6); g.lineTo(cx + w / 2 + dep, base - dep * 0.6); g.lineTo(cx + w / 2, base); g.closePath(); g.fill()
                    g.fillStyle = "rgba(190,215,255,0.85)"   // top
                    g.beginPath(); g.moveTo(cx - w / 2, base - h); g.lineTo(cx - w / 2 + dep, base - h - dep * 0.6); g.lineTo(cx + w / 2 + dep, base - h - dep * 0.6); g.lineTo(cx + w / 2, base - h); g.closePath(); g.fill()
                    g.strokeStyle = "rgba(170,200,255,0.9)"; g.lineWidth = 1; g.strokeRect(cx - w / 2 + 0.5, base - h + 0.5, w - 1, h - 1)
                    // its reflection on the floor
                    var rg = g.createLinearGradient(0, base, 0, base + 30); rg.addColorStop(0, "rgba(80,140,255,0.25)"); rg.addColorStop(1, "rgba(80,140,255,0)")
                    g.fillStyle = rg; g.fillRect(cx - w / 2, base, w, 30)
                }
            }
        }
        Repeater {   // idle: motes of light drift upwards
            model: 12
            Rectangle {
                id: mote
                property real sx: (index * 97) % 430 + 5
                x: sx; width: 3; height: 3; radius: 1.5; color: "#9fc0ff"; opacity: 0
                y: night.height
                SequentialAnimation {
                    running: m.motion; loops: Animation.Infinite
                    PauseAnimation { duration: (index * 733) % 5000 }
                    ParallelAnimation {
                        NumberAnimation { target: mote; property: "y"; from: night.height - 20; to: 20; duration: 9000 + (index * 331) % 3000 }
                        SequentialAnimation {
                            NumberAnimation { target: mote; property: "opacity"; from: 0; to: 0.8; duration: 1500 }
                            PauseAnimation { duration: 5500 }
                            NumberAnimation { target: mote; property: "opacity"; to: 0; duration: 2000 }
                        }
                    }
                }
            }
        }
    }
    Row {
        x: 0; y: 364; width: parent.width
        Repeater {
            model: m.towers
            Column {
                width: m.width / 4
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: m.text; font.family: m.face; font.pixelSize: modelData.s.length > 6 ? 15 : 19 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: m.muted; font.family: m.face; font.pixelSize: 11; font.letterSpacing: 1 }
            }
        }
    }
}
