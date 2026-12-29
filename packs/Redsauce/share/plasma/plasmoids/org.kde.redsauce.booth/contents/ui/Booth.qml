import QtQuick
import "../code/parse.js" as P

// A corner booth seen from above: a red-checked tablecloth, four white plates — processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card) — each filled with sauce up to its reading, a straw-wrapped
// bottle whose candle flickers while idle, and a menu card with the time, date, load and uptime written in.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#341612"
    property color muted: "#826050"
    property color accent: "#c42424"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Yeseva One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var plates: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]

    Canvas {   // the tablecloth
        anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.fillStyle = "#f6eee0"; g.fillRect(0, 0, width, height)
            for (var y = 0; y < height; y += 20) for (var x = 0; x < width; x += 20) {
                var a = ((x / 20) % 2) + ((y / 20) % 2); if (a === 0) continue
                g.fillStyle = a === 2 ? "rgba(196,36,36,0.95)" : "rgba(196,36,36,0.45)"; g.fillRect(x, y, 20, 20) } }
    }
    Rectangle {   // the menu card
        x: 24; y: 22; width: 250; height: 176; color: "#fbf6ea"; border.color: "#d4aa50"; border.width: 2; rotation: -2
        Rectangle { anchors.fill: parent; anchors.margins: 5; color: "transparent"; border.color: "#d4aa50"; border.width: 1 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 12; text: "tonight"; color: "#8c2a22"; font.family: b.face; font.pixelSize: 15 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 30; text: Qt.formatTime(b.now, "h:mm"); color: "#341612"; font.family: b.face; font.pixelSize: 62 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 108; text: Qt.formatDate(b.now, "dddd d MMMM"); color: "#5a2a20"; font.family: b.face; font.pixelSize: 15 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 136; text: "load " + String(b.d.load || "0").split(" ")[0] + "  ·  open " + P.uptime(b.d.uptime); color: "#826050"; font.family: b.face; font.pixelSize: 12 }
    }
    Item {   // the bottle and candle
        x: 330; y: 24; width: 90; height: 180
        Rectangle { x: 26; y: 84; width: 40; height: 86; radius: 18; color: "#c8a860"; border.color: "#8a6e34" }
        Repeater { model: 6; Rectangle { x: 26; y: 96 + index * 12; width: 40; height: 2; color: "#8a6e34"; opacity: 0.6 } }
        Rectangle { x: 38; y: 50; width: 16; height: 40; color: "#2a5a2a" }
        Rectangle { x: 36; y: 26; width: 20; height: 28; radius: 3; color: "#f4ecd8"; border.color: "#d8ccb0" }
        Rectangle { x: 34; y: 50; width: 8; height: 20; radius: 4; color: "#f4ecd8" }
        Rectangle { x: 45; y: 18; width: 2; height: 8; color: "#3a2a20" }
        Rectangle {
            x: 41 + (b.motion ? Math.sin(b.t * 5) * 1.2 : 0); y: 2; width: 10; height: 16 + (b.motion ? Math.sin(b.t * 9) * 2 : 0); radius: 5; color: "#f8c040"
            Rectangle { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; width: 5; height: parent.height * 0.6; radius: 2.5; color: "#fff4c8" } }
        Rectangle { x: 26; y: -16; width: 40; height: 40; radius: 20; color: "#f8c040"; opacity: b.motion ? 0.16 + 0.06 * Math.sin(b.t * 7) : 0.18 }
    }
    Row {   // the plates
        x: 16; y: 228; spacing: 12
        Repeater { model: b.plates
            Item { width: 98; height: 190
                Rectangle { y: 4; width: 98; height: 98; radius: 49; color: "#000000"; opacity: 0.15; x: 3 }
                Rectangle { width: 98; height: 98; radius: 49; color: "#fbf8f0"; border.color: "#d4aa50"; border.width: 2
                    Rectangle { anchors.centerIn: parent; width: 70; height: 70; radius: 35; color: "#f0e8d6" }
                    Rectangle { anchors.centerIn: parent; width: 10 + 58 * modelData.f / 100; height: width; radius: width / 2; color: modelData.f > 85 ? "#8a1818" : "#c42a24"
                        Behavior on width { enabled: b.motion; NumberAnimation { duration: 700; easing.type: Easing.OutCubic } } }
                    Rectangle { anchors.centerIn: parent; width: 8; height: 8; radius: 4; color: "#3c6e3c"; visible: modelData.f > 15 } }
                Rectangle { y: 110; width: 98; height: 66; radius: 6; color: "#fbf6ea"; border.color: "#d4aa50"
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: modelData.n; color: "#8c2a22"; font.family: b.face; font.pixelSize: 13 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 28; text: modelData.s; color: "#341612"; font.family: b.face; font.pixelSize: modelData.s.length > 8 ? 12 : 20 } } } }
    }
    Timer { interval: 70; running: b.motion; repeat: true; onTriggered: b.t += 0.07 }
}
