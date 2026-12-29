import QtQuick
import "../code/parse.js" as P

// A big bass drum stands in front of a bright park bandstand, its skin painted in circus lettering with the time and date
// and ringed with gold. The drumstick beats while idle, faster as the processor works, and the skin flexes on each hit. In
// front, a bed of flowers in four colours — processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card) — grows taller with each reading. Load and uptime are on a little painted placard.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#281e28"
    property color muted: "#7c6c70"
    property color accent: "#d23c78"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sail"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var beds: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#fad228" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#f05a96" },
                                  gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#3cbed2" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#3cbed2" },
                                  gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d), c: "#fa8228" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#fa8228" } ]
    readonly property real beat: motion ? Math.max(0, Math.sin(t * (3 + v(d.cpu) / 15))) : 0

    Rectangle { anchors.fill: parent; color: "#fcf0d6" }
    Repeater { model: 12; Rectangle { x: index * 40; y: 0; width: 20; height: 30; color: ["#fad228", "#f05a96", "#3cbed2", "#fa8228"][index % 4] } }
    Canvas { x: 0; y: 30; width: parent.width; height: 12
        onPaint: { var g = getContext("2d"); for (var k = 0; k < 24; k++) { g.fillStyle = ["#fad228", "#f05a96", "#3cbed2", "#fa8228"][Math.floor(k / 2) % 4]; g.beginPath(); g.arc(10 + k * 20, 0, 10, 0, Math.PI); g.fill() } } }
    Item {   // the drum
        x: 70; y: 56; width: 240; height: 240
        Rectangle { anchors.fill: parent; radius: 120; color: "#d23c78" }
        Rectangle { anchors.fill: parent; anchors.margins: 10; radius: 110; color: "#d6aa46" }
        Rectangle { anchors.fill: parent; anchors.margins: 18; radius: 102; color: "#fbf4e2"; scale: 1 - b.beat * 0.015 }
        Repeater { model: 16; Rectangle { x: 120 + 112 * Math.sin(index * Math.PI / 8) - 3; y: 120 - 112 * Math.cos(index * Math.PI / 8) - 3; width: 6; height: 6; radius: 3; color: "#fbf4e2" } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 52; text: Qt.formatDate(b.now, "dddd"); color: "#d23c78"; font.family: b.face; font.pixelSize: 22 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 74; text: Qt.formatTime(b.now, "h:mm"); color: "#281e28"; font.family: b.face; font.pixelSize: 72 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 158; text: Qt.formatDate(b.now, "d MMMM yyyy"); color: "#3cbed2"; font.family: b.face; font.pixelSize: 20 }
    }
    Rectangle { x: 296; y: 70; width: 8; height: 120; radius: 4; color: "#8a5a32"; transformOrigin: Item.Bottom; rotation: 30 - b.beat * 26
        Rectangle { x: -6; y: -10; width: 20; height: 20; radius: 10; color: "#fbf4e2" } }
    Rectangle { x: 330; y: 220; width: 114; height: 64; radius: 6; color: "#3cbed2"; border.color: "#d6aa46"; border.width: 3; rotation: 4
        Text { x: 10; y: 6; text: "load " + String(b.d.load || "0").split(" ")[0]; color: "#fbf4e2"; font.family: b.face; font.pixelSize: 17 }
        Text { x: 10; y: 32; text: "on " + P.uptime(b.d.uptime); color: "#fbf4e2"; font.family: b.face; font.pixelSize: 15 } }
    Rectangle { x: 0; y: 300; width: parent.width; height: 140; color: "#4a7a3a" }
    Row { x: 14; y: 300; spacing: 8
        Repeater { model: b.beds
            Item { id: bed; property real ff: modelData.f; property color cc: modelData.c; width: 102; height: 140
                Repeater { model: 9
                    Item { x: 6 + (index % 3) * 32; y: 90 - bed.ff * 0.7 - Math.floor(index / 3) * 10 + (index % 2) * 6; width: 26; height: 30
                        Rectangle { x: 12; y: 12; width: 2; height: 30 + bed.ff * 0.7; color: "#2a5a22" }
                        Repeater { model: 5; Rectangle { x: 13 + 6 * Math.cos(index * 1.256) - 5; y: 10 + 6 * Math.sin(index * 1.256) - 5; width: 10; height: 10; radius: 5; color: bed.cc } }
                        Rectangle { x: 9; y: 7; width: 8; height: 8; radius: 4; color: "#fbf4e2" } } }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 98; width: 98; height: 38; radius: 4; color: "#fbf4e2"; border.color: bed.cc; border.width: 2
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 1; text: modelData.n; color: "#6a5a6a"; font.family: b.face; font.pixelSize: 12 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 15; text: modelData.s; color: "#281e28"; font.family: b.face; font.pixelSize: 16 } } } }
    }
    Timer { interval: 60; running: b.motion; repeat: true; onTriggered: b.t += 0.06 }
}
