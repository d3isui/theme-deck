import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The time in big cut-paper numerals, and three cut shapes that grow with your processor (a frond),
// memory (a star) and disk (a blob).
Item {
    id: j
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#16204a"
    property color muted: "#767c96"
    property color accent: "#1c40be"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Fraunces"
    property date now: new Date()
    readonly property bool dark: text.r > 0.5
    readonly property color cut1: dark ? "#faf8f2" : "#1c40be"
    readonly property color cut2: "#ee6852"
    readonly property color cut3: "#f6cc3a"
    implicitWidth: 400
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: j.now = new Date() }
    property real sway: 0
    SequentialAnimation {
        id: swayA
        NumberAnimation { target: j; property: "sway"; to: 5; duration: 900; easing.type: Easing.InOutSine }
        NumberAnimation { target: j; property: "sway"; to: -3; duration: 1100; easing.type: Easing.InOutSine }
        NumberAnimation { target: j; property: "sway"; to: 0; duration: 900; easing.type: Easing.InOutSine }
    }
    Timer { interval: 9000; running: j.motion; repeat: true; onTriggered: swayA.restart() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {
            Layout.fillWidth: true; implicitHeight: 112
            // paper shadow, then the numerals
            Text { x: 5; y: 6; text: Qt.formatTime(j.now, "h:mm"); color: j.cut2; font.family: j.face; font.weight: Font.Black; font.pixelSize: 104; lineHeight: 0.8 }
            Text { x: 0; y: 0; text: Qt.formatTime(j.now, "h:mm"); color: j.cut1; font.family: j.face; font.weight: Font.Black; font.pixelSize: 104; lineHeight: 0.8 }
        }
        Text { text: Qt.formatDate(j.now, "dddd d MMMM").toLowerCase(); color: j.muted; font.family: j.face; font.italic: true; font.pixelSize: 17 }
        Row {
            Layout.topMargin: 14
            Repeater {
                id: shapes
                model: [{ n: "processor", v: j.v(j.d.cpu), k: 0, c: j.cut1 }, { n: "memory", v: j.v(j.d.mem), k: 1, c: j.cut2 }, { n: "disk", v: j.v(j.d.disk), k: 2, c: j.cut3 }]
                       .concat(P.hasGpu(j.d) ? [{ n: "graphics", v: j.v(j.d.gpu), k: 3, c: j.dark ? "#6cc6a0" : "#2e8a5e", sub: P.vram(j.d) }] : [])
                Column {
                    width: col.width / shapes.model.length
                    spacing: 2
                    Canvas {
                        width: parent.width; height: 110
                        rotation: j.sway * (index % 2 ? -1 : 1) * (1 + index * 0.35)   // idle: the paper shapes sway a little
                        property real val: modelData.v
                        Behavior on val { NumberAnimation { duration: 1000; easing.type: Easing.OutBack } }
                        onValChanged: requestPaint()
                        onPaint: {
                            var g = getContext("2d"); g.reset()
                            var cx = width / 2, cy = height / 2, r = (18 + val * 0.34) * Math.min(1, width / 130)
                            g.fillStyle = modelData.c
                            g.beginPath()
                            if (modelData.k === 1) {          // a star with uneven rays
                                var rays = 8
                                for (var i = 0; i < rays * 2; i++) {
                                    var a = Math.PI * i / rays, rr = (i % 2 ? 0.42 : (i % 4 ? 0.92 : 1.05)) * r
                                    if (i === 0) g.moveTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)); else g.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a))
                                }
                            } else if (modelData.k === 2) {   // a blob
                                for (var b = 0; b <= 40; b++) {
                                    var t = b / 40 * 2 * Math.PI, br = r * (1 + 0.12 * Math.sin(2 * t + 1) + 0.08 * Math.sin(3 * t + 2))
                                    if (b === 0) g.moveTo(cx + br * Math.cos(t), cy + br * Math.sin(t)); else g.lineTo(cx + br * Math.cos(t), cy + br * Math.sin(t))
                                }
                            } else if (modelData.k === 3) {   // a leaf: two arcs meeting in points
                                g.moveTo(cx, cy - r * 1.05)
                                g.quadraticCurveTo(cx + r * 1.1, cy, cx, cy + r * 1.05)
                                g.quadraticCurveTo(cx - r * 1.1, cy, cx, cy - r * 1.05)
                            } else {                          // a frond: a stem with alternating lobes
                                g.fillRect(cx - 2, cy - r, 4, r * 2)
                                for (var l = 0; l < 4; l++) {
                                    var ly = cy - r + (l + 0.5) * r / 2, side = l % 2 ? 1 : -1, lr = r * (0.42 - l * 0.05)
                                    g.moveTo(cx + side * lr * 1.1 + lr, ly); g.ellipse(cx + side * lr * 1.1 - lr, ly - lr * 0.7, lr * 2, lr * 1.4)
                                }
                            }
                            g.closePath(); g.fill()
                        }
                    }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: Math.round(modelData.v); color: j.text; font.family: j.face; font.weight: Font.DemiBold; font.pixelSize: 24 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: j.muted; font.family: j.face; font.italic: true; font.pixelSize: 14 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; visible: !!modelData.sub; text: modelData.sub || ""; color: j.muted; font.family: j.face; font.pixelSize: 12 }
                }
            }
        }
    }
}
