import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A night street in fog. The lamp's cone of light grows brighter with the processor; the house behind it has a window
// for each reading, and each glows as its reading climbs. The time hangs overhead in heavy lilac capitals.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e8e6dc"
    property color muted: "#92948a"
    property color accent: "#b0a6de"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Abril Fatface"
    property date now: new Date()
    readonly property color lilac: "#b0a6de"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var rooms: [
        { n: "Processor", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "Memory", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "Graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "Video memory", s: P.vram(d), f: v(P.vramPct(d)) }] : [])
    onDChanged: scene.requestPaint()
    // idle: the old streetlamp flickers every so often
    property real flick: 1
    onFlickChanged: scene.requestPaint()
    SequentialAnimation {
        id: flickA
        PropertyAction { target: s; property: "flick"; value: 0.35 }
        PauseAnimation { duration: 70 }
        PropertyAction { target: s; property: "flick"; value: 1 }
        PauseAnimation { duration: 110 }
        PropertyAction { target: s; property: "flick"; value: 0.55 }
        PauseAnimation { duration: 60 }
        PropertyAction { target: s; property: "flick"; value: 0.2 }
        PauseAnimation { duration: 90 }
        PropertyAction { target: s; property: "flick"; value: 1 }
    }
    Timer { interval: 12000; running: s.motion; repeat: true; onTriggered: flickA.restart() }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatTime(s.now, "h:mm"); color: s.lilac; font.family: s.face; font.pixelSize: 70 }
        Canvas {
            id: scene
            Layout.fillWidth: true; height: 170
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                g.fillStyle = "#0a0c0c"; g.fillRect(0, 0, W, H)
                // the house: a dark block with windows, one per reading
                g.fillStyle = "#161a19"; g.fillRect(W * 0.42, 22, W * 0.56, H - 22)
                g.beginPath(); g.moveTo(W * 0.40, 26); g.lineTo(W * 0.70, 2); g.lineTo(W, 26); g.closePath(); g.fill()
                var n = s.rooms.length
                for (var i = 0; i < n; i++) {
                    var col = i % 2, row = Math.floor(i / 2), wx = W * 0.5 + col * W * 0.24, wy = 40 + row * 56, f = s.rooms[i].f / 100
                    g.fillStyle = Qt.rgba(0.96, 0.92, 0.72, 0.08 + 0.85 * f); g.fillRect(wx, wy, 44, 40)
                    g.strokeStyle = "#2a302e"; g.lineWidth = 2; g.strokeRect(wx, wy, 44, 40)
                    g.beginPath(); g.moveTo(wx + 22, wy); g.lineTo(wx + 22, wy + 40); g.moveTo(wx, wy + 20); g.lineTo(wx + 44, wy + 20); g.stroke()
                }
                // the lamp and its cone through the fog
                var lx = W * 0.24, ly = 34, b = (0.25 + 0.75 * s.v(s.d.cpu) / 100) * s.flick
                var cone = g.createLinearGradient(lx, ly, lx, H)
                cone.addColorStop(0, Qt.rgba(0.96, 0.92, 0.74, 0.55 * b)); cone.addColorStop(1, Qt.rgba(0.96, 0.92, 0.74, 0.05))
                g.fillStyle = cone; g.beginPath(); g.moveTo(lx - 6, ly); g.lineTo(lx + 6, ly); g.lineTo(lx + W * 0.34, H); g.lineTo(lx - W * 0.2, H); g.closePath(); g.fill()
                var halo = g.createRadialGradient(lx, ly, 2, lx, ly, 46)
                halo.addColorStop(0, Qt.rgba(1, 0.97, 0.84, 0.9 * b)); halo.addColorStop(1, Qt.rgba(1, 0.97, 0.84, 0))
                g.fillStyle = halo; g.beginPath(); g.arc(lx, ly, 46, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#1e2422"; g.fillRect(lx - 2, ly + 8, 4, H - ly - 8)
                g.fillStyle = "#f6ecbe"; g.beginPath(); g.arc(lx, ly, 7, 0, 2 * Math.PI); g.fill()
                // iron railings along the front
                g.fillStyle = "#0e1211"; g.fillRect(0, H - 6, W, 2)
                for (var k = 4; k < W; k += 10) { g.fillRect(k, H - 26, 2, 26); g.beginPath(); g.moveTo(k - 2, H - 26); g.lineTo(k + 1, H - 32); g.lineTo(k + 4, H - 26); g.fill() }
            }
        }
        Repeater {
            model: s.rooms
            RowLayout {
                Layout.fillWidth: true
                Rectangle { width: 10; height: 10; color: Qt.rgba(0.96, 0.92, 0.72, 0.15 + 0.85 * modelData.f / 100); border.color: "#4a504c"; border.width: 1 }
                Text { text: modelData.n; color: s.muted; font.family: s.face; font.pixelSize: 17; Layout.fillWidth: true }
                Text { text: modelData.s; color: s.text; font.family: s.face; font.pixelSize: 19 }
            }
        }
        Text { text: Qt.formatDate(s.now, "dddd, d MMMM"); color: s.muted; font.family: s.face; font.pixelSize: 15; Layout.alignment: Qt.AlignHCenter }
    }
}
