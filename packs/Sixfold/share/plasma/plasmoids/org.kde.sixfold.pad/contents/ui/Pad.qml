import QtQuick
import "../code/parse.js" as P

// The six-button pad. The clock in Zen Dots over a black pad whose six domed buttons are each ringed by a reading: the
// lower row processor, memory and graphics load, the upper row video memory, disk and swap (without a graphics card:
// processor temperature and load take those places). Every so often one of the buttons is pressed.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#eaeaee"
    property color muted: "#9696a0"
    property color accent: "#648cf0"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Zen Dots"
    property date now: new Date()
    property int pressed: -1
    implicitWidth: 440
    implicitHeight: 392
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var keys: [
        { n: "proc", c: "#e84848", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "mem", c: "#f2c21b", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "gpu", c: "#3fb85a", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "temp", c: "#3fb85a", f: v(d.cpuTemp), s: P.temp(d.cpuTemp) },
        gpu ? { n: "vram", c: "#a079d8", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed) }
            : { n: "load", c: "#a079d8", f: v(100 * parseFloat(String(d.load || "0").split(" ")[0]) / s.cores), s: String(d.load || "0").split(" ")[0] },
        { n: "disk", c: "#4c86e8", f: v(d.disk), s: P.pct(d.disk) + "%" },
        { n: "swap", c: "#38b6a0", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    // where each button sits on the pad: the lower row bigger, both rows rising gently to the right
    readonly property var spots: [[86, 318, 46], [196, 304, 46], [306, 290, 46], [92, 198, 38], [196, 186, 38], [300, 174, 38]]

    Text { x: 2; y: -4; text: Qt.formatTime(s.now, "hh:mm"); color: s.text; font.family: s.face; font.pixelSize: 50 }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 6; spacing: 3
        Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "dddd").toUpperCase(); color: s.text; font.family: s.face; font.pixelSize: 14 }
        Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "yyyy.MM.dd"); color: s.muted; font.family: s.face; font.pixelSize: 13 }
    }

    Rectangle {   // the pad
        x: 0; y: 92; width: parent.width; height: 300; radius: 60; color: "#1c1c1f"
        border.color: "#3a3a40"; border.width: 1.5
        Rectangle { x: 30; y: 4; width: parent.width - 60; height: 2; radius: 1; color: "#5a5a62"; opacity: 0.8 }
    }

    Repeater {
        model: s.keys
        Item {
            id: key
            property var sp: s.spots[index]
            x: sp[0] - sp[2] + 20; y: sp[1] - sp[2] - 18; width: sp[2] * 2; height: sp[2] * 2
            property real f: modelData.f
            Behavior on f { enabled: s.motion; NumberAnimation { duration: 700; easing.type: Easing.OutCubic } }
            onFChanged: ring.requestPaint()
            Canvas {   // the reading, as a ring around the button
                id: ring; anchors.fill: parent
                onPaint: {
                    var g = getContext("2d"); g.reset(); var r = width / 2 - 4
                    g.lineWidth = 6; g.lineCap = "round"
                    g.strokeStyle = "rgba(255,255,255,0.1)"; g.beginPath(); g.arc(width / 2, height / 2, r, 0, 2 * Math.PI); g.stroke()
                    g.strokeStyle = modelData.c; g.beginPath(); g.arc(width / 2, height / 2, r, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, key.f / 100)); g.stroke()
                }
            }
            Rectangle {   // the dome
                id: dome
                anchors.centerIn: parent; width: parent.width - 22; height: width; radius: width / 2
                anchors.verticalCenterOffset: s.pressed === index ? 2 : 0
                Behavior on anchors.verticalCenterOffset { NumberAnimation { duration: 120 } }
                gradient: Gradient {
                    GradientStop { position: 0; color: Qt.lighter(modelData.c, 1.35) }
                    GradientStop { position: 0.55; color: modelData.c }
                    GradientStop { position: 1; color: Qt.darker(modelData.c, 1.5) }
                }
                Rectangle { x: parent.width * 0.2; y: parent.height * 0.12; width: parent.width * 0.36; height: parent.height * 0.2; radius: height / 2; color: "white"; opacity: 0.55 }
                Text { anchors.centerIn: parent; anchors.verticalCenterOffset: 3; text: modelData.s; color: "#141418"; font.family: s.face
                       font.pixelSize: modelData.s.length > 4 ? 10 : 14; fontSizeMode: Text.HorizontalFit; minimumPixelSize: 7
                       width: parent.width - 8; horizontalAlignment: Text.AlignHCenter }
            }
            Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.top: parent.bottom; anchors.topMargin: -2
                   text: modelData.n; color: "#b4b4bc"; font.family: s.face; font.pixelSize: 11 }
        }
    }

    Timer {   // idle: now and then a button is pressed
        interval: 2600; running: s.motion; repeat: true
        onTriggered: { s.pressed = Math.floor(Math.random() * 6); release.restart() }
    }
    Timer { id: release; interval: 260; onTriggered: s.pressed = -1 }
}
