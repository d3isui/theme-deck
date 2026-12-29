import QtQuick
import "../code/parse.js" as P

// A race in progress, seen from above. An oval track with red-and-white kerbs sits on bright grass; one little kart laps
// it for each processor core, faster the busier its core, and the karts keep circling while idle. In the infield, a race
// timer shows the time of day; a spinning item box shows graphics load (disk without a graphics card); a coin counter
// reads memory; and the big place number on the right — 1st to 8th — goes up with the load.
Item {
    id: k
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#181a1e"
    property color muted: "#646a6e"
    property color accent: "#d22828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Chango"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 8) : [v(d.cpu)]
    readonly property real ld: parseFloat(String(d.load || "0").split(" ")[0])
    readonly property int place: Math.max(1, Math.min(8, 1 + Math.floor(ld / Math.max(1, cores.length) * 7)))
    onTChanged: track.requestPaint()

    Rectangle { anchors.fill: parent; radius: 10; color: "#58b44a"; border.color: "#181a1e"; border.width: 4 }
    Canvas {
        id: track; anchors.fill: parent
        property var laps: []
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, cx = W / 2, cy = 252, rx = 190, ry = 124
            g.fillStyle = "#3c8a32"; for (var i = 0; i < 30; i++) g.fillRect((i * 97) % W, (i * 53) % H, 6, 3)
            function oval(rxx, ryy) { g.beginPath(); g.ellipse(cx - rxx, cy - ryy, rxx * 2, ryy * 2) }
            g.fillStyle = "#5a5a64"; oval(rx + 24, ry + 24); g.fill()
            g.fillStyle = "#58b44a"; oval(rx - 24, ry - 24); g.fill()
            g.lineWidth = 5
            for (var q = 0; q < 64; q++) { var b0 = q / 64 * 2 * Math.PI, b1 = (q + 1) / 64 * 2 * Math.PI
                g.strokeStyle = q % 2 ? "#fafafa" : "#dc2828"
                g.beginPath(); g.moveTo(cx + (rx + 26) * Math.cos(b0), cy + (ry + 26) * Math.sin(b0)); g.lineTo(cx + (rx + 26) * Math.cos(b1), cy + (ry + 26) * Math.sin(b1)); g.stroke()
                g.beginPath(); g.moveTo(cx + (rx - 26) * Math.cos(b0), cy + (ry - 26) * Math.sin(b0)); g.lineTo(cx + (rx - 26) * Math.cos(b1), cy + (ry - 26) * Math.sin(b1)); g.stroke() }
            for (var f = 0; f < 6; f++) for (var e = 0; e < 2; e++) { g.fillStyle = (f + e) % 2 ? "#181a1e" : "#fafafa"; g.fillRect(cx - 4 + e * 4, cy + ry - 24 + f * 8, 4, 8) }   // start line
            var cols = ["#dc2828", "#2878e6", "#f0c81e", "#3cb446", "#e678c8", "#f08228", "#8a5ae0", "#fafafa"]
            if (track.laps.length !== k.cores.length) { var l = []; for (var z = 0; z < k.cores.length; z++) l.push(z * 0.7); track.laps = l }
            for (var n = 0; n < k.cores.length; n++) {
                var spd = 0.002 + 0.02 * k.v(k.cores[n]) / 100; if (k.motion) track.laps[n] += spd
                var ang = track.laps[n] + Math.PI / 2, lane = (n % 3 - 1) * 12
                var px = cx + (rx + lane) * Math.cos(ang), py = cy + (ry + lane) * Math.sin(ang), dir = Math.atan2((ry + lane) * Math.cos(ang), -(rx + lane) * Math.sin(ang))
                g.save(); g.translate(px, py); g.rotate(dir)
                g.fillStyle = "#181a1e"; g.fillRect(-9, -8, 5, 4); g.fillRect(4, -8, 5, 4); g.fillRect(-9, 4, 5, 4); g.fillRect(4, 4, 5, 4)
                g.fillStyle = cols[n % 8]; g.fillRect(-10, -5, 20, 10); g.fillStyle = "#181a1e"; g.beginPath(); g.arc(-1, 0, 3.5, 0, 2 * Math.PI); g.fill()
                g.restore() }
        }
    }
    Rectangle {   // race timer
        x: 20; y: 16; width: 200; height: 66; radius: 8; color: "#181a1e"
        Text { anchors.centerIn: parent; anchors.verticalCenterOffset: -6; text: Qt.formatTime(k.now, "h:mm") + "'" + Qt.formatTime(k.now, "ss"); color: "#fafafa"; font.family: k.face; font.pixelSize: 30 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 4; text: Qt.formatDate(k.now, "ddd d MMM").toUpperCase(); color: "#f0c81e"; font.family: k.face; font.pixelSize: 11 } }
    Column {   // place
        anchors.right: parent.right; anchors.rightMargin: 22; y: 10
        Row { Text { text: k.place; color: "#f0c81e"; font.family: k.face; font.pixelSize: 64; style: Text.Outline; styleColor: "#181a1e" }
              Text { y: 10; text: ["st", "nd", "rd", "th", "th", "th", "th", "th"][k.place - 1]; color: "#f0c81e"; font.family: k.face; font.pixelSize: 22; style: Text.Outline; styleColor: "#181a1e" } }
        Text { anchors.right: parent.right; text: "LOAD " + k.ld.toFixed(2); color: "#181a1e"; font.family: k.face; font.pixelSize: 11 } }
    Row {   // infield readouts
        anchors.horizontalCenter: parent.horizontalCenter; y: 208; spacing: 18
        Item { width: 70; height: 80
            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 40; height: 40; radius: 6; rotation: k.motion ? (k.t * 40) % 360 : 0
                gradient: Gradient { GradientStop { position: 0; color: "#f04646" } GradientStop { position: 0.33; color: "#f0c81e" } GradientStop { position: 0.66; color: "#3cb446" } GradientStop { position: 1; color: "#2878e6" } }
                border.color: "#181a1e"; border.width: 2 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 46; text: k.gpu ? P.pct(k.d.gpu) + "%" : P.pct(k.d.disk) + "%"; color: "#181a1e"; font.family: k.face; font.pixelSize: 15 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 64; text: k.gpu ? "GPU" : "DISK"; color: "#181a1e"; font.family: k.face; font.pixelSize: 9 } }
        Item { width: 70; height: 80
            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 34; height: 40; radius: 17; color: "#fac81e"; border.color: "#181a1e"; border.width: 2
                Rectangle { anchors.centerIn: parent; width: 6; height: 22; radius: 3; color: "#fff4b0" } }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 46; text: "×" + P.pct(k.d.mem); color: "#181a1e"; font.family: k.face; font.pixelSize: 15 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 64; text: "MEMORY"; color: "#181a1e"; font.family: k.face; font.pixelSize: 9 } }
        Item { width: 90; height: 80
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 8; text: k.gpu ? P.vram(k.d) : P.bytes(k.d.swapUsed, 1); color: "#181a1e"; font.family: k.face; font.pixelSize: 13 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 30; text: "CPU " + P.pct(k.d.cpu) + "%"; color: "#181a1e"; font.family: k.face; font.pixelSize: 13 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 64; text: k.gpu ? "VIDEO MEM" : "SWAP"; color: "#181a1e"; font.family: k.face; font.pixelSize: 9 } }
    }
    Timer { interval: 50; running: k.motion; repeat: true; onTriggered: k.t += 0.05 }
}
