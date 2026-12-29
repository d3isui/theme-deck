import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A coffin-shaped window onto the night sky. More stars come out as the processor works, the nebula
// glows brighter with graphics load, and a pink tide rises from the foot as memory fills.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#fce4f2"
    property color muted: "#ac8caa"
    property color accent: "#ff1e96"
    property color link: "#50e6dc"
    property color neutral; property color negative; property color positive
    property string face: "Tilt Neon"
    property date now: new Date()
    readonly property bool dark: text.r > 0.5
    implicitWidth: 320
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real gpu: v(d.gpu)
    property real twinkle: 0
    // the stars twinkle in small steps (about six a second), not a full-speed animation
    Timer { interval: 160; running: c.visible && c.motion; repeat: true; onTriggered: c.twinkle = (c.twinkle + 0.17) % 6.283 }
    onTwinkleChanged: sky.requestPaint()
    // fixed star positions (0..1 within the coffin's box), brightest first
    readonly property var field: {
        var out = [], s = 7
        function rnd() { s = (s * 9301 + 49297) % 233280; return s / 233280 }
        for (var i = 0; i < 90; i++) out.push([rnd(), rnd(), 0.6 + rnd() * 1.6, rnd()])
        return out
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Canvas {
            id: sky
            Layout.alignment: Qt.AlignHCenter
            width: 200; height: 330
            onPaint: {
                var g = getContext("2d"); g.reset()
                var W = width, H = height, cx = W / 2
                function coffin(inset) {
                    var w = W - 2 * inset, h = H - 2 * inset, x = inset, y = inset
                    g.beginPath()
                    g.moveTo(x + w * 0.22, y); g.lineTo(x + w * 0.78, y); g.lineTo(x + w, y + h * 0.24)
                    g.lineTo(x + w * 0.70, y + h); g.lineTo(x + w * 0.30, y + h); g.lineTo(x, y + h * 0.24); g.closePath()
                }
                // the velvet, the glow of the nebula, the tide of memory
                coffin(8); g.save(); g.clip()
                g.fillStyle = c.dark ? "#0c0712" : "#fbeff6"; g.fillRect(0, 0, W, H)
                var neb = g.createRadialGradient(cx * 0.8, H * 0.62, 4, cx, H * 0.55, H * 0.55)
                var k = 0.15 + 0.75 * c.gpu / 100
                neb.addColorStop(0, Qt.rgba(1, 1, 1, 0.55 * k)); neb.addColorStop(0.25, Qt.rgba(0.31, 0.9, 0.86, 0.45 * k))
                neb.addColorStop(0.6, Qt.rgba(1, 0.12, 0.59, 0.35 * k)); neb.addColorStop(1, Qt.rgba(1, 0.12, 0.59, 0))
                g.fillStyle = neb; g.fillRect(0, 0, W, H)
                var tide = H - 8 - (H - 16) * c.mem / 100
                g.fillStyle = Qt.rgba(1, 0.12, 0.59, c.dark ? 0.16 : 0.12); g.fillRect(0, tide, W, H)
                var lit = Math.round(c.field.length * (0.15 + 0.85 * c.cpu / 100))
                for (var i = 0; i < c.field.length; i++) {
                    var s = c.field[i], on = i < lit
                    var tw = 0.65 + 0.35 * Math.sin(c.twinkle + s[3] * 12)
                    g.fillStyle = s[3] < 0.15 ? "#50e6dc" : (s[3] < 0.3 ? "#ff1e96" : (c.dark ? "#ffffff" : "#9a2a6e"))
                    g.globalAlpha = on ? tw : 0.12
                    g.beginPath(); g.arc(12 + s[0] * (W - 24), 12 + s[1] * (H - 24), on ? s[2] : 0.6, 0, 2 * Math.PI); g.fill()
                }
                g.globalAlpha = 1; g.restore()
                // the double outline
                g.lineJoin = "miter"
                g.strokeStyle = "#ff1e96"; g.lineWidth = 4; coffin(4); g.stroke()
                g.lineWidth = 1.5; coffin(10); g.stroke()
            }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatTime(c.now, "hh:mm"); color: c.text; font.family: c.face; font.pixelSize: 48 }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(c.now, "dddd d MMMM").toLowerCase(); color: c.muted; font.family: c.face; font.pixelSize: 15 }
        GridLayout {
            Layout.fillWidth: true; Layout.topMargin: 6
            columns: 2; columnSpacing: 12; rowSpacing: 2
            Text { text: "stars · cpu"; color: c.muted; font.family: c.face; font.pixelSize: 14 }
            Text { Layout.alignment: Qt.AlignRight; text: P.pct(c.d.cpu) + "%"; color: c.text; font.family: c.face; font.pixelSize: 15 }
            Text { text: "tide · memory"; color: c.muted; font.family: c.face; font.pixelSize: 14 }
            Text { Layout.alignment: Qt.AlignRight; text: P.pct(c.d.mem) + "%"; color: c.text; font.family: c.face; font.pixelSize: 15 }
            Text { visible: P.hasGpu(c.d); text: "nebula · gpu"; color: c.muted; font.family: c.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(c.d); Layout.alignment: Qt.AlignRight; text: P.pct(c.d.gpu) + "%"; color: c.accent; font.family: c.face; font.pixelSize: 15 }
            Text { visible: P.hasGpu(c.d); text: "video memory"; color: c.muted; font.family: c.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(c.d); Layout.alignment: Qt.AlignRight; text: P.vram(c.d); color: c.link; font.family: c.face; font.pixelSize: 15 }
        }
    }
}
