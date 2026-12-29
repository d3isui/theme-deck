import QtQuick
import "../code/parse.js" as P

// A grimy basement under a flickering fluorescent tube. In the middle, a bar of pink soap with the time carved into it.
// Around it, catalogue-style labels on thin leader lines name the readings like flat-pack furniture — processor, memory,
// graphics load, video memory used / total (disk and swap without a graphics card), load and uptime — and the tube above
// flickers more the busier the processor. Every so often, a single frame of something else flashes by while idle.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dee2d6"
    property color muted: "#848c7c"
    property color accent: "#f096aa"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cutive Mono"
    property date now: new Date()
    property real t: 0
    property bool flash: false
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property real tube: (s.motion && Math.sin(t * 13) * Math.sin(t * 7.1) > 0.92 - 0.5 * cpu / 100) ? 0.35 : 1

    Rectangle { anchors.fill: parent; color: "#22261e"
        Repeater { model: 12; Rectangle { x: (index * 83) % 440; y: (index * 59) % 400; width: 30 + index * 7 % 40; height: 10 + index % 4 * 6; radius: 6; color: "#1a1d16"; opacity: 0.6 } } }
    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 12; width: 300; height: 10; radius: 5; color: Qt.rgba(0.85, 0.96, 0.82, s.tube)
        Rectangle { anchors.centerIn: parent; width: 340; height: 60; radius: 30; color: Qt.rgba(0.82, 0.94, 0.78, 0.12 * s.tube); z: -1 } }
    Rectangle {   // the soap
        id: soap; anchors.centerIn: parent; anchors.verticalCenterOffset: 6; width: 220; height: 130; radius: 40
        gradient: Gradient { GradientStop { position: 0; color: "#f8b8c8" } GradientStop { position: 1; color: "#d8849c" } }
        border.color: "#b46478"; border.width: 2
        Rectangle { anchors.centerIn: parent; width: 186; height: 98; radius: 30; color: "transparent"; border.color: "#e898ac"; border.width: 2 }
        Text { anchors.centerIn: parent; anchors.verticalCenterOffset: -8; text: Qt.formatTime(s.now, "HH:mm"); color: "#c86c84"; font.family: s.face; font.pixelSize: 54; style: Text.Sunken; styleColor: "#ffd8e2" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 22; text: Qt.formatDate(s.now, "ddd dd MMM").toUpperCase(); color: "#c86c84"; font.family: s.face; font.pixelSize: 13; style: Text.Sunken; styleColor: "#ffd8e2" }
    }
    Repeater {
        model: [ { n: "PROCESSOR", s: P.pct(s.d.cpu) + "%", x: 16, y: 60, ax: 140 }, { n: "MEMORY", s: P.pct(s.d.mem) + "%", x: 330, y: 60, ax: 300 },
                 s.gpu ? { n: "GRAPHICS", s: P.pct(s.d.gpu) + "%", x: 16, y: 330, ax: 140 } : { n: "DISK", s: P.pct(s.d.disk) + "%", x: 16, y: 330, ax: 140 },
                 s.gpu ? { n: "VIDEO MEM", s: P.vram(s.d), x: 330, y: 330, ax: 300 } : { n: "SWAP", s: P.bytes(s.d.swapUsed, 1), x: 330, y: 330, ax: 300 },
                 { n: "LOAD", s: String(s.d.load || "0").split(" ")[0], x: 16, y: 196, ax: 120 }, { n: "UPTIME", s: P.uptime(s.d.uptime), x: 344, y: 196, ax: 340 } ]
        Item {
            Canvas { width: s.width; height: s.height; property var m: modelData
                onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(220,226,214,0.5)"; g.lineWidth = 1; g.beginPath()
                    var lx = m.x < 200 ? m.x + 104 : m.x - 4, ly = m.y + 18, tx = m.ax, ty = m.y < 150 ? 180 : (m.y > 250 ? 250 : 216)
                    g.moveTo(lx, ly); g.lineTo(tx, ty); g.stroke(); g.fillStyle = "rgba(220,226,214,0.7)"; g.beginPath(); g.arc(tx, ty, 2.5, 0, 2 * Math.PI); g.fill() } }
            Rectangle { x: modelData.x; y: modelData.y; width: 104; height: 38; color: "#f4f2ee"
                Text { x: 6; y: 2; text: modelData.n; color: "#1e1e1e"; font.family: s.face; font.bold: true; font.pixelSize: 11 }
                Text { x: 6; y: 16; text: modelData.s; color: "#1e1e1e"; font.family: s.face; font.pixelSize: 15 } } }
    }
    Rectangle { anchors.fill: parent; color: "#f096aa"; opacity: s.flash ? 0.7 : 0; visible: s.flash }
    Timer { interval: 60; running: s.motion; repeat: true; onTriggered: s.t += 0.03 }
    Timer { interval: 23000; running: s.motion; repeat: true; onTriggered: { s.flash = true; unflash.start() } }
    Timer { id: unflash; interval: 45; onTriggered: s.flash = false }
}
