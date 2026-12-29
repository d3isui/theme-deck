import QtQuick
import "../code/parse.js" as P

// The ring of light: four quadrants around the clock, each lit green as far round as its reading — processor top right,
// memory bottom right, graphics load bottom left, video memory top left (disk and swap without a graphics card) — on a
// glossy white disc with a chrome rim. A soft glint travels round the ring while idle.
Item {
    id: q
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#202220"
    property color muted: "#70726e"
    property color accent: "#5cb21e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Signika"
    property date now: new Date()
    property real spin: 0
    implicitWidth: 420
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: q.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var quads: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    property var shown: [0, 0, 0, 0]
    onQuadsChanged: { var s = []; for (var i = 0; i < 4; i++) s.push(quads[i].f); shown = s; ring.requestPaint() }
    onSpinChanged: ring.requestPaint()

    Rectangle {   // the glossy disc
        id: disc
        anchors.centerIn: parent; width: 300; height: 300; radius: 150
        gradient: Gradient { GradientStop { position: 0; color: "#ffffff" } GradientStop { position: 0.55; color: "#eeeeec" } GradientStop { position: 1; color: "#d4d5d2" } }
        border.color: "#babcb8"; border.width: 2
    }
    Canvas {
        id: ring
        anchors.fill: disc
        onPaint: {
            var g = getContext("2d"); g.reset(); var c = width / 2, r = 124
            for (var i = 0; i < 4; i++) {
                var a0 = -Math.PI / 2 + i * Math.PI / 2 + 0.09, a1 = a0 + Math.PI / 2 - 0.18
                g.lineCap = "round"; g.lineWidth = 16
                g.strokeStyle = "#cfd1cc"; g.beginPath(); g.arc(c, c, r, a0, a1); g.stroke()
                var f = q.shown[i] / 100
                if (f > 0.005) {
                    g.strokeStyle = "rgba(92,178,30,0.25)"; g.lineWidth = 26; g.beginPath(); g.arc(c, c, r, a0, a0 + (a1 - a0) * f); g.stroke()
                    g.strokeStyle = "#5cb21e"; g.lineWidth = 16; g.beginPath(); g.arc(c, c, r, a0, a0 + (a1 - a0) * f); g.stroke()
                    g.strokeStyle = "rgba(255,255,255,0.5)"; g.lineWidth = 4; g.beginPath(); g.arc(c, c, r + 3, a0, a0 + (a1 - a0) * f); g.stroke()
                }
            }
            if (q.motion) {   // the travelling glint
                g.strokeStyle = "rgba(255,255,255,0.85)"; g.lineWidth = 6; g.lineCap = "round"
                g.beginPath(); g.arc(c, c, r, q.spin, q.spin + 0.22); g.stroke()
            }
            g.strokeStyle = "#e4e5e2"; g.lineWidth = 2; g.beginPath(); g.arc(c, c, 92, 0, 2 * Math.PI); g.stroke()
        }
    }
    Column {   // the clock in the middle
        anchors.centerIn: disc; spacing: -4
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatTime(q.now, "h:mm"); color: "#202220"; font.family: q.face; font.pixelSize: 58; font.weight: Font.Bold }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatDate(q.now, "ddd d MMM"); color: "#5a5c58"; font.family: q.face; font.pixelSize: 16 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; topPadding: 6; text: "up " + P.uptime(q.d.uptime); color: "#8a8c88"; font.family: q.face; font.pixelSize: 13 }
    }
    Repeater {   // the four readings, one by each quadrant
        model: q.quads
        Column {
            property bool east: index < 2
            property bool north: index === 0 || index === 3
            x: east ? q.width - width : 0; y: north ? 0 : q.height - height; width: 120
            Text { text: modelData.s; color: q.text; font.family: q.face; font.pixelSize: modelData.s.length > 6 ? 15 : 22; font.weight: Font.Bold
                   width: parent.width; horizontalAlignment: parent.east ? Text.AlignRight : Text.AlignLeft }
            Text { text: modelData.n; color: q.muted; font.family: q.face; font.pixelSize: 13
                   width: parent.width; horizontalAlignment: parent.east ? Text.AlignRight : Text.AlignLeft }
        }
    }
    Timer { interval: 70; running: q.motion; repeat: true; onTriggered: q.spin = (q.spin + 0.05) % (2 * Math.PI) }
}
