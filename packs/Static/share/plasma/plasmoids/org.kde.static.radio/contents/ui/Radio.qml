import QtQuick
import "../code/parse.js" as P

// A pocket radio lying on a typewritten note, in a fog-bound town. The radio's tuning needle follows the processor along
// its dial; its speaker grille hisses with static that thickens with the load, crackling while idle; a small red light
// glows when the machine is busy. The note gives the time and date in typewriter type with the readings tapped out below
// — memory, graphics load, video memory used / total (disk and swap without a graphics card) and uptime. Fog drifts across.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#22201e"
    property color muted: "#6e6c68"
    property color accent: "#aa1414"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Courier Prime"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)
    readonly property real cpu: v(d.cpu)
    onTChanged: { grille.requestPaint(); fog.requestPaint() }

    Rectangle { anchors.fill: parent; color: "#8a8a86" }
    Rectangle {   // the note
        x: 20; y: 16; width: 250; height: 300; rotation: -2; antialiasing: true; color: "#e8e2d2"; border.color: "#b4ae9e"
        Column { x: 20; y: 18; spacing: 6; width: 210
            Text { text: Qt.formatTime(r.now, "h:mm AP"); color: "#22201e"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 40 }
            Text { text: Qt.formatDate(r.now, "dddd, MMMM d"); color: "#4a4844"; font.family: r.face; font.pixelSize: 14 }
            Rectangle { width: 200; height: 1; color: "#6e6c68" }
            Repeater { model: [ "memory ........ " + P.pct(r.d.mem) + "%", (r.gpu ? "graphics ...... " + P.pct(r.d.gpu) : "disk .......... " + P.pct(r.d.disk)) + "%",
                                r.gpu ? "video mem ..... " + P.vram(r.d) : "swap .......... " + P.bytes(r.d.swapUsed, 1), "processor ..... " + P.pct(r.d.cpu) + "%",
                                "load .......... " + String(r.d.load || "0").split(" ")[0], "awake ......... " + P.uptime(r.d.uptime) ]
                Text { text: modelData; color: "#2a2826"; font.family: r.face; font.pixelSize: 13 } }
            Item { width: 1; height: 8 }
            Text { width: 200; wrapMode: Text.WordWrap; text: r.loadF > 60 ? "Something is close." : "It's quiet. For now."; color: "#7a1c14"; font.family: r.face; font.italic: true; font.pixelSize: 14 }
        }
    }
    Rectangle {   // the radio
        x: 236; y: 150; width: 204; height: 270; radius: 10; rotation: 4; antialiasing: true; color: "#3a3632"; border.color: "#1a1816"; border.width: 3
        Canvas {
            id: grille; x: 16; y: 16; width: 172; height: 140
            onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#1e1c1a"; g.fillRect(0, 0, width, height)
                for (var y = 6; y < height; y += 9) for (var x = 6; x < width; x += 9) { g.fillStyle = "#0a0908"; g.beginPath(); g.arc(x, y, 3, 0, 2 * Math.PI); g.fill() }
                var dens = 30 + 500 * r.loadF / 100
                for (var i = 0; i < dens; i++) { var s = (i * 7919 + Math.floor(r.t * 40) * 104729) % 9973
                    g.fillStyle = "rgba(220,220,210," + (0.15 + (s % 5) / 10) + ")"; g.fillRect(s % width, (s * 13) % height, 2, 1) } } }
        Rectangle {   // tuning dial
            x: 16; y: 170; width: 172; height: 38; color: "#d8d0b8"; border.color: "#1a1816"
            Repeater { model: 17; Rectangle { x: 6 + index * 10; y: index % 4 ? 26 : 20; width: 1; height: index % 4 ? 8 : 14; color: "#3a3632" } }
            Text { x: 6; y: 2; text: "54   70   90   110   140"; color: "#3a3632"; font.family: r.face; font.pixelSize: 10 }
            Rectangle { x: 6 + (parent.width - 12) * r.cpu / 100; y: 2; width: 2; height: 34; color: "#aa1414"
                Behavior on x { enabled: r.motion; NumberAnimation { duration: 600 } } } }
        Rectangle { x: 20; y: 222; width: 12; height: 12; radius: 6; color: r.cpu > 50 ? "#e62820" : "#4a1410"; border.color: "#1a1816" }
        Text { x: 40; y: 220; text: "TUNE · CPU " + P.pct(r.d.cpu) + "%"; color: "#c8c0b0"; font.family: r.face; font.pixelSize: 11 }
        Rectangle { x: 150; y: 216; width: 32; height: 32; radius: 16; color: "#5a5650"; border.color: "#1a1816"; border.width: 2
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 3; width: 3; height: 10; color: "#1a1816" } }
    }
    Canvas {   // fog
        id: fog; anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
            for (var k = 0; k < 5; k++) { var fx = ((r.t * (6 + k * 3) + k * 140) % (W + 320)) - 160, fy = 60 + k * 80
                var fg = g.createRadialGradient(fx, fy, 0, fx, fy, 170); fg.addColorStop(0, "rgba(220,220,214,0.4)"); fg.addColorStop(1, "rgba(220,220,214,0)")
                g.fillStyle = fg; g.fillRect(fx - 170, fy - 170, 340, 340) } } }
    Timer { interval: 70; running: r.motion; repeat: true; onTriggered: r.t += 0.05 }
}
