import QtQuick
import "../code/parse.js" as P

// An ancient tablet. Its screen shows a compass strip, the time, and a contour map with three glowing waypoints for
// memory, graphics load and video memory used / total (disk and swap without a graphics card); a green stamina-style
// wheel in the corner fills with the processor. While idle a sensor ping ripples out across the map and the compass
// drifts.
Item {
    id: t
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2f0ee"
    property color muted: "#82aaac"
    property color accent: "#56d4f2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Philosopher"
    property date now: new Date()
    property real heading: 0
    readonly property color cyan: "#56d4f2"
    readonly property color orange: "#f2963c"
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property var pins: [
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", x: 96, y: 236 },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", x: 300, y: 196 } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", x: 300, y: 196 },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), x: 210, y: 316 }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), x: 210, y: 316 }
    ]
    onCpuChanged: wheel.requestPaint()
    onHeadingChanged: compass.requestPaint()

    Rectangle {   // the tablet
        anchors.fill: parent; radius: 22; color: "#0e1c20"; border.color: "#2a4a50"; border.width: 3
        Rectangle { anchors.fill: parent; anchors.margins: 10; radius: 14; color: "#132a30"; border.color: t.cyan; border.width: 1; opacity: 1
            Canvas {   // contour lines
                id: topo; anchors.fill: parent; anchors.topMargin: 110
                onPaint: {
                    var g = getContext("2d"); g.reset(); var W = width, H = height
                    var hills = [[110, 120, 90], [330, 80, 110], [240, 230, 70]]
                    for (var k = 0; k < hills.length; k++) {
                        for (var r = 12; r < hills[k][2]; r += 14) {
                            g.strokeStyle = "rgba(86,212,242," + (0.08 + 0.12 * (1 - r / hills[k][2])) + ")"; g.lineWidth = 1
                            g.beginPath()
                            for (var a = 0; a <= 2 * Math.PI + 0.01; a += 0.15) {
                                var rr = r * (1 + 0.18 * Math.sin(a * 3 + k + r * 0.05))
                                var x = hills[k][0] + rr * Math.cos(a) * 1.4, y = hills[k][1] + rr * Math.sin(a) * 0.8
                                if (a === 0) g.moveTo(x, y); else g.lineTo(x, y)
                            }
                            g.stroke()
                        }
                    }
                }
            }
        }
        Canvas {   // the compass strip
            id: compass; x: 24; y: 18; width: parent.width - 48; height: 22
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width
                g.strokeStyle = "rgba(86,212,242,0.5)"; g.fillStyle = "#56d4f2"; g.font = "12px 'Philosopher'"; g.textAlign = "center"
                for (var deg = -180; deg <= 540; deg += 15) {
                    var x = W / 2 + (deg - t.heading) * 1.6
                    if (x < 0 || x > W) continue
                    var major = deg % 90 === 0
                    g.beginPath(); g.moveTo(x, major ? 2 : 8); g.lineTo(x, 14); g.stroke()
                    if (major) g.fillText(["N", "E", "S", "W"][(((deg / 90) % 4) + 4) % 4], x, 22)
                }
                g.fillStyle = "#f2963c"; g.beginPath(); g.moveTo(W / 2 - 5, 0); g.lineTo(W / 2 + 5, 0); g.lineTo(W / 2, 6); g.closePath(); g.fill()
            }
        }
        Text { x: 26; y: 40; text: Qt.formatTime(t.now, "h:mm"); color: "#e2f6f8"; font.family: t.face; font.pixelSize: 56; font.weight: Font.Bold }
        Text { x: 30; y: 100; text: Qt.formatDate(t.now, "dddd, d MMMM"); color: "#82c8d4"; font.family: t.face; font.pixelSize: 15 }
        Item {   // the stamina-style wheel, filled with the processor
            x: parent.width - 120; y: 46; width: 90; height: 90
            Canvas {
                id: wheel; anchors.fill: parent
                onPaint: {
                    var g = getContext("2d"); g.reset(); var c = width / 2, r = 36
                    g.lineWidth = 12; g.strokeStyle = "rgba(255,255,255,0.12)"; g.beginPath(); g.arc(c, c, r, 0, 2 * Math.PI); g.stroke()
                    g.strokeStyle = t.cpu > 85 ? "#f2963c" : "#7ce05a"; g.lineCap = "butt"
                    g.beginPath(); g.arc(c, c, r, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, t.cpu / 100)); g.stroke()
                    g.strokeStyle = "#0e1c20"; g.lineWidth = 2
                    for (var i = 0; i < 5; i++) { var a = -Math.PI / 2 + i * 2 * Math.PI / 5; g.beginPath(); g.moveTo(c + (r - 7) * Math.cos(a), c + (r - 7) * Math.sin(a)); g.lineTo(c + (r + 7) * Math.cos(a), c + (r + 7) * Math.sin(a)); g.stroke() }
                }
            }
            Text { anchors.centerIn: parent; text: P.pct(t.d.cpu) + "%"; color: "#e2f6f8"; font.family: t.face; font.pixelSize: 17; font.weight: Font.Bold }
            Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.top: parent.bottom; text: "processor"; color: "#82c8d4"; font.family: t.face; font.pixelSize: 12 }
        }
        Repeater {   // the waypoints
            model: t.pins
            Item {
                x: modelData.x; y: modelData.y
                Rectangle {   // the sensor ping
                    id: ping; anchors.centerIn: marker; width: 20; height: 20; radius: 10; color: "transparent"; border.color: t.cyan; border.width: 2; opacity: 0
                    SequentialAnimation { running: t.motion; loops: Animation.Infinite
                        PauseAnimation { duration: 1200 * index }
                        ParallelAnimation { NumberAnimation { target: ping; property: "scale"; from: 1; to: 4; duration: 1600 }
                                            NumberAnimation { target: ping; property: "opacity"; from: 0.8; to: 0; duration: 1600 } }
                        PauseAnimation { duration: 3600 - 1200 * index } }
                }
                Rectangle { id: marker; width: 26; height: 26; radius: 7; rotation: 45; color: "#132a30"; border.color: modelData.f > 85 ? t.orange : t.cyan; border.width: 2
                            Rectangle { anchors.centerIn: parent; width: 10; height: 10; radius: 2; color: modelData.f > 85 ? t.orange : t.cyan } }
                Column { x: 34; y: -6
                    Text { text: modelData.s; color: "#e2f6f8"; font.family: t.face; font.pixelSize: modelData.s.length > 6 ? 15 : 20; font.weight: Font.Bold }
                    Text { text: modelData.n; color: "#82c8d4"; font.family: t.face; font.pixelSize: 12 } }
            }
        }
    }
    Timer { interval: 120; running: t.motion; repeat: true; onTriggered: t.heading = 25 * Math.sin(Date.now() / 9000) }
}
