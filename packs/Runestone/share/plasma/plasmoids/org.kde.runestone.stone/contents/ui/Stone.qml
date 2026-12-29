import QtQuick
import "../code/parse.js" as P

// A standing stone carved with knotwork. The time is cut into its face in Germania One; four runes of the old alphabet
// glow cold blue as brightly as their readings — processor, memory, graphics load and video memory used / total (disk and
// swap without a graphics card) — and a blood-red rage meter fills with the system load. Snow drifts past while idle.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2e8ee"
    property color muted: "#8c9aa8"
    property color accent: "#8cc8ec"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Germania One"
    property date now: new Date()
    readonly property color frost: "#8cc8ec"
    implicitWidth: 440
    implicitHeight: 436
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var runes: [
        { g: "ᚠ", n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { g: "ᚱ", n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { g: "ᚲ", n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { g: "ᚲ", n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { g: "ᛉ", n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) }
            : { g: "ᛉ", n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Rectangle {   // the stone
        id: stone
        x: 20; y: 0; width: parent.width - 40; height: parent.height - 50; radius: 60
        gradient: Gradient { GradientStop { position: 0; color: "#7c8690" } GradientStop { position: 1; color: "#3a424a" } }
        border.color: "#1e2428"; border.width: 3
        Canvas {   // carved knotwork border and lichen
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(20,26,30,0.65)"; g.lineWidth = 3
                for (var x = 24; x + 16 <= width - 24; x += 16) { var y = height - 30
                    g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 8, y, x + 8, y + 12, x + 16, y + 12); g.stroke()
                    g.beginPath(); g.moveTo(x, y + 12); g.bezierCurveTo(x + 8, y + 12, x + 8, y, x + 16, y); g.stroke() }
                g.fillStyle = "rgba(160,176,120,0.35)"
                var spots = [[52, 44], [width - 80, 30], [38, 150], [width - 54, 170], [width / 2 + 60, 46]]
                for (var k = 0; k < spots.length; k++) { g.beginPath(); g.ellipse(spots[k][0], spots[k][1], 22 - k * 2, 11 - k); g.fill() }
            }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 26; text: Qt.formatTime(r.now, "h:mm"); color: "#1a2024"; font.family: r.face; font.pixelSize: 66
               style: Text.Raised; styleColor: "#9aa6b0" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 104; text: Qt.formatDate(r.now, "dddd, d MMMM"); color: "#20282c"; font.family: r.face; font.pixelSize: 16 }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter; y: 140; spacing: 10
            Repeater {
                model: r.runes
                Column {
                    width: 82; spacing: 4
                    Canvas {   // the rune, cut into the stone and glowing as brightly as its reading
                        width: 82; height: 92
                        property real glow: 0.2 + 0.8 * modelData.f / 100
                        Behavior on glow { enabled: r.motion; NumberAnimation { duration: 800 } }
                        onGlowChanged: requestPaint()
                        onPaint: {
                            var g = getContext("2d"); g.reset(); var c = width / 2, t = 14, b = height - 12
                            var strokes = {
                                "ᚠ": [[c - 10, t, c - 10, b], [c - 10, t + 16, c + 14, t], [c - 10, t + 36, c + 14, t + 20]],
                                "ᚱ": [[c - 12, t, c - 12, b], [c - 12, t, c + 12, t + 16], [c + 12, t + 16, c - 12, t + 32], [c - 12, t + 32, c + 14, b]],
                                "ᚲ": [[c + 12, t + 8, c - 12, t + 34], [c - 12, t + 34, c + 12, t + 60]],
                                "ᛉ": [[c, t, c, b], [c, t + 30, c - 18, t], [c, t + 30, c + 18, t]] }[modelData.g]
                            g.lineCap = "round"
                            g.strokeStyle = "#1e2428"; g.lineWidth = 9
                            for (var i = 0; i < strokes.length; i++) { var s = strokes[i]; g.beginPath(); g.moveTo(s[0], s[1]); g.lineTo(s[2], s[3]); g.stroke() }
                            g.shadowColor = "rgba(140,200,236," + glow + ")"; g.shadowBlur = 14 * glow
                            g.strokeStyle = Qt.rgba(0.55, 0.78, 0.93, glow); g.lineWidth = 5
                            for (var j = 0; j < strokes.length; j++) { var s2 = strokes[j]; g.beginPath(); g.moveTo(s2[0], s2[1]); g.lineTo(s2[2], s2[3]); g.stroke() }
                        }
                    }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#e8f2fa"; font.family: r.face; font.pixelSize: modelData.s.length > 6 ? 13 : 19 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#c0ccd6"; font.family: r.face; font.pixelSize: 12 }
                }
            }
        }
    }
    Item {   // the rage meter: system load
        x: 20; y: parent.height - 38; width: parent.width - 40; height: 30
        Text { x: 0; anchors.verticalCenter: parent.verticalCenter; text: "LOAD " + String(r.d.load || "0").split(" ")[0]; color: r.text; font.family: r.face; font.pixelSize: 15 }
        Rectangle { x: 92; anchors.verticalCenter: parent.verticalCenter; width: parent.width - 92; height: 12; color: "#2a1010"; border.color: "#5a1a1a"; border.width: 1
            Rectangle { x: 1; y: 1; height: 10; color: "#b01e1e"; width: Math.max(2, (parent.width - 2) * Math.min(1, parseFloat(String(r.d.load || "0").split(" ")[0]) / r.cores)) } }
    }
    Repeater {   // idle: snow
        model: 16
        Rectangle {
            id: flake; width: 3; height: 3; radius: 1.5; color: "white"; opacity: 0.8
            property real sx: (index * 61) % 440
            x: sx; y: -10; visible: r.motion
            SequentialAnimation { running: r.motion; loops: Animation.Infinite
                PauseAnimation { duration: (index * 523) % 5000 }
                ParallelAnimation { NumberAnimation { target: flake; property: "y"; from: -10; to: 440; duration: 7000 + (index * 311) % 3000 }
                                    NumberAnimation { target: flake; property: "x"; from: flake.sx; to: flake.sx - 40; duration: 7000 + (index * 311) % 3000 } } }
        }
    }
}
