import QtQuick
import "../code/parse.js" as P

// A silent-picture title card: black, in a thin double frame with corner flourishes, the time lettered in the middle and
// the date below like a caption. Under it a strip of film runs sideways while idle, each frame a meter — processor, memory,
// graphics load and video memory used / total (disk and swap without a graphics card) — with its reading. Gentle nitrate
// flicker, dust specks and a scratch drift across while idle.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e6de"
    property color muted: "#929088"
    property color accent: "#c4c4be"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Della Respira"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var frames: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "Video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real flick: motion ? 0.93 + 0.07 * Math.sin(t * 23) * Math.sin(t * 7.3) : 1
    onTChanged: grain.requestPaint()

    Rectangle { anchors.fill: parent; color: "#0c0c0b"; radius: 2 }
    Item {   // the card
        x: 14; y: 14; width: parent.width - 28; height: 250; opacity: r.flick
        Rectangle { anchors.fill: parent; color: "#131312"; border.color: "#c4c4be"; border.width: 1 }
        Rectangle { anchors.fill: parent; anchors.margins: 6; color: "transparent"; border.color: "#c4c4be"; border.width: 1; opacity: 0.55 }
        Repeater { model: 4
            Canvas { width: 26; height: 26; x: index % 2 ? parent.width - 32 : 6; y: index < 2 ? 6 : parent.height - 32; rotation: [0, 90, 270, 180][index]
                onPaint: { var g = getContext("2d"); g.strokeStyle = "#c4c4be"; g.lineWidth = 1; g.beginPath(); g.moveTo(2, 22); g.quadraticCurveTo(2, 2, 22, 2); g.stroke()
                           g.beginPath(); g.arc(8, 8, 2.4, 0, Math.PI * 2); g.stroke() } } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 34; text: Qt.formatTime(r.now, "h:mm"); color: "#ecebe2"; font.family: r.face; font.pixelSize: 96 }
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 158; width: 120; height: 1; color: "#c4c4be"; opacity: 0.7 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 170; text: Qt.formatDate(r.now, "dddd, the d") + " of " + Qt.formatDate(r.now, "MMMM"); color: "#c8c6bc"; font.family: r.face; font.pixelSize: 19 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 204; text: "awake " + P.uptime(r.d.uptime) + "  ·  load " + String(r.d.load || "0").split(" ")[0]; color: "#929088"; font.family: r.face; font.pixelSize: 13 }
    }
    Item {   // the film strip
        x: 0; y: 284; width: parent.width; height: 122; clip: true
        Rectangle { anchors.fill: parent; color: "#1c1a18" }
        Row { x: 6 - (r.motion ? (r.t * 6) % 12 : 0); y: 4; spacing: 6; Repeater { model: 44; Rectangle { width: 6; height: 8; radius: 1; color: "#3a3632" } } }
        Row { x: 6 - (r.motion ? (r.t * 6) % 12 : 0); y: parent.height - 12; spacing: 6; Repeater { model: 44; Rectangle { width: 6; height: 8; radius: 1; color: "#3a3632" } } }
        Row {
            x: 12; y: 16; spacing: 8
            Repeater { model: r.frames
                Rectangle { width: (r.width - 48) / 4; height: 90; color: "#0e0e0d"; border.color: "#5a5650"
                    Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 3; x: 3; width: parent.width - 6; height: (parent.height - 6) * modelData.f / 100; color: "#d8d6cc"; opacity: 0.22
                        Behavior on height { enabled: r.motion; NumberAnimation { duration: 700 } } }
                    Text { x: 8; y: 6; text: modelData.n; color: "#b6b4aa"; font.family: r.face; font.pixelSize: 13 }
                    Text { x: 8; y: 30; text: modelData.s; color: "#ecebe2"; font.family: r.face; font.pixelSize: modelData.s.length > 8 ? 15 : 26 } } }
        }
    }
    Canvas {
        id: grain; anchors.fill: parent; visible: r.motion
        onPaint: { var g = getContext("2d"); g.reset(); var t = r.t
            g.fillStyle = "rgba(240,238,228,0.5)"
            for (var i = 0; i < 14; i++) { var x = (Math.sin(t * 13 + i * 7) * 0.5 + 0.5) * width, y = (Math.cos(t * 11 + i * 3) * 0.5 + 0.5) * height; g.fillRect(x, y, 1.4, 1.4) }
            var sx = (t * 9) % width; g.fillStyle = "rgba(230,228,220,0.12)"; g.fillRect(sx, 0, 1, 270) }
    }
    Timer { interval: 80; running: r.motion; repeat: true; onTriggered: r.t += 0.08 }
}
