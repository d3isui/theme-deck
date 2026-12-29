import QtQuick
import "../code/parse.js" as P

// The trunk of an old oak by a schoolyard fence on a hot afternoon. In its knothole lie small gifts left by someone unseen:
// a broken pocket watch whose hands still show the time, a ball of twine and two little carved figures. Leaves drift down
// while idle and heat shimmer hangs over the road. Along the fence, four pickets are whitewashed up to their readings —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — and the date,
// load and uptime are scratched into the bark.
Item {
    id: o
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#32261a"
    property color muted: "#806e56"
    property color accent: "#965a28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Goudy Bookletter 1911"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: o.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var pickets: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                     gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: air.requestPaint()

    Rectangle { anchors.fill: parent; radius: 3; gradient: Gradient { GradientStop { position: 0; color: "#e8d6a8" } GradientStop { position: 1; color: "#d2b880" } } }
    Rectangle {   // the trunk
        x: 18; y: 0; width: 200; height: 440; color: "#6e5036"
        Repeater { model: 14; Rectangle { x: 10 + (index * 37) % 180; y: (index * 61) % 420; width: 3; height: 40 + (index * 13) % 40; radius: 1.5; color: "#4e3622"; opacity: 0.7 } }
        Rectangle { x: 40; y: 70; width: 128; height: 150; radius: 64; color: "#2a1a0e"; border.color: "#4e3622"; border.width: 6
            Rectangle {   // pocket watch
                x: 18; y: 26; width: 70; height: 70; radius: 35; color: "#c8b48c"; border.color: "#8a7450"; border.width: 3
                Rectangle { anchors.fill: parent; anchors.margins: 6; radius: 29; color: "#f4eedc" }
                Rectangle { x: 33; y: 16; width: 4; height: 19; radius: 2; color: "#2a2016"; transformOrigin: Item.Bottom; rotation: (o.now.getHours() % 12 + o.now.getMinutes() / 60) * 30 }
                Rectangle { x: 34; y: 9; width: 2; height: 26; color: "#2a2016"; transformOrigin: Item.Bottom; rotation: o.now.getMinutes() * 6 }
                Rectangle { x: 20; y: 30; width: 30; height: 1; color: "#8a7450"; rotation: 38; opacity: 0.7 } }
            Rectangle { x: 70; y: 98; width: 30; height: 24; radius: 12; color: "#c8a070" }
            Rectangle { x: 26; y: 104; width: 14; height: 26; radius: 5; color: "#f0eadc" }
            Rectangle { x: 44; y: 108; width: 12; height: 22; radius: 4; color: "#f0eadc" }
        }
        Text { x: 22; y: 250; text: Qt.formatTime(o.now, "h:mm"); color: "#f0e4c8"; font.family: o.face; font.pixelSize: 52 }
        Text { x: 22; y: 312; text: Qt.formatDate(o.now, "dddd, MMMM d"); color: "#e0d0b0"; font.family: o.face; font.pixelSize: 16 }
        Text { x: 22; y: 336; text: "load " + String(o.d.load || "0").split(" ")[0]; color: "#d0bc98"; font.family: o.face; font.pixelSize: 14 }
        Text { x: 22; y: 356; text: "up " + P.uptime(o.d.uptime); color: "#d0bc98"; font.family: o.face; font.pixelSize: 14 }
    }
    Rectangle { x: 218; y: 250; width: 242; height: 8; color: "#b4a080" }
    Rectangle { x: 218; y: 340; width: 242; height: 8; color: "#b4a080" }
    Row {
        x: 230; y: 200; spacing: 14
        Repeater { model: o.pickets
            Column { spacing: 4
                Item { width: 42; height: 180
                    Canvas { anchors.fill: parent; property real f: modelData.f; onFChanged: requestPaint()
                        onPaint: { var g = getContext("2d"); g.reset(); g.beginPath(); g.moveTo(0, 180); g.lineTo(0, 16); g.lineTo(21, 0); g.lineTo(42, 16); g.lineTo(42, 180); g.closePath()
                            g.fillStyle = "#a48660"; g.fill(); g.save(); g.clip(); g.fillStyle = f > 85 ? "#f8e6d6" : "#f6f2e8"; g.fillRect(0, 180 - 180 * f / 100, 42, 180 * f / 100); g.restore() } } }
                Text { text: modelData.n; color: "#32261a"; font.family: o.face; font.pixelSize: 13 }
                Text { text: modelData.s; color: "#5a4630"; font.family: o.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 } } }
    }
    Canvas {
        id: air; anchors.fill: parent; visible: o.motion
        onPaint: { var g = getContext("2d"); g.reset(); var t = o.t
            for (var i = 0; i < 6; i++) { var ph = (t * 0.05 + i * 0.17) % 1, x = 180 + (i * 53) % 260 + Math.sin(t + i) * 20, y = ph * 440
                g.save(); g.translate(x, y); g.rotate(t + i); g.fillStyle = "rgba(140,110,50,0.8)"; g.beginPath(); g.ellipse(-5, -3, 10, 6); g.fill(); g.restore() } }
    }
    Timer { interval: 80; running: o.motion; repeat: true; onTriggered: o.t += 0.08 }
}
