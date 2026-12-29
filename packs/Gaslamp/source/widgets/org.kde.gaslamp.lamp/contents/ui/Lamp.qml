import QtQuick
import "../code/parse.js" as P

// A street corner on the night of the hunt. Gothic spires stand black against a huge pale moon; a gas lamp on an iron post
// burns amber and flickers, throwing a pool of light on wet cobbles; fog drifts across while idle. A thin health bar (memory
// headroom) and stamina bar (processor headroom) hang top-left as in the hunter's view, and an engraved plaque bottom-right
// counts the night's tallies — graphics load, video memory used / total (disk and swap without a graphics card), load.
Item {
    id: l
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2dcce"
    property color muted: "#8c867a"
    property color accent: "#f0aa50"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cormorant SC"
    property date now: new Date()
    property real flick: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: l.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    onFlickChanged: scene.requestPaint()

    Rectangle { anchors.fill: parent; radius: 2; color: "#16161c"; border.color: "#3c3a38"; border.width: 1; clip: true
        Canvas {
            id: scene; anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, f = 0.85 + 0.15 * Math.sin(l.flick * 7) * Math.sin(l.flick * 3.3)
                var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#22242e"); sky.addColorStop(1, "#3a3a40"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
                var mg = g.createRadialGradient(W - 120, 100, 0, W - 120, 100, 160); mg.addColorStop(0, "rgba(240,234,210,0.95)"); mg.addColorStop(0.6, "rgba(232,226,200,0.85)"); mg.addColorStop(0.62, "rgba(232,226,200,0.2)"); mg.addColorStop(1, "rgba(232,226,200,0)")
                g.fillStyle = mg; g.beginPath(); g.arc(W - 120, 100, 160, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#0c0c10"   // spires
                var sp = [[20, 230, 18], [70, 150, 22], [120, 200, 14], [200, 110, 26], [250, 180, 16], [320, 130, 20], [380, 210, 14], [420, 160, 24]]
                g.beginPath(); g.moveTo(0, H)
                for (var i = 0; i < sp.length; i++) { var x = sp[i][0] * W / 460, top = sp[i][1], w = sp[i][2]
                    g.lineTo(x - w, 290); g.lineTo(x - w, top + 40); g.lineTo(x - w / 2, top + 30); g.lineTo(x, top); g.lineTo(x + w / 2, top + 30); g.lineTo(x + w, top + 40); g.lineTo(x + w, 290) }
                g.lineTo(W, 290); g.lineTo(W, H); g.closePath(); g.fill()
                g.fillStyle = "#18181c"; g.fillRect(0, 300, W, H - 300)   // cobbles
                g.strokeStyle = "rgba(90,90,96,0.5)"; g.lineWidth = 1
                for (var r = 0; r < 8; r++) for (var c = 0; c < 16; c++) { g.beginPath(); g.ellipse(c * 30 + (r % 2) * 15 - 8, 304 + r * 18, 26, 14); g.stroke() }
                var lx = 96, ly = 196
                var pool = g.createRadialGradient(lx, 330, 0, lx, 330, 150); pool.addColorStop(0, "rgba(240,170,80," + 0.45 * f + ")"); pool.addColorStop(1, "rgba(240,170,80,0)")
                g.fillStyle = pool; g.fillRect(0, 240, W, H - 240)
                var halo = g.createRadialGradient(lx, ly, 0, lx, ly, 90); halo.addColorStop(0, "rgba(255,200,110," + 0.55 * f + ")"); halo.addColorStop(1, "rgba(255,200,110,0)")
                g.fillStyle = halo; g.beginPath(); g.arc(lx, ly, 90, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#08080a"; g.fillRect(lx - 3, ly + 18, 6, 150); g.fillRect(lx - 10, ly + 160, 20, 10)   // post
                g.fillStyle = "rgba(255,206,120," + f + ")"; g.beginPath(); g.moveTo(lx - 12, ly - 16); g.lineTo(lx + 12, ly - 16); g.lineTo(lx + 9, ly + 16); g.lineTo(lx - 9, ly + 16); g.closePath(); g.fill()
                g.strokeStyle = "#08080a"; g.lineWidth = 3; g.stroke(); g.beginPath(); g.moveTo(lx, ly - 16); g.lineTo(lx, ly + 16); g.stroke()
                g.fillStyle = "#08080a"; g.beginPath(); g.moveTo(lx - 16, ly - 16); g.lineTo(lx, ly - 30); g.lineTo(lx + 16, ly - 16); g.closePath(); g.fill()
                for (var k = 0; k < 3; k++) { var fx = ((l.flick * (10 + k * 6) + k * 170) % (W + 300)) - 150   // fog
                    var fg = g.createRadialGradient(fx, 300 + k * 30, 0, fx, 300 + k * 30, 150); fg.addColorStop(0, "rgba(190,192,186,0.16)"); fg.addColorStop(1, "rgba(190,192,186,0)")
                    g.fillStyle = fg; g.fillRect(fx - 150, 200 + k * 30, 300, 200) }
            }
        }
    }
    Column { x: 16; y: 14; spacing: 5   // health / stamina
        Rectangle { width: 230; height: 9; color: "#2a0a0c"; border.color: "#5a4a40"
            Rectangle { x: 1; y: 1; height: 7; width: (parent.width - 2) * (100 - l.v(l.d.mem)) / 100; color: "#9a1418" } }
        Rectangle { width: 170; height: 6; color: "#101a10"; border.color: "#5a4a40"
            Rectangle { x: 1; y: 1; height: 4; width: (parent.width - 2) * (100 - l.v(l.d.cpu)) / 100; color: "#4a7a3a" } }
        Text { text: "memory " + P.pct(l.d.mem) + "%  ·  processor " + P.pct(l.d.cpu) + "%"; color: "#c8c0b0"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 13 } }
    Text { anchors.right: parent.right; anchors.rightMargin: 18; y: 10; text: Qt.formatTime(l.now, "h:mm"); color: "#1a1a1e"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 62 }
    Text { anchors.right: parent.right; anchors.rightMargin: 20; y: 78; text: Qt.formatDate(l.now, "dddd d MMMM"); color: "#2a2a30"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 16 }
    Rectangle {   // plaque
        anchors.right: parent.right; anchors.rightMargin: 14; anchors.bottom: parent.bottom; anchors.bottomMargin: 14; width: 220; height: 92
        color: "#c0141416"; border.color: "#8a8680"; border.width: 1
        Rectangle { anchors.fill: parent; anchors.margins: 3; color: "transparent"; border.color: "#4a4844"; border.width: 1 }
        Column { x: 14; y: 8; spacing: 1
            Repeater { model: [ [l.gpu ? "graphics" : "disk", l.gpu ? P.pct(l.d.gpu) + "%" : P.pct(l.d.disk) + "%"],
                                [l.gpu ? "video memory" : "swap", l.gpu ? P.vram(l.d) : P.bytes(l.d.swapUsed, 1)],
                                ["load", String(l.d.load || "0").split(" ")[0]] ]
                Row { spacing: 8
                    Text { width: 96; text: modelData[0]; color: "#a8a094"; font.family: l.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
                    Text { text: modelData[1]; color: "#f0e6d0"; font.family: l.face; font.weight: Font.Bold; font.pixelSize: 18 } } } }
    }
    Timer { interval: 70; running: l.motion; repeat: true; onTriggered: l.flick += 0.05 }
}
