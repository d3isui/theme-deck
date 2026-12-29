import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Two copper rings on a crosshair: the outer one fills with processor load, the inner with memory.
// The time sits in the middle; below, the date a thousand years on and the next airship out.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#281c0c"
    property color muted: "#76603c"
    property color accent: "#ce7022"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Limelight"
    property date now: new Date()
    implicitWidth: 360
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real gpu: v(d.gpu)
    onGpuChanged: dial.requestPaint()
    readonly property var ports: ["Ganymede", "High Lagos", "Port Ceres", "New Kowloon", "Titan Quay", "Old Ohio", "Vesta Ring", "Lunar Gate"]
    function nextShip() {
        var m = h.now.getHours() * 60 + h.now.getMinutes(), n = Math.ceil((m + 1) / 20) * 20
        var t = new Date(h.now); t.setHours(0, n, 0, 0)
        return { at: Qt.formatTime(t, "hh:mm"), to: h.ports[Math.floor(n / 20) % h.ports.length], gate: (Math.floor(n / 20) % 9) + 1 }
    }
    onCpuChanged: dial.requestPaint()
    onMemChanged: dial.requestPaint()
    onTextChanged: dial.requestPaint()

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {
            Layout.fillWidth: true; implicitHeight: 250
            Item {   // idle: an airship makes one orbit of the dial now and then
                anchors.centerIn: parent; width: 250; height: 250; z: 2
                rotation: 0
                id: orbit
                Rectangle { x: 125 - 5; y: 125 - 116 - 5; width: 10; height: 10; radius: 5; color: h.accent; border.color: h.text; border.width: 1.5; visible: orbitA.running }
                NumberAnimation { id: orbitA; target: orbit; property: "rotation"; from: 0; to: 360; duration: 4200; easing.type: Easing.InOutSine }
                Timer { interval: 15000; running: h.motion; repeat: true; onTriggered: orbitA.restart() }
            }
            Canvas {
                id: dial
                anchors.centerIn: parent; width: 250; height: 250
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    var c = width / 2, tc = h.text, ac = h.accent
                    function ring(r, lw, col, a0, a1) { g.beginPath(); g.arc(c, c, r, a0, a1); g.lineWidth = lw; g.strokeStyle = col; g.stroke() }
                    g.globalAlpha = 0.35
                    g.beginPath(); g.moveTo(4, c); g.lineTo(width - 4, c); g.moveTo(c, 4); g.lineTo(c, height - 4)
                    g.lineWidth = 1; g.strokeStyle = tc; g.stroke()
                    ring(112, 1, tc, 0, 2 * Math.PI); ring(86, 1, tc, 0, 2 * Math.PI)
                    g.globalAlpha = 0.18; ring(104, 10, ac, 0, 2 * Math.PI); ring(78, 10, tc, 0, 2 * Math.PI)
                    g.globalAlpha = 1
                    var top = -Math.PI / 2
                    if (h.cpu > 0) ring(104, 10, ac, top, top + 2 * Math.PI * h.cpu / 100)
                    if (h.mem > 0) ring(78, 10, tc, top, top + 2 * Math.PI * h.mem / 100)
                    if (P.hasGpu(h.d)) {   // a thin third ring inside: the engines (graphics load)
                        g.globalAlpha = 0.18; ring(64, 5, ac, 0, 2 * Math.PI); g.globalAlpha = 1
                        if (h.gpu > 0) ring(64, 5, ac, top, top + 2 * Math.PI * h.gpu / 100)
                    }
                    for (var i = 0; i < 24; i++) {   // deco ticks
                        var a = i * Math.PI / 12, r0 = i % 6 ? 114 : 110
                        g.beginPath(); g.moveTo(c + r0 * Math.cos(a), c + r0 * Math.sin(a)); g.lineTo(c + 120 * Math.cos(a), c + 120 * Math.sin(a))
                        g.lineWidth = i % 6 ? 1 : 2; g.strokeStyle = tc; g.globalAlpha = i % 6 ? 0.4 : 0.8; g.stroke()
                    }
                }
            }
            Column {
                anchors.centerIn: parent
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatTime(h.now, "hh:mm"); color: h.text; font.family: h.face; font.pixelSize: P.hasGpu(h.d) ? 34 : 40 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: "CPU " + P.pct(h.d.cpu) + "  ·  MEM " + P.pct(h.d.mem); color: h.text; opacity: 0.8; font.family: h.face; font.pixelSize: 12; font.letterSpacing: 1 }
            }
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            text: Qt.formatDate(h.now, "dddd d MMMM").toUpperCase() + "  " + (h.now.getFullYear() + 1000)
            color: h.text; font.family: h.face; font.pixelSize: 16; font.letterSpacing: 2
        }
        Rectangle { Layout.fillWidth: true; Layout.topMargin: 6; height: 1; color: h.accent }
        Rectangle { Layout.fillWidth: true; height: 1; color: h.text; opacity: 0.35 }
        RowLayout {
            Layout.fillWidth: true; Layout.topMargin: 4
            Text { text: "NEXT AIRSHIP"; color: h.text; font.family: h.face; font.pixelSize: 13; font.letterSpacing: 2 }
            Item { Layout.fillWidth: true }
            Text { text: h.nextShip().to + "  ·  " + h.nextShip().at + "  ·  GATE " + h.nextShip().gate; color: h.accent; font.family: h.face; font.pixelSize: 15 }
        }
        RowLayout {
            Layout.fillWidth: true
            visible: P.hasGpu(h.d)
            Text { text: "ENGINES " + P.pct(h.d.gpu) + "%"; color: h.text; font.family: h.face; font.pixelSize: 13; font.letterSpacing: 2 }
            Item { Layout.fillWidth: true }
            Text { text: "HOLD " + P.vram(h.d); color: h.text; font.family: h.face; font.pixelSize: 14 }
        }
    }
}
