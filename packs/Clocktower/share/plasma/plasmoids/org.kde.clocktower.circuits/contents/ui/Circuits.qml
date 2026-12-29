import QtQuick
import "../code/parse.js" as P

// A town-square clock tower at night with a real clock face, a neon 80s sky behind it, and every so often while idle a
// bolt of lightning cracks down onto it. In front, a stainless dashboard with three rows of glowing segment displays —
// red, green and amber — for the date and time, the load and the uptime, and a row of four bar meters for processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card).
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0e8f4"
    property color muted: "#9688aa"
    property color accent: "#ffb428"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kumar One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var bars: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DSK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real flash: motion ? Math.max(0, 1 - ((t % 9) / 0.5)) : 0
    readonly property var segs: [ { l: "DATE", s: Qt.formatDate(now, "MMM dd yyyy").toUpperCase(), c: "#ff3c32", g: "#3a0806" },
                                  { l: "TIME", s: Qt.formatTime(now, "hh:mm AP"), c: "#3ce65a", g: "#06300c" },
                                  { l: "UP", s: P.uptime(d.uptime).toUpperCase() + "  L" + String(d.load || "0").split(" ")[0], c: "#ffb428", g: "#3a2404" } ]
    onFlashChanged: sky.requestPaint()

    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, f = c.flash
            var gr = g.createLinearGradient(0, 0, 0, 220); gr.addColorStop(0, "#140c28"); gr.addColorStop(0.7, "#5a1a5a"); gr.addColorStop(1, "#f05a5a"); g.fillStyle = gr; g.fillRect(0, 0, W, 230)
            if (f > 0) { g.fillStyle = "rgba(255,250,220," + (f * 0.35).toFixed(2) + ")"; g.fillRect(0, 0, W, 230)
                g.strokeStyle = "rgba(255,240,150," + f.toFixed(2) + ")"; g.lineWidth = 3; g.beginPath(); g.moveTo(320, 0); g.lineTo(290, 40); g.lineTo(310, 46); g.lineTo(270, 90); g.lineTo(240, 70); g.stroke() }
            g.fillStyle = "#1a1220"; g.fillRect(170, 60, 120, 170); g.beginPath(); g.moveTo(160, 64); g.lineTo(230, 20); g.lineTo(300, 64); g.closePath(); g.fill()
            g.fillRect(0, 170, 170, 60); g.fillRect(290, 180, W - 290, 50)
            g.fillStyle = "rgba(255,210,120,0.6)"; for (var w = 0; w < 8; w++) g.fillRect(20 + w * 20, 186, 8, 12); for (var w2 = 0; w2 < 7; w2++) g.fillRect(304 + w2 * 22, 196, 8, 12)
        }
    }
    Item {   // the tower clock
        x: 190; y: 70; width: 80; height: 80
        Rectangle { anchors.fill: parent; radius: 40; color: "#f6f0dc"; border.color: "#c8a85a"; border.width: 3 }
        Repeater { model: 12; Rectangle { x: 39 + 31 * Math.sin(index * Math.PI / 6) - 1; y: 40 - 31 * Math.cos(index * Math.PI / 6) - 3; width: 2; height: 6; color: "#2a2228"; rotation: index * 30 } }
        Rectangle { x: 38; y: 18; width: 4; height: 22; radius: 2; color: "#2a2228"; transformOrigin: Item.Bottom; rotation: (c.now.getHours() % 12 + c.now.getMinutes() / 60) * 30 }
        Rectangle { x: 39; y: 10; width: 2; height: 30; color: "#2a2228"; transformOrigin: Item.Bottom; rotation: c.now.getMinutes() * 6 }
    }
    Rectangle {   // the dash
        x: 0; y: 232; width: parent.width; height: 208; color: "#8a8e96"
        gradient: Gradient { GradientStop { position: 0; color: "#b4b8c0" } GradientStop { position: 1; color: "#5a5e66" } }
        Column { x: 14; y: 12; spacing: 6
            Repeater { model: c.segs
                Row { spacing: 8
                    Text { width: 46; text: modelData.l; color: "#1a1a1e"; font.family: c.face; font.pixelSize: 13; anchors.verticalCenter: parent.verticalCenter }
                    Rectangle { width: 260; height: 34; radius: 2; color: "#101012"; border.color: "#2a2a2e"
                        Text { x: 8; anchors.verticalCenter: parent.verticalCenter; text: modelData.s; color: modelData.c; font.family: c.face; font.pixelSize: 21; style: Text.Outline; styleColor: modelData.g } } } }
        }
        Column { x: 346; y: 12; spacing: 6
            Repeater { model: c.bars
                Row { spacing: 4
                    Text { width: 30; text: modelData.n; color: "#1a1a1e"; font.family: c.face; font.pixelSize: 11; anchors.verticalCenter: parent.verticalCenter }
                    Row { spacing: 2; Repeater { id: segs; property real pf: modelData.f; model: 8; Rectangle { width: 7; height: 18; color: index < Math.round(segs.pf / 12.5) ? (index > 5 ? "#ff3c32" : "#ffb428") : "#2a2a2e" } } } } }
        }
        Row { x: 14; y: 136; spacing: 6
            Repeater { model: c.bars
                Rectangle { width: 104; height: 52; radius: 3; color: "#1a1a1e"
                    Text { x: 8; y: 4; text: modelData.n; color: "#ffb428"; font.family: c.face; font.pixelSize: 11 }
                    Text { x: 8; y: 20; text: modelData.s; color: "#f0e8f4"; font.family: c.face; font.pixelSize: modelData.s.length > 8 ? 13 : 20 } } }
        }
    }
    Timer { interval: 60; running: c.motion; repeat: true; onTriggered: c.t += 0.06 }
}
