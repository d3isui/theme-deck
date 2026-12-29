import QtQuick
import "../code/parse.js" as P

// A box-art grid of comic panels in thick black borders and white gutters. The top panel is the clock over a sunset and
// palm silhouettes; a radar panel sweeps a little city map, with a green health line for the processor and a blue armour
// line for memory under it; bold flat panels carry graphics load, video memory used / total (disk and swap without a
// graphics card), the load and the uptime. The radar sweeps while idle.
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#0e0e10"
    property color muted: "#64605a"
    property color accent: "#d66414"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Ultra"
    property date now: new Date()
    property real sweep: 0
    implicitWidth: 460
    implicitHeight: 424
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    onSweepChanged: radar.requestPaint()

    component Panel: Rectangle { color: "#f4f0e8"; border.color: "#0e0e10"; border.width: 4; clip: true }

    Rectangle { anchors.fill: parent; color: "#ffffff" }   // the gutters
    Panel {   // the sunset clock
        x: 0; y: 0; width: parent.width; height: 128
        gradient: Gradient { GradientStop { position: 0; color: "#f8b040" } GradientStop { position: 0.6; color: "#ec6e78" } GradientStop { position: 1; color: "#6a3c8c" } }
        Canvas { anchors.fill: parent   // palms
                 onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#1a1020"
                            function palm(x, h) { g.fillRect(x, height - h, 4, h); for (var k = 0; k < 6; k++) { var a = Math.PI * (1.1 + k * 0.16)
                                g.beginPath(); g.moveTo(x + 2, height - h); g.quadraticCurveTo(x + 2 + 20 * Math.cos(a), height - h - 14, x + 2 + 34 * Math.cos(a), height - h + 10 * Math.sin(a) + 12); g.lineTo(x + 2, height - h + 4); g.fill() } }
                            palm(width - 70, 96); palm(width - 30, 70); palm(30, 58)
                            g.fillRect(0, height - 10, width, 10) } }
        Text { x: 70; y: 4; text: Qt.formatTime(f.now, "h:mm"); color: "white"; font.family: f.face; font.pixelSize: 72; style: Text.Outline; styleColor: "#0e0e10" }
        Text { x: 74; y: 92; text: Qt.formatDate(f.now, "dddd d MMM").toUpperCase(); color: "white"; font.family: f.face; font.pixelSize: 15; style: Text.Outline; styleColor: "#0e0e10" }
    }
    Panel {   // the radar
        x: 0; y: 136; width: 206; height: 180; color: "#20242a"
        Canvas {
            id: radar; x: 13; y: 8; width: 180; height: 124
            onPaint: {
                var g = getContext("2d"); g.reset(); var cx = width / 2, cy = height / 2, r = 58
                g.save(); g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.clip()
                g.fillStyle = "#2c3a2e"; g.fillRect(0, 0, width, height)
                g.strokeStyle = "#9aa48c"; g.lineWidth = 4
                g.beginPath(); g.moveTo(0, cy + 12); g.lineTo(width, cy - 6); g.stroke(); g.beginPath(); g.moveTo(cx - 20, 0); g.lineTo(cx + 10, height); g.stroke()
                g.lineWidth = 2; g.beginPath(); g.moveTo(cx + 30, 0); g.lineTo(cx + 40, height); g.stroke()
                var grd = g.createRadialGradient(cx, cy, 0, cx, cy, r); grd.addColorStop(0, "rgba(120,255,150,0.0)"); grd.addColorStop(1, "rgba(120,255,150,0.22)")
                g.fillStyle = grd; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, r, f.sweep - 0.7, f.sweep); g.closePath(); g.fill()
                g.restore()
                g.strokeStyle = "#0e0e10"; g.lineWidth = 4; g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.stroke()
                g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(cx, cy - 7); g.lineTo(cx + 5, cy + 5); g.lineTo(cx, cy + 2); g.lineTo(cx - 5, cy + 5); g.closePath(); g.fill()
            }
        }
        Column { x: 13; y: 138; spacing: 5
            Row { spacing: 6
                Rectangle { width: 120; height: 10; color: "#1a3a1a"; border.color: "#0e0e10"; border.width: 1
                    Rectangle { x: 1; y: 1; height: 8; width: (parent.width - 2) * f.v(f.d.cpu) / 100; color: "#5abe50" } }
                Text { anchors.verticalCenter: parent.verticalCenter; text: P.pct(f.d.cpu) + "% CPU"; color: "white"; font.family: f.face; font.pixelSize: 10 } }
            Row { spacing: 6
                Rectangle { width: 120; height: 10; color: "#1a2a3a"; border.color: "#0e0e10"; border.width: 1
                    Rectangle { x: 1; y: 1; height: 8; width: (parent.width - 2) * f.v(f.d.mem) / 100; color: "#5096e6" } }
                Text { anchors.verticalCenter: parent.verticalCenter; text: P.pct(f.d.mem) + "% MEM"; color: "white"; font.family: f.face; font.pixelSize: 10 } }
        }
    }
    Panel {
        x: 214; y: 136; width: 246; height: 86; color: "#3c9646"
        Text { x: 14; y: 2; text: f.gpu ? P.pct(f.d.gpu) + "%" : P.pct(f.d.disk) + "%"; color: "white"; font.family: f.face; font.pixelSize: 44; style: Text.Outline; styleColor: "#0e0e10" }
        Text { x: 16; y: 58; text: f.gpu ? "GRAPHICS" : "DISK"; color: "#0e0e10"; font.family: f.face; font.pixelSize: 13 }
    }
    Panel {
        x: 214; y: 230; width: 246; height: 86; color: "#ec6e78"
        Text { x: 14; y: 8; text: f.gpu ? P.vram(f.d) : P.bytes(f.d.swapUsed, 1); color: "white"; font.family: f.face; font.pixelSize: 26; style: Text.Outline; styleColor: "#0e0e10" }
        Text { x: 16; y: 58; text: f.gpu ? "VIDEO MEMORY" : "SWAP"; color: "#0e0e10"; font.family: f.face; font.pixelSize: 13 }
    }
    Panel {
        x: 0; y: 324; width: 226; height: 100; color: "#f48c28"
        Text { x: 14; y: 6; text: String(f.d.load || "0").split(" ")[0]; color: "white"; font.family: f.face; font.pixelSize: 46; style: Text.Outline; styleColor: "#0e0e10" }
        Text { x: 16; y: 70; text: "LOAD"; color: "#0e0e10"; font.family: f.face; font.pixelSize: 13 }
    }
    Panel {
        x: 234; y: 324; width: 226; height: 100; color: "#5096e6"
        Text { x: 14; y: 12; text: P.uptime(f.d.uptime).toUpperCase(); color: "white"; font.family: f.face; font.pixelSize: 24; style: Text.Outline; styleColor: "#0e0e10" }
        Text { x: 16; y: 70; text: "ON THE JOB"; color: "#0e0e10"; font.family: f.face; font.pixelSize: 13 }
    }
    Timer { interval: 60; running: f.motion; repeat: true; onTriggered: f.sweep = (f.sweep + 0.06) % (2 * Math.PI) }
}
