import QtQuick
import "../code/parse.js" as P

// A gold-framed pause screen. Up top, a sun-and-moon dial that turns with the hour beside the clock in Uncial Antiqua.
// Below, the processor as a row of heart containers filling by quarters, memory as a green magic meter, graphics load as
// a gem counter and video memory used / total as a blue meter (disk and swap without a graphics card). The dial turns
// slowly while idle.
Item {
    id: z
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ece8d6"
    property color muted: "#a0a096"
    property color accent: "#d6aa3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Uncial Antiqua"
    property date now: new Date()
    property real spin: 0
    readonly property color gold: "#d6aa3c"
    implicitWidth: 460
    implicitHeight: 400
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: z.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property var third: gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) }
    readonly property var fourth: gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) }
                                      : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    onCpuChanged: hearts.requestPaint()
    onSpinChanged: dial.requestPaint()
    onNowChanged: dial.requestPaint()

    Rectangle {   // the pause screen
        anchors.fill: parent; radius: 8; color: "#141a24"; border.color: z.gold; border.width: 3
        Rectangle { anchors.fill: parent; anchors.margins: 7; radius: 4; color: "transparent"; border.color: "#8c6418"; border.width: 1 }
        Canvas {   // the sun-and-moon dial: the hour turns it, idle nudges it
            id: dial; x: 20; y: 16; width: 120; height: 72
            onPaint: {
                var g = getContext("2d"); g.reset(); var c = width / 2, b = height - 4, r = 54
                g.fillStyle = "#0e2a1a"; g.beginPath(); g.arc(c, b, r, Math.PI, 2 * Math.PI); g.fill()
                g.strokeStyle = "#d6aa3c"; g.lineWidth = 2; g.beginPath(); g.arc(c, b, r, Math.PI, 2 * Math.PI); g.stroke()
                var hr = z.now.getHours() + z.now.getMinutes() / 60, ang = Math.PI + (hr / 24) * 2 * Math.PI + z.spin
                function body(a, sun) {
                    var x = c + (r - 14) * Math.cos(a), y = b + (r - 14) * Math.sin(a)
                    if (y > b - 2) return
                    g.fillStyle = sun ? "#ffd04a" : "#e4e8f4"; g.beginPath(); g.arc(x, y, 9, 0, 2 * Math.PI); g.fill()
                    if (!sun) { g.fillStyle = "#0e2a1a"; g.beginPath(); g.arc(x + 4, y - 2, 8, 0, 2 * Math.PI); g.fill() }
                }
                body(ang, true); body(ang + Math.PI, false)
                g.fillStyle = "#d6aa3c"; g.fillRect(c - r, b - 1, 2 * r, 3)
            }
        }
        Text { x: 156; y: 8; text: Qt.formatTime(z.now, "h:mm"); color: "#f4e2a8"; font.family: z.face; font.pixelSize: 58 }
        Text { x: 160; y: 72; text: Qt.formatDate(z.now, "dddd, d MMMM"); color: "#b8b49c"; font.family: z.face; font.pixelSize: 14 }

        Text { x: 22; y: 112; text: "processor  " + P.pct(z.d.cpu) + "%"; color: "#ece8d6"; font.family: z.face; font.pixelSize: 14 }
        Canvas {   // ten heart containers, filling by quarters
            id: hearts; x: 20; y: 134; width: parent.width - 40; height: 40
            onPaint: {
                var g = getContext("2d"); g.reset(); var n = 10, s = 15, step = (width - 4) / n, quarters = Math.round(z.cpu / 100 * n * 4)
                function heart(cx, cy) { g.beginPath(); g.moveTo(cx, cy + s * 0.9); g.bezierCurveTo(cx - s * 1.4, cy, cx - s * 0.9, cy - s, cx, cy - s * 0.35)
                                         g.bezierCurveTo(cx + s * 0.9, cy - s, cx + s * 1.4, cy, cx, cy + s * 0.9); g.closePath() }
                for (var i = 0; i < n; i++) {
                    var cx = step * (i + 0.5) + 2, cy = 20
                    heart(cx, cy); g.fillStyle = "#3a1418"; g.fill()
                    var q = Math.max(0, Math.min(4, quarters - i * 4))
                    if (q > 0) { g.save(); heart(cx, cy); g.clip(); g.fillStyle = "#e23434"
                                 if (q >= 4) g.fillRect(cx - s * 1.5, cy - s * 1.2, s * 3, s * 2.4)
                                 else { g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, s * 2, -Math.PI / 2, -Math.PI / 2 + q * Math.PI / 2); g.closePath(); g.fill() }
                                 g.restore() }
                    heart(cx, cy); g.strokeStyle = "#f6e6c0"; g.lineWidth = 1.6; g.stroke()
                }
            }
        }
        Column {
            x: 22; y: 190; width: parent.width - 44; spacing: 14
            Item {   // the magic meter
                width: parent.width; height: 40
                Text { text: "memory  " + P.pct(z.d.mem) + "%"; color: "#ece8d6"; font.family: z.face; font.pixelSize: 14 }
                Rectangle { y: 20; width: parent.width; height: 18; radius: 9; color: "#0c120e"; border.color: z.gold; border.width: 2
                    Rectangle { x: 3; y: 3; height: 12; radius: 6; color: "#3cc86e"; width: Math.max(6, (parent.width - 6) * z.v(z.d.mem) / 100)
                                Behavior on width { enabled: z.motion; NumberAnimation { duration: 600 } } } }
            }
            Row {   // the gem counter
                spacing: 12
                Canvas { width: 24; height: 34; onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#3cc86e"; g.strokeStyle = "#0e3a1a"; g.lineWidth = 1.5
                    g.beginPath(); g.moveTo(12, 1); g.lineTo(22, 10); g.lineTo(22, 24); g.lineTo(12, 33); g.lineTo(2, 24); g.lineTo(2, 10); g.closePath(); g.fill(); g.stroke()
                    g.fillStyle = "rgba(255,255,255,0.45)"; g.beginPath(); g.moveTo(12, 5); g.lineTo(17, 10); g.lineTo(12, 14); g.lineTo(7, 10); g.closePath(); g.fill() } }
                Text { anchors.verticalCenter: parent.verticalCenter; text: ("00" + Math.round(z.third.f)).slice(-3); color: "#f4f0e0"; font.family: z.face; font.pixelSize: 30 }
                Text { anchors.verticalCenter: parent.verticalCenter; text: z.third.n; color: "#a0a096"; font.family: z.face; font.pixelSize: 14 }
            }
            Item {   // a blue meter for the fourth reading
                width: parent.width; height: 40
                Text { text: z.fourth.n + "  " + z.fourth.s; color: "#ece8d6"; font.family: z.face; font.pixelSize: 14 }
                Rectangle { y: 20; width: parent.width; height: 18; radius: 9; color: "#0c0e16"; border.color: z.gold; border.width: 2
                    Rectangle { x: 3; y: 3; height: 12; radius: 6; color: "#4a8ae8"; width: Math.max(6, (parent.width - 6) * z.fourth.f / 100)
                                Behavior on width { enabled: z.motion; NumberAnimation { duration: 600 } } } }
            }
        }
    }
    Timer { interval: 100; running: z.motion; repeat: true; onTriggered: z.spin = 0.06 * Math.sin(Date.now() / 4000) }
}
