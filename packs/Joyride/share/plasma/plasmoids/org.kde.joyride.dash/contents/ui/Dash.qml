import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A dune buggy's dashboard: the speedo reads processor load (flat out at 100%), the tank shows free memory,
// the odometer counts how long the machine has been running, and a tail light flashes when it's working hard.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#141810"
    property color muted: "#646c5c"
    property color accent: "#427c32"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Permanent Marker"
    property date now: new Date()
    readonly property color red: "#dc3026"
    readonly property color ink: "#12160e"
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real fuel: 100 - v(d.mem)
    onCpuChanged: speedo.requestPaint()
    // idle: somebody blips the throttle now and then
    property real rev: 0
    onRevChanged: speedo.requestPaint()
    SequentialAnimation {
        id: revA
        NumberAnimation { target: h; property: "rev"; to: 9; duration: 160; easing.type: Easing.OutQuad }
        NumberAnimation { target: h; property: "rev"; to: 0; duration: 700; easing.type: Easing.OutBounce }
    }
    Timer { interval: 7000; running: h.motion; repeat: true; onTriggered: revA.restart() }
    onFuelChanged: tank.requestPaint()
    onTextChanged: { speedo.requestPaint(); tank.requestPaint() }
    function odo() { var s = Math.floor(Number(h.d.uptime) / 60); if (!isFinite(s)) s = 0; return ("000000" + s).slice(-6) }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true
            spacing: 14
            Canvas {   // speedometer
                id: speedo
                width: 200; height: 150
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    var cx = 100, cy = 110, a0 = Math.PI * 0.85, a1 = Math.PI * 2.15
                    g.beginPath(); g.arc(cx, cy, 92, a0, a1); g.lineWidth = 6; g.strokeStyle = h.text; g.stroke()
                    g.beginPath(); g.arc(cx, cy, 80, a0 + (a1 - a0) * 0.8, a1); g.lineWidth = 8; g.strokeStyle = h.red; g.stroke()
                    for (var i = 0; i <= 12; i++) {
                        var a = a0 + (a1 - a0) * i / 12, r0 = i % 2 ? 72 : 66
                        g.beginPath(); g.moveTo(cx + r0 * Math.cos(a), cy + r0 * Math.sin(a)); g.lineTo(cx + 84 * Math.cos(a), cy + 84 * Math.sin(a))
                        g.lineWidth = i % 2 ? 2 : 3.5; g.lineCap = "round"; g.strokeStyle = h.text; g.stroke()
                    }
                    var n = a0 + (a1 - a0) * Math.min(100, h.cpu + h.rev) / 100
                    g.beginPath(); g.moveTo(cx - 12 * Math.cos(n), cy - 12 * Math.sin(n)); g.lineTo(cx + 78 * Math.cos(n), cy + 78 * Math.sin(n))
                    g.lineWidth = 5; g.lineCap = "round"; g.strokeStyle = h.red; g.stroke()
                    g.beginPath(); g.arc(cx, cy, 9, 0, 2 * Math.PI); g.fillStyle = h.text; g.fill()
                }
                Text { x: 0; width: 200; y: 118; horizontalAlignment: Text.AlignHCenter; text: Math.round(h.cpu * 1.2) + " mph"; color: h.text; font.family: h.face; font.pixelSize: 20 }
            }
            ColumnLayout {
                Layout.fillWidth: true
                spacing: 6
                Text { text: Qt.formatTime(h.now, "h:mm"); color: h.text; font.family: h.face; font.pixelSize: 54 }
                Text { text: Qt.formatDate(h.now, "ddd d MMM"); color: h.muted; font.family: h.face; font.pixelSize: 17 }
                Row {
                    spacing: 8; topPadding: 4
                    Repeater {
                        model: 4
                        Rectangle {   // tail lights: they come on as the engine works harder
                            width: 22; height: 22; radius: 11; color: h.ink
                            Rectangle { anchors.centerIn: parent; width: 16; height: 16; radius: 8
                                        color: index < Math.ceil(h.cpu / 25) ? h.red : Qt.rgba(0.5, 0.5, 0.5, 0.45) }
                        }
                    }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            spacing: 12
            Text { text: "FUEL"; color: h.text; font.family: h.face; font.pixelSize: 16 }
            Canvas {   // a fuel bar marked E . . . F
                id: tank
                Layout.fillWidth: true; height: 26
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    g.lineWidth = 3; g.strokeStyle = h.text; g.strokeRect(2, 4, width - 4, 18)
                    g.fillStyle = h.fuel < 15 ? h.red : h.accent
                    g.fillRect(6, 8, Math.max(0, (width - 12) * h.fuel / 100), 10)
                    for (var i = 1; i < 4; i++) { g.fillStyle = h.text; g.fillRect(2 + (width - 4) * i / 4 - 1, 18, 2, 5) }
                }
            }
            Text { text: Math.round(h.fuel) + "%"; color: h.text; font.family: h.face; font.pixelSize: 16 }
        }
        RowLayout {   // the graphics card: nitro is its load, cargo is its memory
            Layout.fillWidth: true
            visible: P.hasGpu(h.d)
            spacing: 12
            Text { text: "NITRO"; color: h.text; font.family: h.face; font.pixelSize: 16 }
            Row {
                spacing: 3
                Repeater {
                    model: 10
                    Rectangle { width: 12; height: 18; radius: 2; border.color: h.text; border.width: 2
                                color: index < Math.round(Number(h.d.gpu) / 10) ? (index >= 8 ? h.red : "#3aa0e0") : "transparent" }
                }
            }
            Text { text: P.pct(h.d.gpu) + "%"; color: h.text; font.family: h.face; font.pixelSize: 16 }
            Item { Layout.fillWidth: true }
            Text { text: "CARGO " + P.vram(h.d); color: h.muted; font.family: h.face; font.pixelSize: 15 }
        }
        RowLayout {
            spacing: 12
            Text { text: "ODO"; color: h.text; font.family: h.face; font.pixelSize: 16 }
            Row {
                spacing: 2
                Repeater {
                    model: h.odo().split("")
                    Rectangle { width: 22; height: 28; radius: 3; color: h.ink
                        Text { anchors.centerIn: parent; text: modelData; color: index === 5 ? "#ff6a50" : "#f2f4ea"; font.family: "monospace"; font.pixelSize: 17; font.bold: true } }
                }
            }
            Text { text: "min"; color: h.muted; font.family: h.face; font.pixelSize: 14 }
        }
    }
}
