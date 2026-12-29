import QtQuick
import "../code/parse.js" as P

// A seventies-era lab panel in cream enamel and walnut. A rounded sunburst sign holds the time; three rusty pipes drip gel
// into glass vats below — bouncy blue for the processor, speedy orange for memory, paintable white for graphics load (disk
// without a graphics card) — each vat filled to its reading, drips falling while idle. A vine creeps in from the corner,
// and a mustard placard lists video memory used / total (or swap), the load and the uptime.
Item {
    id: g
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#342418"
    property color muted: "#806e58"
    property color accent: "#c86414"
    property color link; property color neutral; property color negative; property color positive
    property string face: "League Spartan"
    property date now: new Date()
    property real drip: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var vats: [ { c: "#2882e6", n: "processor", f: v(d.cpu) }, { c: "#fa821e", n: "memory", f: v(d.mem) },
                                  { c: "#f0f0ec", n: gpu ? "graphics" : "disk", f: gpu ? v(d.gpu) : v(d.disk) } ]

    Rectangle { anchors.fill: parent; radius: 12; color: "#f0e8d4"; border.color: "#6e4628"; border.width: 4 }
    Rectangle { x: 4; y: parent.height - 70; width: parent.width - 8; height: 66; radius: 8; color: "#6e4628" }   // walnut base
    Rectangle {   // the sign
        x: 20; y: 18; width: parent.width - 40; height: 104; radius: 52; color: "#d6a832"; border.color: "#342418"; border.width: 3; clip: true
        Canvas { anchors.fill: parent
                 onPaint: { var c = getContext("2d"); c.reset(); c.fillStyle = "rgba(250,130,30,0.5)"
                            for (var k = 0; k < 12; k++) { var a = Math.PI + k / 12 * Math.PI; c.beginPath(); c.moveTo(width / 2, height + 20)
                                c.lineTo(width / 2 + 400 * Math.cos(a), height + 20 + 400 * Math.sin(a)); c.lineTo(width / 2 + 400 * Math.cos(a + 0.12), height + 20 + 400 * Math.sin(a + 0.12)); c.closePath(); c.fill() } } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 8; text: Qt.formatTime(g.now, "h:mm"); color: "#342418"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 58 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 72; text: Qt.formatDate(g.now, "dddd d MMMM").toUpperCase(); color: "#342418"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 14; font.letterSpacing: 2 }
    }
    Repeater {
        model: g.vats
        Item {
            x: 26 + index * 142; y: 132; width: 122; height: 236
            Rectangle { x: 50; y: 0; width: 22; height: 30; color: "#8a5a36"; border.color: "#342418"; border.width: 2 }   // pipe
            Rectangle { x: 44; y: 26; width: 34; height: 10; radius: 3; color: "#6e4628"; border.color: "#342418"; border.width: 2 }
            Rectangle {   // a falling drop
                x: 56; width: 10; height: 14; radius: 5; color: modelData.c; border.color: "#342418"; border.width: 1
                y: 38 + ((g.drip + index * 0.33) % 1) * 110; visible: g.motion; opacity: 1 - ((g.drip + index * 0.33) % 1) * 0.3 }
            Rectangle {   // vat
                x: 6; y: 60; width: 110; height: 150; radius: 14; color: "#40ffffff"; border.color: "#342418"; border.width: 3; clip: true
                Rectangle { anchors.bottom: parent.bottom; width: parent.width; height: Math.max(4, (parent.height - 6) * modelData.f / 100); radius: 10; color: modelData.c
                            Behavior on height { enabled: g.motion; NumberAnimation { duration: 700 } }
                            Rectangle { x: 10; y: 6; width: 20; height: 6; radius: 3; color: "white"; opacity: 0.5 } }
                Text { anchors.centerIn: parent; text: P.pct(modelData.f) + "%"; color: "#342418"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 28
                       style: Text.Outline; styleColor: "#f0e8d4" } }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 214; text: modelData.n.toUpperCase(); color: "#342418"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 13 }
        }
    }
    Text { x: 26; y: parent.height - 34; text: (g.gpu ? "VIDEO MEM " + P.vram(g.d) : "SWAP " + P.bytes(g.d.swapUsed, 1)) + "  ·  LOAD " + String(g.d.load || "0").split(" ")[0] + "  ·  UP " + P.uptime(g.d.uptime).toUpperCase()
           color: "#d6a832"; font.family: g.face; font.weight: Font.Bold; font.pixelSize: 13 }
    Canvas {   // vine
        x: parent.width - 80; y: 0; width: 80; height: 160
        onPaint: { var c = getContext("2d"); c.reset(); c.strokeStyle = "#5a823c"; c.lineWidth = 3; c.beginPath(); c.moveTo(78, 2); c.bezierCurveTo(60, 30, 76, 60, 56, 90); c.bezierCurveTo(44, 110, 60, 130, 50, 150); c.stroke()
                   c.fillStyle = "#6e9a46"; var lv = [[64, 26], [70, 58], [52, 96], [58, 128]]
                   for (var i = 0; i < lv.length; i++) { c.beginPath(); c.ellipse(lv[i][0] - (i % 2 ? 0 : 14), lv[i][1] - 5, 14, 9); c.fill() } } }
    Timer { interval: 50; running: g.motion; repeat: true; onTriggered: g.drip = (g.drip + 0.02) % 1 }
}
