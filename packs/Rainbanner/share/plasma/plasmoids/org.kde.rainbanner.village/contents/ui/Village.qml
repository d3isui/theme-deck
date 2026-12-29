import QtQuick
import "../code/parse.js" as P

// A village in the rain, in black and white: thatched roofs, a palisade, mud. Four tall cloth banners stand on poles in
// front — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — each
// inked from the top down to its reading and snapping in the wind while idle. Rain lashes across. The time is brushed large
// with the date, load and uptime beside a red seal.
Item {
    id: v
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2e0d8"
    property color muted: "#8c8a82"
    property color accent: "#d2cec2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Grenze"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: v.now = new Date() }
    function val(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var banners: [ { n: "CPU", f: val(d.cpu), s: Math.round(val(d.cpu)) + "%" },
                                     { n: "MEM", f: val(d.mem), s: P.bytes(d.memUsed, 1) },
                                     gpu ? { n: "GPU", f: val(d.gpu), s: Math.round(val(d.gpu)) + "%" } : { n: "DISK", f: val(d.disk), s: Math.round(val(d.disk)) + "%" },
                                     gpu ? { n: "VRAM", f: val(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? val(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: sky.requestPaint()

    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = v.t
            var bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#6c6c68"); bg.addColorStop(0.5, "#3a3a38"); bg.addColorStop(1, "#1a1a19"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
            g.fillStyle = "#2a2a28"; for (var h = 0; h < 4; h++) { var hx = 30 + h * 110, hy = 200 - (h % 2) * 14
                g.beginPath(); g.moveTo(hx - 50, hy); g.lineTo(hx, hy - 46); g.lineTo(hx + 50, hy); g.closePath(); g.fill(); g.fillRect(hx - 36, hy, 72, 36) }
            g.fillStyle = "#141413"; for (var p = 0; p < 46; p++) g.fillRect(p * 10, 226 - (p * 7) % 10, 6, 30)
            g.fillStyle = "#222220"; g.fillRect(0, 252, W, H - 252)
            g.strokeStyle = "rgba(220,220,214,0.45)"; g.lineWidth = 1
            for (var i = 0; i < 120; i++) { var x = (i * 37 + t * 90) % (W + 60) - 30, y = ((t * 420 + i * 61) % (H + 40)) - 20; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 7, y + 22); g.stroke() }
        }
    }
    Text { x: 20; y: 8; text: Qt.formatTime(v.now, "HH:mm"); color: "#f0eee6"; font.family: v.face; font.weight: Font.Bold; font.pixelSize: 76 }
    Rectangle { x: 230; y: 24; width: 30; height: 30; radius: 2; color: "#b02820"
        Rectangle { anchors.fill: parent; anchors.margins: 4; color: "transparent"; border.color: "#f0e8dc"; border.width: 1 } }
    Column { x: 272; y: 20; spacing: 2
        Text { text: Qt.formatDate(v.now, "dddd d MMMM"); color: "#e2e0d8"; font.family: v.face; font.weight: Font.DemiBold; font.pixelSize: 17 }
        Text { text: "load " + String(v.d.load || "0").split(" ")[0] + " · held " + P.uptime(v.d.uptime); color: "#b4b2aa"; font.family: v.face; font.pixelSize: 14 } }
    Row {
        x: 34; y: 116; spacing: 30
        Repeater { model: v.banners
            Item { width: 80; height: 310
                Rectangle { x: 0; y: 0; width: 5; height: 310; color: "#4a3a28" }
                Rectangle { x: -4; y: 0; width: 60; height: 4; color: "#4a3a28" }
                Item { x: 5; y: 6; width: 52; height: 210
                    transform: Shear { xFactor: v.motion ? Math.sin(v.t * 2.4 + index) * 0.05 : 0 }
                    Rectangle { anchors.fill: parent; color: "#e8e4d8" }
                    Rectangle { width: parent.width; height: parent.height * modelData.f / 100; color: modelData.f > 85 ? "#8a2018" : "#1c1c1a"
                        Behavior on height { enabled: v.motion; NumberAnimation { duration: 700 } } }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 28; text: modelData.n; color: modelData.f > 88 ? "#f0eee6" : "#1c1c1a"; font.family: v.face; font.weight: Font.Bold; font.pixelSize: 18 } }
                Text { x: -6; y: 226; text: modelData.s; color: "#f0eee6"; font.family: v.face; font.weight: Font.DemiBold; font.pixelSize: modelData.s.length > 7 ? 13 : 20 } } }
    }
    Timer { interval: 60; running: v.motion; repeat: true; onTriggered: v.t += 0.06 }
}
