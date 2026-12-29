import QtQuick
import "../code/parse.js" as P

// A great rose window set in the castle wall under a blood moon. Its eight petals of stained glass glow as brightly as
// the readings they hold — processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card), each given two petals — with candlelight flickering behind the glass. Below it, a gilt frame holds the
// time in blackletter, red and blue vital bars (memory headroom and processor headroom) and the load. Bats cross the moon
// while idle.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8deec"
    property color muted: "#9688a0"
    property color accent: "#d6ac50"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Grenze Gotisch"
    property date now: new Date()
    property real flick: 0
    implicitWidth: 440
    implicitHeight: 460
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var petals: [
        { c: "#6e3caa", f: v(d.cpu) }, { c: "#aa1428", f: v(d.mem) },
        { c: "#3250be", f: gpu ? v(d.gpu) : v(d.disk) }, { c: "#c89628", f: gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0) } ]
    onFlickChanged: win.requestPaint()
    onPetalsChanged: win.requestPaint()

    Rectangle { anchors.fill: parent; radius: 4; color: "#120c18"; border.color: "#6e5828"; border.width: 2 }
    Canvas {   // stone wall and blood moon
        anchors.fill: parent; anchors.margins: 2
        onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
                   var mg = g.createRadialGradient(W - 70, 60, 0, W - 70, 60, 60); mg.addColorStop(0, "rgba(220,60,60,0.95)"); mg.addColorStop(0.55, "rgba(170,20,40,0.6)"); mg.addColorStop(1, "rgba(170,20,40,0)")
                   g.fillStyle = mg; g.beginPath(); g.arc(W - 70, 60, 60, 0, 2 * Math.PI); g.fill()
                   g.strokeStyle = "rgba(90,70,100,0.35)"; g.lineWidth = 1
                   for (var y = 0; y < H; y += 22) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke()
                       for (var x = (y / 22) % 2 ? 0 : 30; x < W; x += 60) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 22); g.stroke() } } } }
    Canvas {
        id: win; anchors.horizontalCenter: parent.horizontalCenter; y: 14; width: 250; height: 250
        onPaint: {
            var g = getContext("2d"); g.reset(); var c = width / 2, R = 116
            g.fillStyle = "#0a0610"; g.beginPath(); g.arc(c, c, R, 0, 2 * Math.PI); g.fill()
            for (var k = 0; k < 8; k++) {
                var p = r.petals[k % 4], a = k / 8 * 2 * Math.PI - Math.PI / 2, lit = 0.25 + 0.75 * p.f / 100
                var fl = 0.9 + 0.1 * Math.sin(r.flick * 3 + k * 1.7)
                g.save(); g.translate(c, c); g.rotate(a)
                g.globalAlpha = lit * fl; g.fillStyle = p.c
                g.beginPath(); g.moveTo(22, 0); g.quadraticCurveTo(60, -36, 104, -14); g.quadraticCurveTo(112, 0, 104, 14); g.quadraticCurveTo(60, 36, 22, 0); g.closePath(); g.fill()
                g.globalAlpha = 0.35 * lit; g.fillStyle = "#ffffff"; g.beginPath(); g.ellipse(60, -14, 22, 8); g.fill()
                g.globalAlpha = 1; g.strokeStyle = "#d6ac50"; g.lineWidth = 3
                g.beginPath(); g.moveTo(22, 0); g.quadraticCurveTo(60, -36, 104, -14); g.quadraticCurveTo(112, 0, 104, 14); g.quadraticCurveTo(60, 36, 22, 0); g.closePath(); g.stroke()
                g.restore() }
            g.strokeStyle = "#d6ac50"; g.lineWidth = 6; g.beginPath(); g.arc(c, c, R, 0, 2 * Math.PI); g.stroke()
            g.lineWidth = 2; g.beginPath(); g.arc(c, c, R - 6, 0, 2 * Math.PI); g.stroke()
            var cg = g.createRadialGradient(c, c, 0, c, c, 22); cg.addColorStop(0, "#fff0c0"); cg.addColorStop(1, "#c89628")
            g.fillStyle = cg; g.beginPath(); g.arc(c, c, 20, 0, 2 * Math.PI); g.fill(); g.stroke()
        }
    }
    Canvas {   // bats
        id: bats; anchors.fill: parent; visible: r.motion
        property real t: r.flick
        onTChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#0a0610"
                   for (var i = 0; i < 4; i++) { var x = (r.flick * 40 + i * 120) % (width + 60) - 30, y = 40 + i * 14 + 10 * Math.sin(r.flick * 2 + i), w = 7 + 3 * Math.abs(Math.sin(r.flick * 9 + i))
                       g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x - w / 2, y - w, x - w, y - 1); g.quadraticCurveTo(x - w / 2, y - 2, x, y + 2)
                       g.quadraticCurveTo(x + w / 2, y - 2, x + w, y - 1); g.quadraticCurveTo(x + w / 2, y - w, x, y); g.fill() } } }
    Rectangle {   // gilt frame
        x: 24; y: 276; width: parent.width - 48; height: 170; color: "#1c1424"; border.color: "#d6ac50"; border.width: 3; radius: 2
        Rectangle { anchors.fill: parent; anchors.margins: 5; color: "transparent"; border.color: "#8a6e2a"; border.width: 1 }
        Text { x: 18; y: 4; text: Qt.formatTime(r.now, "h:mm"); color: "#f4e2be"; font.family: r.face; font.weight: Font.DemiBold; font.pixelSize: 56 }
        Text { anchors.right: parent.right; anchors.rightMargin: 18; y: 18; horizontalAlignment: Text.AlignRight; text: Qt.formatDate(r.now, "dddd\nd MMMM"); color: "#c8b4d8"; font.family: r.face; font.pixelSize: 18; lineHeight: 0.95 }
        Column { x: 18; y: 82; spacing: 8
            Repeater { model: [ { n: "HP", c: "#c81e32", f: 100 - r.v(r.d.mem), s: "memory " + P.pct(r.d.mem) + "%" }, { n: "MP", c: "#3c5ad2", f: 100 - r.v(r.d.cpu), s: "processor " + P.pct(r.d.cpu) + "%" } ]
                Row { spacing: 10
                    Text { width: 26; text: modelData.n; color: "#d6ac50"; font.family: r.face; font.weight: Font.DemiBold; font.pixelSize: 16; anchors.verticalCenter: parent.verticalCenter }
                    Rectangle { width: 200; height: 12; color: "#0a0610"; border.color: "#8a6e2a"; anchors.verticalCenter: parent.verticalCenter
                        Rectangle { x: 2; y: 2; height: 8; width: (parent.width - 4) * modelData.f / 100; color: modelData.c } }
                    Text { text: modelData.s; color: "#c8b4d8"; font.family: r.face; font.pixelSize: 14; anchors.verticalCenter: parent.verticalCenter } } } }
        Text { x: 18; y: 136; text: (r.gpu ? "graphics " + P.pct(r.d.gpu) + "%  ·  " + P.vram(r.d) : "disk " + P.pct(r.d.disk) + "%  ·  swap " + P.bytes(r.d.swapUsed, 1)) + "  ·  load " + String(r.d.load || "0").split(" ")[0]
               color: "#c8b4d8"; font.family: r.face; font.pixelSize: 15 }
    }
    Timer { interval: 60; running: r.motion; repeat: true; onTriggered: r.flick += 0.04 }
}
