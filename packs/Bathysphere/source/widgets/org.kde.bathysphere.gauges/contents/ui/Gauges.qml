import QtQuick
import "../code/parse.js" as P

// A brass instrument panel at the bottom of the sea. A riveted porthole looks out on dark water, with a pressure dial
// across it whose needle follows the processor; the time is set in an art-deco plaque; three glass vials glow with
// memory, graphics load and video memory used / total (disk and swap without a graphics card). Bubbles drift up past
// the porthole while idle.
Item {
    id: g_
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e4d2"
    property color muted: "#96a096"
    property color accent: "#deb860"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Poiret One"
    property date now: new Date()
    readonly property color gold: "#deb860"
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g_.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    property real needle: v(d.cpu)
    Behavior on needle { enabled: g_.motion; NumberAnimation { duration: 900; easing.type: Easing.OutBack } }
    onNeedleChanged: dial.requestPaint()
    readonly property var vials: [
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", c: "#78e6dc" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", c: "#e87adc" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", c: "#e87adc" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed), c: "#f0b84a" }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#f0b84a" }
    ]

    Rectangle {   // the deco plaque with the time
        x: 0; y: 0; width: parent.width; height: 92; color: "#0e1e22"; border.color: g_.gold; border.width: 2
        Rectangle { anchors.fill: parent; anchors.margins: 5; color: "transparent"; border.color: g_.gold; border.width: 1; opacity: 0.6 }
        Canvas { anchors.fill: parent   // sunbursts in both corners
                 onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(222,184,96,0.7)"; g.lineWidth = 1
                            for (var s = 0; s < 2; s++) { var ox = s ? width - 10 : 10
                                for (var k = 0; k < 7; k++) { var a = Math.PI / 2 * k / 6; g.beginPath(); g.moveTo(ox, height - 10); g.lineTo(ox + (s ? -1 : 1) * 60 * Math.cos(a), height - 10 - 60 * Math.sin(a)); g.stroke() } } } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: -6; text: Qt.formatTime(g_.now, "h:mm"); color: "#f0dca0"; font.family: g_.face; font.pixelSize: 70 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 66; text: Qt.formatDate(g_.now, "dddd · d MMMM").toUpperCase(); color: g_.gold; font.family: g_.face; font.pixelSize: 13; font.letterSpacing: 3 }
    }
    Item {   // the porthole
        id: hole
        x: 0; y: 104; width: 250; height: 250
        Rectangle { anchors.fill: parent; radius: width / 2; color: "#8c6828"; border.color: "#5a4010"; border.width: 3 }
        Rectangle { anchors.fill: parent; anchors.margins: 12; radius: width / 2; color: "#c89a48" }
        Repeater { model: 12; Rectangle { property real a: index * Math.PI / 6
                   x: hole.width / 2 + 116 * Math.cos(a) - 3; y: hole.height / 2 + 116 * Math.sin(a) - 3; width: 6; height: 6; radius: 3; color: "#f0dca0" } }
        Rectangle {
            id: water; anchors.fill: parent; anchors.margins: 22; radius: width / 2; clip: true
            gradient: Gradient { GradientStop { position: 0; color: "#1e6a74" } GradientStop { position: 1; color: "#06161c" } }
            Repeater {   // idle: bubbles drift up
                model: 9
                Rectangle {
                    id: bub; width: 4 + index % 3 * 3; height: width; radius: width / 2; color: "transparent"; border.color: "#a8f0ec"; border.width: 1; opacity: 0
                    x: 20 + (index * 37) % (water.width - 40)
                    SequentialAnimation { running: g_.motion; loops: Animation.Infinite
                        PauseAnimation { duration: (index * 690) % 4000 }
                        PropertyAction { target: bub; property: "opacity"; value: 0.8 }
                        NumberAnimation { target: bub; property: "y"; from: water.height; to: -10; duration: 4200 + index * 200 }
                        PropertyAction { target: bub; property: "opacity"; value: 0 } }
                }
            }
            Canvas {   // the pressure dial painted on the glass
                id: dial; anchors.fill: parent
                onPaint: {
                    var g = getContext("2d"); g.reset(); var c = width / 2, r = width / 2 - 14
                    g.strokeStyle = "rgba(240,220,160,0.75)"; g.lineWidth = 1.5
                    g.beginPath(); g.arc(c, c, r, Math.PI * 0.75, Math.PI * 2.25); g.stroke()
                    for (var k = 0; k <= 10; k++) { var a = Math.PI * 0.75 + Math.PI * 1.5 * k / 10
                        g.beginPath(); g.moveTo(c + (r - (k % 5 ? 6 : 12)) * Math.cos(a), c + (r - (k % 5 ? 6 : 12)) * Math.sin(a)); g.lineTo(c + r * Math.cos(a), c + r * Math.sin(a)); g.stroke() }
                    var na = Math.PI * 0.75 + Math.PI * 1.5 * g_.needle / 100
                    g.strokeStyle = "#e85040"; g.lineWidth = 3; g.lineCap = "round"
                    g.beginPath(); g.moveTo(c, c); g.lineTo(c + (r - 16) * Math.cos(na), c + (r - 16) * Math.sin(na)); g.stroke()
                    g.fillStyle = "#c89a48"; g.beginPath(); g.arc(c, c, 8, 0, 2 * Math.PI); g.fill()
                }
            }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height * 0.62; text: P.pct(g_.d.cpu) + "%"; color: "#f0dca0"; font.family: g_.face; font.pixelSize: 26; font.weight: Font.Bold }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height * 0.62 + 30; text: "PROCESSOR"; color: "#a8d8d0"; font.family: g_.face; font.pixelSize: 11; font.letterSpacing: 2 }
        }
    }
    Row {   // the vials
        x: 268; y: 110; spacing: 18
        Repeater {
            model: g_.vials
            Column {
                spacing: 6
                Item {
                    width: 46; height: 210
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 30; height: 14; radius: 3; color: "#8c6828"; border.color: "#5a4010"; border.width: 1 }
                    Rectangle {
                        x: 4; y: 12; width: 38; height: 196; radius: 18; color: "#1a0e1e22"; border.color: "#c8e0dc"; border.width: 1.5; clip: true
                        Rectangle {
                            anchors.bottom: parent.bottom; width: parent.width; radius: 17; height: parent.height * modelData.f / 100
                            gradient: Gradient { GradientStop { position: 0; color: Qt.lighter(modelData.c, 1.3) } GradientStop { position: 1; color: Qt.darker(modelData.c, 1.8) } }
                            Behavior on height { enabled: g_.motion; NumberAnimation { duration: 700; easing.type: Easing.OutCubic } }
                        }
                        Rectangle { x: 7; y: 10; width: 4; height: parent.height - 20; radius: 2; color: "white"; opacity: 0.3 }
                    }
                }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f0dca0"; font.family: g_.face; font.pixelSize: modelData.s.length > 5 ? 14 : 18; font.weight: Font.Bold }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#a8b8b0"; font.family: g_.face; font.pixelSize: 11 }
            }
        }
    }
}
