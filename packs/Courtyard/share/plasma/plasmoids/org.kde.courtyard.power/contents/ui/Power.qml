import QtQuick
import "../code/parse.js" as P

// A power meter cut like a pie: eight wedges for the power the processor has left, blue when it's fresh, then green,
// yellow and red as it gets busier. Beside it the clock in fat, round Coiny and three counters: stars for memory, coins
// for graphics load and blue coins for video memory used (disk and swap without a graphics card). A coin spins while idle.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#242846"
    property color muted: "#6e6e82"
    property color accent: "#e22828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Coiny"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 392
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property int wedges: Math.max(0, Math.min(8, Math.ceil((100 - v(d.cpu)) / 12.5)))
    readonly property var counters: [
        { n: "memory", s: P.pct(d.mem), icon: "star" },
        gpu ? { n: "graphics", s: P.pct(d.gpu), icon: "coin" } : { n: "disk", s: P.pct(d.disk), icon: "coin" },
        gpu ? { n: "video memory", s: P.bytes(d.vramUsed), icon: "blue" } : { n: "swap", s: P.bytes(d.swapUsed, 1), icon: "blue" }
    ]
    onWedgesChanged: pie.requestPaint()

    Rectangle {   // the sky
        anchors.fill: parent; radius: 16; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#3f8cf0" } GradientStop { position: 0.7; color: "#8cc8ff" } GradientStop { position: 1; color: "#c8e8ff" } }
        Repeater { model: [[40, 300, 90], [300, 320, 110], [180, 340, 70]]   // soft clouds
                   Rectangle { x: modelData[0]; y: modelData[1]; width: modelData[2]; height: 34; radius: 17; color: "white"; opacity: 0.8 } }
        Text { x: 22; y: 6; text: Qt.formatTime(m.now, "h:mm"); color: "white"; font.family: m.face; font.pixelSize: 70; style: Text.Outline; styleColor: "#1a2a70" }
        Text { x: 26; y: 90; text: Qt.formatDate(m.now, "dddd d MMM"); color: "white"; font.family: m.face; font.pixelSize: 18; style: Text.Outline; styleColor: "#1a2a70" }
        Item {   // the power meter
            x: parent.width - 172; y: 14; width: 150; height: 150
            Canvas {
                id: pie; anchors.fill: parent
                onPaint: {
                    var g = getContext("2d"); g.reset(); var c = width / 2, r = 62, n = m.wedges
                    var col = n >= 7 ? "#2860d8" : (n >= 5 ? "#3cb446" : (n >= 3 ? "#fad228" : "#e22828"))
                    g.fillStyle = "#1a2a70"; g.beginPath(); g.arc(c, c, r + 6, 0, 2 * Math.PI); g.fill()
                    for (var i = 0; i < 8; i++) {
                        var a0 = -Math.PI / 2 + i * Math.PI / 4 + 0.04, a1 = a0 + Math.PI / 4 - 0.08
                        g.fillStyle = i < n ? col : "#3a4470"; g.beginPath(); g.moveTo(c, c); g.arc(c, c, r, a0, a1); g.closePath(); g.fill()
                    }
                    g.fillStyle = "#fffaf0"; g.beginPath(); g.arc(c, c, 24, 0, 2 * Math.PI); g.fill()
                    g.strokeStyle = "#1a2a70"; g.lineWidth = 3; g.beginPath(); g.arc(c, c, 24, 0, 2 * Math.PI); g.stroke()
                }
            }
            Text { anchors.centerIn: parent; text: P.pct(m.d.cpu); color: "#1a2a70"; font.family: m.face; font.pixelSize: 20 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.top: parent.bottom; anchors.topMargin: -6; text: "POWER"; color: "white"; font.family: m.face; font.pixelSize: 16
                   style: Text.Outline; styleColor: "#1a2a70" }
        }
        Column {   // the counters
            x: 26; y: 150; spacing: 10
            Repeater {
                model: m.counters
                Row {
                    spacing: 12
                    Item {
                        width: 40; height: 40
                        Canvas { visible: modelData.icon === "star"; anchors.fill: parent
                                 onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#fad228"; g.strokeStyle = "#8a5a00"; g.lineWidth = 2; g.beginPath()
                                            for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 8 : 19; g.lineTo(20 + r * Math.cos(a), 21 + r * Math.sin(a)) }
                                            g.closePath(); g.fill(); g.stroke(); g.fillStyle = "#1a1a1a"; g.fillRect(15, 15, 3, 7); g.fillRect(22, 15, 3, 7) } }
                        Rectangle { id: coinFace; visible: modelData.icon !== "star"; anchors.centerIn: parent; width: 32; height: 36; radius: 16
                                    color: modelData.icon === "blue" ? "#3c78f0" : "#fcc828"; border.color: modelData.icon === "blue" ? "#1a3a90" : "#be780a"; border.width: 3
                                    Rectangle { anchors.centerIn: parent; width: 4; height: 14; radius: 2; color: "white"; opacity: 0.7 }
                                    transform: Scale { origin.x: 16; xScale: modelData.icon === "coin" ? m.spinX : 1 } }
                    }
                    Text { anchors.verticalCenter: parent.verticalCenter; text: "×"; color: "white"; font.family: m.face; font.pixelSize: 26; style: Text.Outline; styleColor: "#1a2a70" }
                    Text { anchors.verticalCenter: parent.verticalCenter; text: modelData.s; color: "white"; font.family: m.face; font.pixelSize: 32; style: Text.Outline; styleColor: "#1a2a70" }
                    Text { anchors.verticalCenter: parent.verticalCenter; text: modelData.n; color: "#1a2a70"; font.family: m.face; font.pixelSize: 14 }
                }
            }
        }
        Rectangle {   // the checkerboard floor
            x: 0; y: parent.height - 28; width: parent.width; height: 28; clip: true; color: "#fffaf0"
            Row { Repeater { model: 40; Rectangle { width: 14; height: 14; color: index % 2 ? "#e22828" : "#fffaf0" } } }
            Row { y: 14; Repeater { model: 40; Rectangle { width: 14; height: 14; color: index % 2 ? "#fffaf0" : "#e22828" } } }
        }
    }
    property real spinX: 1
    SequentialAnimation on spinX { running: m.motion; loops: Animation.Infinite
        NumberAnimation { to: 0.1; duration: 500; easing.type: Easing.InSine }
        NumberAnimation { to: 1; duration: 500; easing.type: Easing.OutSine }
        PauseAnimation { duration: 2200 } }
}
