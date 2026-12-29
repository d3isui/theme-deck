import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A VHS box about never logging off. The time is in mint brush script with spaced magenta capitals underneath; a dark
// helmet visor reflects a glowing beige computer whose screen shows the readings; lightning cracks across the void,
// harder and more often the busier the processor is; and an orange sticker shows the "posting speed".
Item {
    id: f
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f4eefa"
    property color muted: "#b4a0d2"
    property color accent: "#5af0b4"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Yellowtail"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    property int zap: 0
    Timer { interval: Math.max(300, 1600 - f.v(f.d.cpu) * 13); running: f.visible && f.motion; repeat: true; onTriggered: { f.zap++; sky.requestPaint() } }
    readonly property var rows: [
        ["CPU", P.pct(d.cpu) + "%"], ["MEM", P.pct(d.mem) + "%"]
    ].concat(P.hasGpu(d) ? [["GPU", P.pct(d.gpu) + "%"], ["VRAM", P.vram(d).replace(/\.0G/g, "G")]] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Item {
            Layout.fillWidth: true; implicitHeight: 250
            Canvas {
                id: sky; anchors.fill: parent
                onPaint: {
                    var g = getContext("2d"); g.reset(); var W = width, H = height, cx = W / 2, cy = 120
                    var bg = g.createRadialGradient(cx, cy, 10, cx, cy, 260); bg.addColorStop(0, "#5a2a8a"); bg.addColorStop(1, "#120820")
                    g.fillStyle = bg; g.fillRect(0, 0, W, H)
                    var seed = 11 + f.zap; function r() { seed = (seed * 16807) % 2147483647; return seed / 2147483647 }
                    g.lineCap = "round"
                    for (var i = 0; i < 46; i++) { var a = r() * 2 * Math.PI, r0 = 60 + r() * 40, r1 = r0 + 30 + r() * 120; g.strokeStyle = "rgba(220,230,255," + (0.15 + r() * 0.4) + ")"; g.lineWidth = 1 + r() * 1.5
                        g.beginPath(); g.moveTo(cx + r0 * Math.cos(a), cy + r0 * Math.sin(a)); g.lineTo(cx + r1 * Math.cos(a), cy + r1 * Math.sin(a)); g.stroke() }
                    var bolts = 1 + Math.round(f.v(f.d.cpu) / 30)
                    for (var b = 0; b < bolts; b++) { var x = r() < 0.5 ? 10 + r() * 80 : W - 90 + r() * 80, y = 10 + r() * 40
                        g.strokeStyle = "rgba(240,70,220,0.5)"; g.lineWidth = 5; g.beginPath(); g.moveTo(x, y); for (var k = 0; k < 5; k++) { x += (r() - 0.5) * 30; y += 18; g.lineTo(x, y) } g.stroke()
                        g.strokeStyle = "#e6eeff"; g.lineWidth = 1.8; g.stroke() }
                    // the helmet and its visor
                    g.fillStyle = "#1a1424"; g.beginPath(); g.ellipse(cx - 96, cy - 90, 192, 190); g.fill()
                    g.strokeStyle = "#c8c8d8"; g.lineWidth = 3; g.stroke()
                    var vg = g.createLinearGradient(0, cy - 40, 0, cy + 60); vg.addColorStop(0, "#2a1e4a"); vg.addColorStop(1, "#0e0a18")
                    g.fillStyle = vg; g.beginPath(); g.moveTo(cx - 80, cy - 20); g.quadraticCurveTo(cx, cy - 70, cx + 80, cy - 20); g.lineTo(cx + 70, cy + 50); g.quadraticCurveTo(cx, cy + 74, cx - 70, cy + 50); g.closePath(); g.fill()
                    g.strokeStyle = "rgba(255,255,255,0.6)"; g.lineWidth = 3; g.beginPath(); g.moveTo(cx - 64, cy - 30); g.quadraticCurveTo(cx - 20, cy - 56, cx + 30, cy - 50); g.stroke()
                    g.fillStyle = "#ece2c4"; g.fillRect(cx - 62, cy - 26, 124, 76)
                    g.fillStyle = "#0e2a2e"; g.fillRect(cx - 55, cy - 20, 110, 60)
                    g.fillStyle = "#5af0b4"; g.font = "bold 11px monospace"
                    for (var j = 0; j < f.rows.length; j++) g.fillText(f.rows[j][0] + " " + f.rows[j][1].replace(" / ", "/"), cx - 51, cy - 4 + j * 14)
                }
            }
            Rectangle {   // the sticker
                x: 14; y: 150; width: 84; height: 84; radius: 42; color: "#f0a028"; rotation: -12
                Column { anchors.centerIn: parent
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: "POSTING"; color: "#120a1c"; font.pixelSize: 11; font.bold: true }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: "SPEED"; color: "#120a1c"; font.pixelSize: 11; font.bold: true }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: P.pct(f.d.cpu) + "%"; color: "#120a1c"; font.pixelSize: 18; font.bold: true } }
            }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatTime(f.now, "h:mm"); color: "#5af0b4"; style: Text.Outline; styleColor: "#1a0e2c"; font.family: f.face; font.pixelSize: 64 }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(f.now, "dddd").toUpperCase().split("").join(" "); color: "#f046dc"; font.pixelSize: 16; font.bold: true; font.letterSpacing: 4 }
    }
}
