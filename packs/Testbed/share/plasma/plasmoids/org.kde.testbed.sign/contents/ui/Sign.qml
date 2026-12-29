import QtQuick
import "../code/parse.js" as P

// The sign at the door of a test room. A big room number is the hour and minute, a progress rule under it fills with
// the processor, and a row of ten little pictograms lights black as each tenth of memory is used. Two openings sit at the
// foot — blue for graphics load and orange for video memory used / total (disk and swap without a graphics card) — with
// their rims turning while idle, and the sign's light flickers now and then.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#18181a"
    property color muted: "#6e7072"
    property color accent: "#1e78dc"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Red Hat Display"
    property date now: new Date()
    property real spin: 0
    property real lightOn: 1
    implicitWidth: 440
    implicitHeight: 460
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real memF: v(d.mem)

    Rectangle {   // the sign: backlit panel
        anchors.fill: parent; radius: 4; color: Qt.rgba(0.96 * s.lightOn + 0.6 * (1 - s.lightOn), 0.965 * s.lightOn + 0.6 * (1 - s.lightOn), 0.96 * s.lightOn + 0.6 * (1 - s.lightOn), 1)
        border.color: "#9a9c9c"; border.width: 2
        Rectangle { anchors.fill: parent; anchors.margins: 8; color: "transparent"; border.color: "#d0d2d2"; border.width: 1 }
    }
    Text { x: 26; y: 8; text: Qt.formatTime(s.now, "hh"); color: "#18181a"; font.family: s.face; font.weight: Font.Medium; font.pixelSize: 120 }
    Text { x: 26 + 150; y: 8; text: "/" + Qt.formatTime(s.now, "mm"); color: "#9a9c9e"; font.family: s.face; font.weight: Font.Medium; font.pixelSize: 120 }
    Rectangle { x: 26; y: 160; width: parent.width - 52; height: 3; color: "#d0d2d2"
        Rectangle { height: 3; width: parent.width * s.v(s.d.cpu) / 100; color: "#18181a"; Behavior on width { enabled: s.motion; NumberAnimation { duration: 500 } } } }
    Text { x: 26; y: 170; text: Qt.formatDate(s.now, "dddd d MMMM").toLowerCase() + "  ·  processor " + P.pct(s.d.cpu) + "%"; color: "#6e7072"; font.family: s.face; font.weight: Font.Medium; font.pixelSize: 14 }
    Row {   // pictograms
        x: 26; y: 204; spacing: 6
        Repeater { model: 10
            Rectangle { width: 33; height: 33; radius: 3; color: (index + 1) * 10 <= s.memF + 5 ? "#18181a" : "#e2e4e4"
                Canvas { anchors.fill: parent; property bool lit: (index + 1) * 10 <= s.memF + 5; onLitChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = lit ? "#f4f6f6" : "#a8aaaa"; g.strokeStyle = g.fillStyle; g.lineWidth = 2.5; var c = 16.5
                        switch (index % 5) {
                        case 0: g.fillRect(c - 7, c - 7, 14, 14); break                                                    // a cube
                        case 1: g.beginPath(); g.moveTo(c, c - 9); g.quadraticCurveTo(c + 8, c + 2, c, c + 8); g.quadraticCurveTo(c - 8, c + 2, c, c - 9); g.fill(); break   // a drop
                        case 2: g.beginPath(); g.arc(c, c - 5, 3, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.moveTo(c, c - 2); g.lineTo(c, c + 4); g.lineTo(c - 4, c + 9); g.moveTo(c, c + 4); g.lineTo(c + 4, c + 9); g.moveTo(c - 5, c); g.lineTo(c + 5, c); g.stroke(); break   // a figure
                        case 3: g.beginPath(); g.moveTo(c - 8, c + 6); g.lineTo(c - 2, c - 2); g.lineTo(c + 2, c + 2); g.lineTo(c + 8, c - 7); g.stroke(); break   // a bounce
                        default: g.beginPath(); g.arc(c, c, 7, 0, 2 * Math.PI); g.stroke(); g.beginPath(); g.moveTo(c, c - 4); g.lineTo(c, c + 1); g.stroke(); g.fillRect(c - 1.25, c + 3, 2.5, 2.5) } } } } }
    }
    Text { x: 26; y: 242; text: "memory " + P.pct(s.d.mem) + "%  ·  load " + String(s.d.load || "0").split(" ")[0] + "  ·  up " + P.uptime(s.d.uptime); color: "#6e7072"; font.family: s.face; font.weight: Font.Medium; font.pixelSize: 13 }
    Repeater {   // the two openings
        model: [ { c: "#288cf0", f: s.gpu ? s.v(s.d.gpu) : s.v(s.d.disk), n: s.gpu ? "graphics" : "disk", t: s.gpu ? P.pct(s.d.gpu) + "%" : P.pct(s.d.disk) + "%" },
                 { c: "#fa8c1e", f: s.gpu ? s.v(P.vramPct(s.d)) : (Number(s.d.swapTotal) > 0 ? s.v(100 * s.d.swapUsed / s.d.swapTotal) : 0), n: s.gpu ? "video memory" : "swap", t: s.gpu ? P.vram(s.d) : P.bytes(s.d.swapUsed, 1) } ]
        Item { x: index ? 236 : 36; y: 272; width: 170; height: 170
            Canvas { anchors.fill: parent; property real sp: s.spin; property real f: modelData.f; onSpChanged: requestPaint(); onFChanged: requestPaint()
                onPaint: { var g = getContext("2d"); g.reset(); var cx = 52, cy = 80
                    g.fillStyle = "#1a1a1c"; g.beginPath(); g.ellipse(cx - 40, cy - 70, 80, 140); g.fill()
                    var fill = g.createRadialGradient(cx, cy, 0, cx, cy, 70); fill.addColorStop(0, "rgba(255,255,255,0.0)"); fill.addColorStop(1, modelData.c)
                    g.save(); g.beginPath(); g.ellipse(cx - 40, cy - 70, 80, 140); g.clip()
                    g.globalAlpha = 0.25 + 0.75 * f / 100; g.fillStyle = fill; g.fillRect(cx - 40, cy + 70 - 140 * f / 100, 80, 140 * f / 100); g.restore(); g.globalAlpha = 1
                    for (var k = 0; k < 14; k++) { var a = k / 14 * 2 * Math.PI + sp, w = 3 + 2 * Math.sin(k * 2 + sp * 3)
                        g.strokeStyle = modelData.c; g.lineWidth = w; g.beginPath(); g.ellipse(cx - 40, cy - 70, 80, 140)
                        g.beginPath(); g.moveTo(cx + 40 * Math.cos(a), cy + 70 * Math.sin(a)); g.lineTo(cx + 40 * Math.cos(a + 0.3), cy + 70 * Math.sin(a + 0.3)); g.stroke() }
                    g.strokeStyle = modelData.c; g.lineWidth = 3; g.beginPath(); g.ellipse(cx - 40, cy - 70, 80, 140); g.stroke() } }
            Column { x: 102; y: 56
                Text { text: modelData.t; color: "#18181a"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: modelData.t.length > 6 ? 13 : 22 }
                Text { text: modelData.n; color: "#6e7072"; font.family: s.face; font.weight: Font.Medium; font.pixelSize: 12 } } }
    }
    Timer { interval: 50; running: s.motion; repeat: true; onTriggered: s.spin += 0.04 }
    Timer { interval: 9000; running: s.motion; repeat: true
            onTriggered: flick.start() }
    SequentialAnimation { id: flick
        NumberAnimation { target: s; property: "lightOn"; to: 0.75; duration: 60 } NumberAnimation { target: s; property: "lightOn"; to: 1; duration: 80 }
        NumberAnimation { target: s; property: "lightOn"; to: 0.85; duration: 50 } NumberAnimation { target: s; property: "lightOn"; to: 1; duration: 120 } }
}
