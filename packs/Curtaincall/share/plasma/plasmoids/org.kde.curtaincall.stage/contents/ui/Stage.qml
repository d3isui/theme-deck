import QtQuick
import "../code/parse.js" as P

// A little stage. Red velvet curtains are drawn back to either side and sway while idle; the floor is black-and-white
// checks; painted scenery — round bushes and a cloud on a stick — is bolted to the backdrop. Three bolted blocks hang in
// the air showing memory, graphics load and video memory used / total (disk and swap without a graphics card); a run
// meter of six arrows and a P fills with the processor; and the time is up in marquee bulbs on the top of the proscenium.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#241818"
    property color muted: "#826a60"
    property color accent: "#be1e28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bigshot One"
    property date now: new Date()
    property real sway: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    onSwayChanged: stage.requestPaint()

    Canvas {
        id: stage; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = s.sway
            g.fillStyle = "#78c8f0"; g.fillRect(0, 70, W, H - 70)   // backdrop
            g.fillStyle = "#f8f4e8"; g.strokeStyle = "#241818"; g.lineWidth = 3   // cloud on a stick
            g.fillRect(W / 2 + 70, 110, 3, 40)
            g.beginPath(); g.arc(W / 2 + 60, 110, 14, Math.PI * 0.5, Math.PI * 1.5); g.arc(W / 2 + 78, 100, 16, Math.PI, 0); g.arc(W / 2 + 96, 110, 14, Math.PI * 1.5, Math.PI * 0.5); g.closePath(); g.fill(); g.stroke()
            function bush(x, r) { g.fillStyle = "#58b848"; g.beginPath(); g.arc(x, 330, r, Math.PI, 0); g.fill(); g.stroke(); g.fillStyle = BOLT; g.beginPath(); g.arc(x, 330 - r * 0.6, 2, 0, 2 * Math.PI); g.fill() }
            var BOLT = "#241818"
            bush(110, 34); bush(150, 24); bush(W - 110, 30)
            for (var r = 0; r < 4; r++) for (var c = 0; c < W / 22 + 1; c++) { g.fillStyle = (r + c) % 2 ? "#241818" : "#f8f4e8"; g.fillRect(c * 22 - 4, 330 + r * 22, 22, 22) }
            function curtain(side) { var x0 = side < 0 ? 0 : W, dir = side < 0 ? 1 : -1, w = 64 + 6 * Math.sin(t * 1.3 + side)
                g.fillStyle = "#be1e28"; g.beginPath(); g.moveTo(x0, 40); g.lineTo(x0 + dir * (w + 30), 40)
                g.quadraticCurveTo(x0 + dir * w, 200, x0 + dir * (w + 10 + 4 * Math.sin(t * 2 + side)), H); g.lineTo(x0, H); g.closePath(); g.fill()
                g.strokeStyle = "rgba(90,0,10,0.45)"; g.lineWidth = 3
                for (var k = 1; k < 4; k++) { g.beginPath(); g.moveTo(x0 + dir * k * 18, 40); g.quadraticCurveTo(x0 + dir * (k * 16), 200, x0 + dir * (k * 17), H); g.stroke() }
                g.fillStyle = "#f0c446"; g.beginPath(); g.ellipse(x0 + dir * (w + 6) - 8, 210, 16, 10); g.fill() }
            curtain(-1); curtain(1)
            g.fillStyle = "#be1e28"; g.fillRect(0, 0, W, 58)   // valance
            for (var v = 0; v < W; v += 46) { g.beginPath(); g.moveTo(v, 58); g.quadraticCurveTo(v + 23, 84, v + 46, 58); g.fill() }
            g.fillStyle = "#f0c446"; for (var q = 0; q < W; q += 6) g.fillRect(q, 58 + 18 * Math.sin(Math.PI * ((q % 46) / 46)) * 0.95, 3, 6)
        }
    }
    Row {   // marquee bulbs + time
        anchors.horizontalCenter: parent.horizontalCenter; y: 6; spacing: 10
        Text { text: Qt.formatTime(s.now, "h:mm"); color: "#fff4c0"; font.family: s.face; font.pixelSize: 42; style: Text.Outline; styleColor: "#5a0a10" }
        Text { y: 22; text: Qt.formatDate(s.now, "ddd d MMM"); color: "#fff4c0"; font.family: s.face; font.pixelSize: 16 }
    }
    Row {
        anchors.horizontalCenter: parent.horizontalCenter; y: 150; spacing: 22
        Repeater { model: [ { c: "#f0963c", n: "MEM", t: P.pct(s.d.mem) + "%" }, s.gpu ? { c: "#5abedc", n: "GPU", t: P.pct(s.d.gpu) + "%" } : { c: "#5abedc", n: "DISK", t: P.pct(s.d.disk) + "%" },
                            s.gpu ? { c: "#6ebe50", n: "VRAM", t: P.vram(s.d) } : { c: "#6ebe50", n: "SWAP", t: P.bytes(s.d.swapUsed, 1) } ]
            Rectangle { width: 86; height: 86; radius: 6; color: "#241818"
                y: s.motion ? 4 * Math.sin(s.sway * 2 + index) : 0
                Rectangle { anchors.fill: parent; anchors.margins: 4; radius: 4; color: modelData.c
                    Rectangle { width: parent.width; height: 6; radius: 3; color: "white"; opacity: 0.35 } }
                Repeater { model: 4; Rectangle { width: 5; height: 5; radius: 2.5; color: "#241818"; x: index % 2 ? 72 : 9; y: index < 2 ? 9 : 72 } }
                Text { anchors.centerIn: parent; anchors.verticalCenterOffset: -6; text: modelData.t; color: "white"; font.family: s.face; font.pixelSize: modelData.t.length > 5 ? 13 : 22; style: Text.Outline; styleColor: "#241818" }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 56; text: modelData.n; color: "#241818"; font.family: s.face; font.pixelSize: 13 } } }
    }
    Rectangle {   // run meter
        anchors.horizontalCenter: parent.horizontalCenter; y: 268; width: 300; height: 40; radius: 6; color: "#241818"
        Row { x: 12; anchors.verticalCenter: parent.verticalCenter; spacing: 4
            Repeater { model: 6
                Canvas { width: 30; height: 22; property bool lit: (index + 1) * 100 / 7 <= s.cpu + 4; onLitChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = lit ? "#fff4c0" : "#5a4a40"; g.beginPath(); g.moveTo(4, 2); g.lineTo(20, 11); g.lineTo(4, 20); g.lineTo(10, 11); g.closePath(); g.fill() } } }
            Rectangle { width: 44; height: 26; radius: 13; color: s.cpu > 95 ? "#fff4c0" : "#5a4a40"
                Text { anchors.centerIn: parent; text: "P"; color: "#241818"; font.family: s.face; font.pixelSize: 18 } } }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 312; text: "processor " + P.pct(s.d.cpu) + "%  ·  load " + String(s.d.load || "0").split(" ")[0]; color: "#241818"; font.family: s.face; font.pixelSize: 13 }
    Timer { interval: 70; running: s.motion; repeat: true; onTriggered: s.sway += 0.04 }
}
