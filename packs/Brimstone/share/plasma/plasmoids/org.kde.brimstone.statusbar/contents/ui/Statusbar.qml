import QtQuick
import "../code/parse.js" as P

// The old stone status bar along the bottom of the screen, lifted onto the desktop under a strip of firelight. Fat red
// digits in bevelled stone wells read the processor, memory headroom ("health"), graphics load (disk without a graphics
// card) and the time; a grid lights one number per busy core; a brazier burns where a face would be; three keycard slots
// show video memory used / total (or swap) and the load. The fire flickers while idle.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ecdcc8"
    property color muted: "#a08878"
    property color accent: "#fa7814"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Metal Mania"
    property date now: new Date()
    property real flick: 0
    implicitWidth: 520
    implicitHeight: 336
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 6) : []
    onFlickChanged: { fire.requestPaint(); brazier.requestPaint() }

    component Well: Rectangle {   // a bevelled stone well holding a big red number
        property string val: ""
        property string label: ""
        color: "#2a221c"; border.color: "#141010"; border.width: 2
        Rectangle { anchors.fill: parent; anchors.margins: 2; color: "transparent"; border.color: "#6a5c4c"; border.width: 1 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 4; text: parent.val; color: "#d21e14"; font.family: b.face
               font.pixelSize: parent.val.length > 5 ? 24 : 40; style: Text.Raised; styleColor: "#4a0806" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 4; text: parent.label; color: "#d8c8b0"; font.family: b.face; font.pixelSize: 15 }
    }

    Canvas {   // firelight over the top of the bar
        id: fire; x: 0; y: 0; width: parent.width; height: 120
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "rgba(40,6,4,0)"); gr.addColorStop(1, "rgba(120,20,8,0.75)")
            g.fillStyle = gr; g.fillRect(0, 0, W, H)
            for (var i = 0; i < 26; i++) {
                var x = i * W / 25, h = 40 + 36 * Math.abs(Math.sin(i * 1.7 + b.flick * (1 + (i % 3) * 0.4))) + 10 * Math.sin(i * 3.1 + b.flick * 2.3)
                var fg = g.createLinearGradient(0, H - h, 0, H); fg.addColorStop(0, "rgba(255,200,60,0)"); fg.addColorStop(0.5, "rgba(250,120,20,0.75)"); fg.addColorStop(1, "rgba(210,30,20,0.95)")
                g.fillStyle = fg; g.beginPath(); g.moveTo(x - 16, H); g.quadraticCurveTo(x - 6, H - h * 0.5, x, H - h); g.quadraticCurveTo(x + 6, H - h * 0.5, x + 16, H); g.closePath(); g.fill()
            }
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: Qt.formatTime(b.now, "hh:mm"); color: "#ffe2be"; font.family: b.face; font.pixelSize: 58
           style: Text.Outline; styleColor: "#5a0a04" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 76; text: Qt.formatDate(b.now, "dddd d MMMM"); color: "#ffd8a0"; font.family: b.face; font.pixelSize: 15 }

    Rectangle {   // the stone bar
        x: 0; y: 120; width: parent.width; height: parent.height - 120; color: "#5a4e42"; border.color: "#141010"; border.width: 2
        Canvas { anchors.fill: parent   // stone texture
                 onPaint: { var g = getContext("2d"); g.reset()
                            for (var i = 0; i < 260; i++) { var s = (i * 7919) % 997; g.fillStyle = s % 2 ? "rgba(0,0,0,0.16)" : "rgba(255,240,220,0.08)"
                                g.fillRect((i * 131) % width, (i * 67) % height, 2 + s % 5, 2 + s % 3) } } }
        Well { x: 10; y: 10; width: 120; height: 92; val: P.pct(b.d.cpu) + "%"; label: "CPU" }
        Well { x: 136; y: 10; width: 120; height: 92; val: (100 - Math.round(b.v(b.d.mem))) + "%"; label: "HEALTH" }
        Rectangle {   // core grid
            x: 262; y: 10; width: 96; height: 92; color: "#2a221c"; border.color: "#141010"; border.width: 2
            Grid { anchors.centerIn: parent; columns: 3; spacing: 6
                Repeater { model: 6
                    Text { width: 22; horizontalAlignment: Text.AlignHCenter; text: String(index + 2)
                           color: index < b.cores.length && b.v(b.cores[index]) > 25 ? "#f0c020" : "#6a5c4c"; font.family: b.face; font.pixelSize: 22 } } }
            Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 2; text: "CORES"; color: "#d8c8b0"; font.family: b.face; font.pixelSize: 12 }
        }
        Canvas {   // the brazier
            id: brazier; x: 364; y: 10; width: 52; height: 92
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                g.fillStyle = "#1a1410"; g.fillRect(0, 0, W, H)
                g.fillStyle = "#6a5c4c"; g.beginPath(); g.moveTo(8, 60); g.lineTo(44, 60); g.lineTo(36, 76); g.lineTo(16, 76); g.closePath(); g.fill(); g.fillRect(22, 76, 8, 12)
                var t = b.flick
                for (var k = 0; k < 3; k++) { var h = 34 + 10 * Math.sin(t * (2 + k) + k), x = 16 + k * 10
                    var fg = g.createLinearGradient(0, 60 - h, 0, 60); fg.addColorStop(0, "rgba(255,220,90,0.1)"); fg.addColorStop(0.5, "#fa7814"); fg.addColorStop(1, "#d21e14")
                    g.fillStyle = fg; g.beginPath(); g.moveTo(x - 8, 60); g.quadraticCurveTo(x - 4 + 3 * Math.sin(t * 3 + k), 60 - h * 0.6, x + 2 * Math.sin(t * 4 + k), 60 - h); g.quadraticCurveTo(x + 5, 60 - h * 0.5, x + 8, 60); g.closePath(); g.fill() }
                g.strokeStyle = "#141010"; g.lineWidth = 2; g.strokeRect(1, 1, W - 2, H - 2)
            }
        }
        Well { x: 422; y: 10; width: 88; height: 92; val: b.gpu ? P.pct(b.d.gpu) + "%" : P.pct(b.d.disk) + "%"; label: b.gpu ? "GPU" : "DISK" }
        Row {   // keycard slots
            x: 10; y: 112; spacing: 8
            Repeater {
                model: [
                    { c: "#2846dc", n: b.gpu ? "VRAM" : "SWAP", s: b.gpu ? P.vram(b.d) : P.bytes(b.d.swapUsed, 1) },
                    { c: "#e6c81e", n: "LOAD", s: String(b.d.load || "0").split(" ")[0] },
                    { c: "#d21e14", n: "UP", s: P.uptime(b.d.uptime) } ]
                Rectangle { width: (520 - 20 - 16) / 3; height: 82; color: "#2a221c"; border.color: "#141010"; border.width: 2
                    Rectangle { x: 10; y: 12; width: 20; height: 28; radius: 2; color: modelData.c
                                Rectangle { y: 7; width: parent.width; height: 4; color: "white"; opacity: 0.5 } }
                    Text { x: 40; y: 8; text: modelData.n; color: "#d8c8b0"; font.family: b.face; font.pixelSize: 15 }
                    Text { x: 10; y: 46; width: parent.width - 16; elide: Text.ElideRight; text: modelData.s; color: "#d21e14"; font.family: b.face; font.pixelSize: 24 } }
            }
        }
    }
    Timer { interval: 70; running: b.motion; repeat: true; onTriggered: b.flick += 0.18 }
}
