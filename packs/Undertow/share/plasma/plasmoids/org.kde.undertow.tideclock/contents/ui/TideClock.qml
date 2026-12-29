import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Tonight's moon (worked out from the date), the time in sharp white type, a note when it's the hour after
// midnight, and the machine's load as slanted bars: processor, memory, graphics and its memory.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e2f4ff"
    property color muted: "#7896b6"
    property color accent: "#28beff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Oxanium"
    property date now: new Date()
    readonly property color aqua: "#28beff"
    readonly property color red: "#e22834"
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    // moon age in days since a known new moon (6 Jan 2000 18:14 UTC), over the synodic month
    readonly property real age: { var days = (now.getTime() - Date.UTC(2000, 0, 6, 18, 14)) / 86400000; var a = days % 29.530589; return a < 0 ? a + 29.530589 : a }
    readonly property var phases: ["NEW MOON", "WAXING CRESCENT", "FIRST QUARTER", "WAXING GIBBOUS", "FULL MOON", "WANING GIBBOUS", "LAST QUARTER", "WANING CRESCENT"]
    readonly property string phase: phases[Math.floor((age / 29.530589) * 8 + 0.5) % 8]
    onAgeChanged: moon.requestPaint()

    component Slant: Item {
        property string label: ""
        property string value: ""
        property real fill: 0
        property color tint: t.aqua
        Layout.fillWidth: true; implicitHeight: 26
        Canvas {
            id: c
            anchors.fill: parent
            property real f: parent.fill
            property color tc: parent.tint
            onFChanged: requestPaint()
            onPaint: {
                var g = getContext("2d"); g.reset()
                var x0 = 96, w = width - x0 - 110, h = 12, y = 7, s = 6
                function bar(len, col, a) { g.globalAlpha = a; g.fillStyle = col; g.beginPath(); g.moveTo(x0 + s, y); g.lineTo(x0 + s + len, y); g.lineTo(x0 + len, y + h); g.lineTo(x0, y + h); g.closePath(); g.fill() }
                bar(w, t.text, 0.12); bar(Math.max(2, w * f / 100), tc, 1)
            }
        }
        Text { anchors.verticalCenter: parent.verticalCenter; text: parent.label; color: t.muted; font.family: t.face; font.pixelSize: 13; font.weight: Font.DemiBold; font.letterSpacing: 2 }
        Text { anchors.verticalCenter: parent.verticalCenter; anchors.right: parent.right; text: parent.value; color: t.text; font.family: t.face; font.pixelSize: 14; font.weight: Font.DemiBold }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            Layout.fillWidth: true
            spacing: 16
            Canvas {   // the moon
                id: moon
                width: 96; height: 96
                Rectangle {   // idle: a soft tide glow breathes around the moon now and then
                    id: tideGlow; anchors.centerIn: parent; width: 100; height: 100; radius: 50
                    color: "transparent"; border.color: t.aqua; border.width: 6; opacity: 0
                    SequentialAnimation {
                        id: tideA
                        NumberAnimation { target: tideGlow; property: "opacity"; to: 0.45; duration: 1400; easing.type: Easing.InOutSine }
                        NumberAnimation { target: tideGlow; property: "opacity"; to: 0; duration: 1800; easing.type: Easing.InOutSine }
                    }
                    Timer { interval: 9000; running: t.motion; repeat: true; onTriggered: tideA.restart() }
                }
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    var cx = 48, cy = 48, r = 40, f = t.age / 29.530589   // 0 new .. 0.5 full .. 1 new
                    g.fillStyle = Qt.rgba(t.text.r, t.text.g, t.text.b, 0.12); g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.fill()
                    // lit part: a half disc plus or minus an ellipse
                    var k = Math.cos(f * 2 * Math.PI)            // 1 new, -1 full
                    var waxing = f < 0.5
                    g.fillStyle = "#f4fbff"
                    g.beginPath()
                    g.arc(cx, cy, r, -Math.PI / 2, Math.PI / 2, !waxing)   // the lit limb
                    g.ellipse(cx - Math.abs(k) * r, cy - r, 2 * Math.abs(k) * r, 2 * r)
                    g.fill()
                    // carve the terminator: when the lit part is less than half, cut the ellipse out of it
                    if (k > 0) { g.fillStyle = Qt.rgba(0.02, 0.04, 0.1, 1); g.beginPath(); g.ellipse(cx - k * r, cy - r, 2 * k * r, 2 * r); g.fill()
                                 g.fillStyle = Qt.rgba(t.text.r, t.text.g, t.text.b, 0.12); g.beginPath(); g.ellipse(cx - k * r, cy - r, 2 * k * r, 2 * r); g.fill() }
                    g.strokeStyle = t.aqua; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, r + 4, 0, 2 * Math.PI); g.stroke()
                }
            }
            ColumnLayout {
                spacing: 0
                Text { text: Qt.formatTime(t.now, "hh:mm"); color: t.text; font.family: t.face; font.pixelSize: 58; font.weight: Font.Bold }
                Text { text: Qt.formatDate(t.now, "MM/dd ddd").toUpperCase(); color: t.aqua; font.family: t.face; font.pixelSize: 17; font.weight: Font.DemiBold; font.letterSpacing: 2 }
                Text { text: t.phase; color: t.muted; font.family: t.face; font.pixelSize: 12; font.letterSpacing: 2 }
            }
        }
        Rectangle {   // the hour after midnight
            visible: t.now.getHours() === 0
            Layout.fillWidth: true; implicitHeight: 26; color: t.red
            Text { anchors.centerIn: parent; text: "THE HOUR AFTER MIDNIGHT"; color: "white"; font.family: t.face; font.pixelSize: 13; font.weight: Font.Bold; font.letterSpacing: 3 }
        }
        Item { implicitHeight: 4 }
        Slant { label: "CPU"; value: P.pct(t.d.cpu) + "%"; fill: t.v(t.d.cpu) }
        Slant { label: "MEMORY"; value: P.pct(t.d.mem) + "%"; fill: t.v(t.d.mem) }
        Slant { visible: P.hasGpu(t.d); label: "GPU"; value: P.pct(t.d.gpu) + "%"; fill: t.v(t.d.gpu); tint: t.red }
        Slant { visible: P.hasGpu(t.d); label: "VRAM"; value: P.vram(t.d); fill: t.v(P.vramPct(t.d)); tint: t.red }
        Text { text: "UP " + P.uptime(t.d.uptime).toUpperCase(); color: t.muted; font.family: t.face; font.pixelSize: 12; font.letterSpacing: 2; Layout.topMargin: 4 }
    }
}
