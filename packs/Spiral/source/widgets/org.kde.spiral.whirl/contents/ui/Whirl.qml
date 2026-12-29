import QtQuick
import "../code/parse.js" as P

// A flat modernist poster in orange-red, black and white. A hypnotic spiral fills the middle and turns slowly while idle,
// with a small black silhouette tumbling into it; four concentric arcs around the spiral are drawn as far round as their
// readings — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card). The
// time is set in heavy black grotesque type along the top, and the readings run down the side in small capitals.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#121010"
    property color muted: "#6e645c"
    property color accent: "#e25028"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Darker Grotesque"
    property date now: new Date()
    property real t: 0
    implicitWidth: 440
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rings: [ v(d.cpu), v(d.mem), gpu ? v(d.gpu) : v(d.disk), gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0) ]
    onTChanged: sp.requestPaint()
    onRingsChanged: sp.requestPaint()

    Rectangle { anchors.fill: parent; color: "#e25028" }
    Canvas {
        id: sp; x: 60; y: 96; width: 320; height: 320
        onPaint: {
            var g = getContext("2d"); g.reset(); var c = 160
            g.fillStyle = "#f6f2ea"; g.beginPath(); g.arc(c, c, 118, 0, 2 * Math.PI); g.fill()
            g.save(); g.translate(c, c); g.rotate(s.t)
            g.strokeStyle = "#121010"; g.lineWidth = 7; g.lineCap = "round"; g.beginPath()
            for (var i = 0; i <= 300; i++) { var a = i / 300 * 5 * 2 * Math.PI, r = 110 * i / 300; if (i === 0) g.moveTo(0, 0); else g.lineTo(r * Math.cos(a), r * Math.sin(a)) }
            g.stroke(); g.restore()
            for (var k = 0; k < 4; k++) { var R = 126 + k * 9, f = s.rings[k] / 100
                g.strokeStyle = "rgba(18,16,16,0.2)"; g.lineWidth = 5; g.beginPath(); g.arc(c, c, R, 0, 2 * Math.PI); g.stroke()
                g.strokeStyle = k % 2 ? "#121010" : "#f6f2ea"; g.beginPath(); g.arc(c, c, R, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.005, f)); g.stroke() }
            var ph = (s.t * 0.25) % 1, fx = c + 60 * (1 - ph) * Math.cos(s.t * 2), fy = c - 90 * (1 - ph) + 20, sc = 1 - ph * 0.85
            g.save(); g.translate(fx, fy); g.rotate(s.t * 3); g.scale(sc, sc); g.fillStyle = "#121010"
            g.beginPath(); g.arc(0, -16, 6, 0, 2 * Math.PI); g.fill(); g.fillRect(-4, -10, 8, 16)
            g.lineWidth = 3; g.strokeStyle = "#121010"; g.beginPath(); g.moveTo(-4, -6); g.lineTo(-14, -14); g.moveTo(4, -6); g.lineTo(14, -2); g.moveTo(-2, 6); g.lineTo(-8, 18); g.moveTo(2, 6); g.lineTo(10, 16); g.stroke()
            g.restore()
        }
    }
    Text { x: 20; y: -6; text: Qt.formatTime(s.now, "h:mm"); color: "#121010"; font.family: s.face; font.weight: Font.Black; font.pixelSize: 96 }
    Text { anchors.right: parent.right; anchors.rightMargin: 20; y: 24; horizontalAlignment: Text.AlignRight; text: Qt.formatDate(s.now, "dddd\nd MMMM").toUpperCase(); color: "#f6f2ea"; font.family: s.face; font.weight: Font.ExtraBold; font.pixelSize: 20; lineHeight: 0.85 }
    Column { x: 16; anchors.bottom: parent.bottom; anchors.bottomMargin: 14; spacing: 0
        Repeater { model: [ ["CPU", P.pct(s.d.cpu) + "%"], ["MEM", P.pct(s.d.mem) + "%"], s.gpu ? ["GPU", P.pct(s.d.gpu) + "%"] : ["DISK", P.pct(s.d.disk) + "%"],
                            s.gpu ? ["VRAM", P.vram(s.d)] : ["SWAP", P.bytes(s.d.swapUsed, 1)] ]
            Text { text: modelData[0] + "  " + modelData[1]; color: index % 2 ? "#121010" : "#f6f2ea"; font.family: s.face; font.weight: Font.ExtraBold; font.pixelSize: 16 } } }
    Text { anchors.right: parent.right; anchors.rightMargin: 16; anchors.bottom: parent.bottom; anchors.bottomMargin: 14; text: "LOAD " + String(s.d.load || "0").split(" ")[0]; color: "#121010"; font.family: s.face; font.weight: Font.ExtraBold; font.pixelSize: 16 }
    Timer { interval: 50; running: s.motion; repeat: true; onTriggered: s.t += 0.02 }
}
