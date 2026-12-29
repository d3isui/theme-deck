import QtQuick
import "../code/parse.js" as P

// A huge pale moon over a black city of tiled rooftops and telegraph poles. Four paper lanterns hang on a sagging wire across
// the scene and glow from dark to warm as brightly as their readings — processor, memory, graphics load and video memory
// used / total (disk and swap without a graphics card) — swaying gently, with ash drifting up past the moon while idle. The
// time stands in tall thin white figures down the left, with the date, load and uptime below.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#eeece6"
    property color muted: "#8c8a86"
    property color accent: "#c81828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Six Caps"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lanterns: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                      { n: "MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                      gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                      gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: city.requestPaint()

    Canvas {
        id: city; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            g.fillStyle = "#0e0e12"; g.fillRect(0, 0, W, H)
            var mg = g.createRadialGradient(290, 160, 90, 290, 160, 190); mg.addColorStop(0, "rgba(246,240,220,0.18)"); mg.addColorStop(1, "rgba(246,240,220,0)"); g.fillStyle = mg; g.fillRect(0, 0, W, H)
            g.fillStyle = "#f4eedc"; g.beginPath(); g.arc(290, 160, 120, 0, Math.PI * 2); g.fill()
            g.fillStyle = "rgba(200,196,180,0.35)"; g.beginPath(); g.arc(250, 130, 22, 0, Math.PI * 2); g.fill(); g.beginPath(); g.arc(320, 200, 14, 0, Math.PI * 2); g.fill()
            g.fillStyle = "rgba(220,220,220,0.5)"; for (var a = 0; a < 26; a++) { var ax = (a * 59) % W + Math.sin(t + a) * 8, ay = H - ((t * 14 + a * 37) % H); g.fillRect(ax, ay, 2, 2) }
            g.fillStyle = "#08080a"
            var roofs = [[0, 330, 110], [96, 300, 120], [200, 318, 100], [290, 290, 90], [370, 312, 110]]
            for (var k = 0; k < roofs.length; k++) { var rx = roofs[k][0], ry = roofs[k][1], rw = roofs[k][2]
                g.beginPath(); g.moveTo(rx - 10, ry + 20); g.quadraticCurveTo(rx + rw / 2, ry - 18, rx + rw + 10, ry + 20); g.lineTo(rx + rw, ry + 26); g.lineTo(rx + rw, H); g.lineTo(rx, H); g.lineTo(rx, ry + 26); g.closePath(); g.fill() }
            g.fillRect(60, 150, 6, 200); g.fillRect(44, 164, 38, 4); g.fillRect(400, 140, 6, 200); g.fillRect(384, 154, 38, 4)
            g.strokeStyle = "#08080a"; g.lineWidth = 1.4; g.beginPath(); g.moveTo(63, 166); g.quadraticCurveTo(233, 230, 403, 156); g.stroke()
            g.beginPath(); g.moveTo(63, 176); g.quadraticCurveTo(233, 250, 403, 166); g.stroke()
        }
    }
    Repeater { model: r.lanterns
        Item { id: lan; property real pf: modelData.f; property real u: (index + 1) / 5
            x: 63 + 340 * u - 22; y: 166 + 4 * u * (1 - u) * 60 + (1 - 2 * u) * 5 * 0 - 4; width: 44; height: 90
            rotation: r.motion ? Math.sin(r.t * 1.2 + index) * 4 : 0; transformOrigin: Item.Top
            Rectangle { x: 21; y: 0; width: 2; height: 10; color: "#08080a" }
            Rectangle { x: 6; y: 10; width: 32; height: 44; radius: 14
                color: Qt.rgba(0.25 + 0.7 * lan.pf / 100, 0.12 + 0.5 * lan.pf / 100, 0.08 + 0.18 * lan.pf / 100, 1); border.color: "#08080a"; border.width: 2
                Repeater { model: 3; Rectangle { x: 2; y: 10 + index * 10; width: 28; height: 1; color: "#30000000" } } }
            Rectangle { x: 10; y: 8; width: 24; height: 4; color: "#08080a" } Rectangle { x: 10; y: 52; width: 24; height: 4; color: "#08080a" }
            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 60; width: 58; height: 40; color: "#d8080809"; border.color: "#c81828"; border.width: 1
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 1; text: modelData.n; color: "#eeece6"; font.family: r.face; font.pixelSize: 16; font.letterSpacing: 2 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 17; text: modelData.s; color: "#ffffff"; font.family: r.face; font.pixelSize: 22 } } } }
    Text { x: 16; y: 4; text: Qt.formatTime(r.now, "HH:mm"); color: "#eeece6"; font.family: r.face; font.pixelSize: 120 }
    Rectangle { x: 18; y: 144; width: 3; height: 18; color: "#c81828" }
    Text { x: 28; y: 142; text: Qt.formatDate(r.now, "dddd d MMMM").toUpperCase(); color: "#eeece6"; font.family: r.face; font.pixelSize: 20; font.letterSpacing: 3 }
    Text { x: 18; y: 404; text: ("LOAD " + String(r.d.load || "0").split(" ")[0] + "    AWAKE " + P.uptime(r.d.uptime)).toUpperCase(); color: "#8c8a86"; font.family: r.face; font.pixelSize: 20; font.letterSpacing: 3 }
    Timer { interval: 70; running: r.motion; repeat: true; onTriggered: r.t += 0.07 }
}
