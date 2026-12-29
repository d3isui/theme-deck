import QtQuick
import "../code/parse.js" as P

// The agent's gadget wristwatch, which is also the pause menu. A steel case on a black strap holds a green LCD face with
// the time in big segments and the date; two arcs hug the face, health on the left (memory headroom) and armour on the
// right (processor headroom); the LCD's lower line pages through graphics load, video memory used / total (disk and swap
// without a graphics card) and the load. A red laser dot sweeps the dial while idle, and the seconds tick.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e4d8"
    property color muted: "#8c887e"
    property color accent: "#d4b05a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bai Jamjuree"
    property date now: new Date()
    property int page: 0
    property real laser: 0
    implicitWidth: 440
    implicitHeight: 440
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    Timer { interval: 3000; running: true; repeat: true; onTriggered: w.page = (w.page + 1) % 3 }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var pages: [
        gpu ? ["GPU", P.pct(d.gpu) + "%"] : ["DSK", P.pct(d.disk) + "%"],
        gpu ? ["VRM", P.vram(d)] : ["SWP", P.bytes(d.swapUsed, 1)],
        ["LD", String(d.load || "0").split(" ")[0]] ]
    readonly property real health: 100 - v(d.mem)
    readonly property real armour: 100 - v(d.cpu)
    onHealthChanged: arcs.requestPaint()
    onArmourChanged: arcs.requestPaint()
    onLaserChanged: arcs.requestPaint()

    Rectangle { x: parent.width / 2 - 70; y: 0; width: 140; height: parent.height; radius: 10   // the strap
        gradient: Gradient { orientation: Gradient.Horizontal; GradientStop { position: 0; color: "#0c0c0e" } GradientStop { position: 0.5; color: "#26262a" } GradientStop { position: 1; color: "#0c0c0e" } }
        Repeater { model: 2; Column { y: index ? parent.height - 70 : 14; anchors.horizontalCenter: parent.horizontalCenter; spacing: 12
            Repeater { model: 3; Rectangle { width: 10; height: 10; radius: 5; color: "#050506"; border.color: "#3a3a3e" } } } } }
    Rectangle {   // the case
        id: watchCase; anchors.centerIn: parent; width: 340; height: 340; radius: 170
        gradient: Gradient { GradientStop { position: 0; color: "#e0e2e4" } GradientStop { position: 0.5; color: "#8a8e92" } GradientStop { position: 1; color: "#4a4e52" } }
        border.color: "#2a2c2e"; border.width: 2
        Rectangle { anchors.centerIn: parent; width: 306; height: 306; radius: 153; color: "#141416"; border.color: "#d4b05a"; border.width: 3 }
        Repeater { model: 4   // pushers
            Rectangle { width: 14; height: 26; radius: 3; color: "#9a9ea2"; border.color: "#3a3c3e"
                        x: index % 2 ? parent.width - 4 : -10; y: index < 2 ? 90 : 224 } }
    }
    Canvas {
        id: arcs; anchors.centerIn: parent; width: 300; height: 300
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = width / 2, cy = height / 2, R = 136
            for (var k = 0; k < 60; k++) { var a = k / 60 * 2 * Math.PI; g.fillStyle = k % 5 ? "rgba(212,176,90,0.35)" : "#d4b05a"
                var r0 = k % 5 ? 2 : 3; g.beginPath(); g.arc(cx + 146 * Math.cos(a), cy + 146 * Math.sin(a), r0 / 2 + 0.5, 0, 2 * Math.PI); g.fill() }
            g.lineCap = "butt"; g.lineWidth = 12
            g.strokeStyle = "#2a1414"; g.beginPath(); g.arc(cx, cy, R, Math.PI * 0.6, Math.PI * 1.4); g.stroke()
            g.strokeStyle = "#d22a24"; g.beginPath(); g.arc(cx, cy, R, Math.PI * 1.4 - Math.PI * 0.8 * w.health / 100, Math.PI * 1.4); g.stroke()
            g.strokeStyle = "#142028"; g.beginPath(); g.arc(cx, cy, R, -Math.PI * 0.4, Math.PI * 0.4); g.stroke()
            g.strokeStyle = "#3c8ce0"; g.beginPath(); g.arc(cx, cy, R, Math.PI * 0.4 - Math.PI * 0.8 * w.armour / 100, Math.PI * 0.4); g.stroke()
            var la = w.laser
            var lg = g.createRadialGradient(cx + 100 * Math.cos(la), cy + 100 * Math.sin(la), 0, cx + 100 * Math.cos(la), cy + 100 * Math.sin(la), 9)
            lg.addColorStop(0, "rgba(255,80,70,1)"); lg.addColorStop(1, "rgba(255,40,30,0)")
            if (w.motion) { g.fillStyle = lg; g.beginPath(); g.arc(cx + 100 * Math.cos(la), cy + 100 * Math.sin(la), 9, 0, 2 * Math.PI); g.fill() }
        }
    }
    Rectangle {   // the LCD
        anchors.centerIn: parent; width: 196; height: 128; radius: 8
        gradient: Gradient { GradientStop { position: 0; color: "#b4cc84" } GradientStop { position: 1; color: "#94ac68" } }
        border.color: "#2a2c20"; border.width: 3
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 4; text: Qt.formatTime(w.now, "hh:mm"); color: "#1a2410"; font.family: w.face; font.weight: Font.DemiBold; font.pixelSize: 52 }
        Text { anchors.right: parent.right; anchors.rightMargin: 10; y: 20; text: Qt.formatTime(w.now, "ss"); color: "#2a3818"; font.family: w.face; font.pixelSize: 14 }
        Rectangle { x: 10; y: 70; width: parent.width - 20; height: 1; color: "#2a3818"; opacity: 0.5 }
        Text { x: 12; y: 74; text: Qt.formatDate(w.now, "ddd dd.MM").toUpperCase(); color: "#2a3818"; font.family: w.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
        Text { anchors.right: parent.right; anchors.rightMargin: 12; y: 74; text: "CPU " + P.pct(w.d.cpu); color: "#2a3818"; font.family: w.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
        Text { x: 12; y: 96; text: w.pages[w.page][0] + "  " + w.pages[w.page][1]; color: "#1a2410"; font.family: w.face; font.weight: Font.DemiBold; font.pixelSize: 18 }
    }
    Text { x: parent.width / 2 - 160; y: parent.height / 2 + 132; text: "HEALTH"; color: "#d22a24"; font.family: w.face; font.weight: Font.DemiBold; font.pixelSize: 11; rotation: 40 }
    Text { x: parent.width / 2 + 110; y: parent.height / 2 + 132; text: "ARMOUR"; color: "#3c8ce0"; font.family: w.face; font.weight: Font.DemiBold; font.pixelSize: 11; rotation: -40 }
    Timer { interval: 50; running: w.motion; repeat: true; onTriggered: w.laser = (w.laser + 0.03) % (2 * Math.PI) }
}
