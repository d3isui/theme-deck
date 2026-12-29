import QtQuick
import "../code/parse.js" as P

// A kitchen seen straight on and perfectly level, as a still frame: teal tiles, a window, a table. On the wall a round clock
// and a hand-written list of the day's tasks — processor, memory, graphics load and video memory used / total (disk and
// swap without a graphics card) — each with a neat bar. On the table a bowl of potatoes, one peeled for every tenth of
// processor load. Outside the window a blue sign blinks on and off in a slow, exact rhythm while idle.
Item {
    id: k
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2e241a"
    property color muted: "#786854"
    property color accent: "#46827e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Karla"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var tasks: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                   gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property bool lit: !motion || Math.floor(t / 1.2) % 2 === 0

    Rectangle { anchors.fill: parent; color: "#e2d4ba" }
    Grid { y: 210; columns: 23; Repeater { model: 23 * 6; Rectangle { width: 20; height: 20; color: "#5e9a94"; border.color: "#e8e0cc"; border.width: 1 } } }
    Rectangle {   // window
        x: 300; y: 20; width: 140; height: 168; color: k.lit ? "#3c82dc" : "#16263c"; border.color: "#f4ecdc"; border.width: 6
        Rectangle { anchors.centerIn: parent; width: 4; height: parent.height; color: "#f4ecdc" }
        Rectangle { anchors.centerIn: parent; width: parent.width; height: 4; color: "#f4ecdc" }
        Behavior on color { enabled: k.motion; ColorAnimation { duration: 140 } }
    }
    Rectangle {   // clock
        x: 22; y: 20; width: 84; height: 84; radius: 42; color: "#f6f0e2"; border.color: "#5c3e28"; border.width: 3
        Rectangle { x: 40; y: 18; width: 4; height: 24; radius: 2; color: "#2e241a"; transformOrigin: Item.Bottom; rotation: (k.now.getHours() % 12 + k.now.getMinutes() / 60) * 30 }
        Rectangle { x: 41; y: 10; width: 2; height: 32; color: "#2e241a"; transformOrigin: Item.Bottom; rotation: k.now.getMinutes() * 6 }
    }
    Text { x: 22; y: 110; text: Qt.formatTime(k.now, "HH:mm"); color: "#2e241a"; font.family: k.face; font.weight: Font.Bold; font.pixelSize: 31 }
    Text { x: 22; y: 160; text: Qt.formatDate(k.now, "ddd d MMM"); color: "#786854"; font.family: k.face; font.weight: Font.Medium; font.pixelSize: 14 }
    Rectangle {   // the list
        x: 126; y: 20; width: 160; height: 168; color: "#fbf7ee"; border.color: "#c8b898"
        Column { x: 10; y: 8; spacing: 4
            Repeater { model: k.tasks
                Column { spacing: 1
                    Row { spacing: 4
                        Text { text: modelData.n; color: "#2e241a"; font.family: k.face; font.weight: Font.DemiBold; font.pixelSize: 12; width: 72 }
                        Text { text: modelData.s; color: "#46827e"; font.family: k.face; font.pixelSize: 11 } }
                    Rectangle { width: 140; height: 5; color: "#ebe2d0"
                        Rectangle { width: parent.width * modelData.f / 100; height: 5; color: modelData.f > 85 ? "#a84632" : "#cea43c"
                            Behavior on width { enabled: k.motion; NumberAnimation { duration: 600 } } } } } }
            Text { text: "load " + String(k.d.load || "0").split(" ")[0] + " · day " + P.uptime(k.d.uptime); color: "#786854"; font.family: k.face; font.pixelSize: 11 } }
    }
    Rectangle { x: 0; y: 330; width: parent.width; height: 110; color: "#c4a878" }
    Rectangle { x: 0; y: 326; width: parent.width; height: 6; color: "#8c6a44" }
    Item {   // bowl of potatoes
        x: 150; y: 270; width: 160; height: 70
        Repeater { model: 10
            Rectangle { property bool peeled: index < Math.round(k.v(k.d.cpu) / 10); x: 14 + (index % 5) * 26; y: index < 5 ? 26 : 8; width: 24; height: 18; radius: 9
                color: peeled ? "#f2e4b0" : "#a07a48"; border.color: "#6e5030" } }
        Rectangle { x: 0; y: 40; width: 160; height: 40; radius: 20; color: "#f4f0e6"; border.color: "#b0a690" }
        Rectangle { x: 0; y: 40; width: 160; height: 20; color: "#f4f0e6"; border.color: "transparent" }
    }
    Timer { interval: 100; running: k.motion; repeat: true; onTriggered: k.t += 0.1 }
}
