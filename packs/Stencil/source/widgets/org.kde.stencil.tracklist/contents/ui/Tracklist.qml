import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The machine as the back of a sleeve: a bracketed heading, then numbered "tracks" in two columns,
// each one a reading (time, load, memory, uptime, host, kernel...). The busiest reading is marked.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#dec898"
    property color muted: "#968668"
    property color accent: "#cc9c54"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Saira Stencil One"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    readonly property var tracks: [
        ["TIME", Qt.formatTime(now, "hh:mm")],
        ["DATE", Qt.formatDate(now, "dd.MM.yy")],
        ["CPU", P.pct(d.cpu) + "%"],
        ["MEMORY", P.pct(d.mem) + "%"],
        ["SWAP", P.bytes(d.swapUsed)],
        ["DISK", P.pct(d.disk) + "%"]].concat(P.hasGpu(d) ? [["GPU", P.pct(d.gpu) + "%"], ["VRAM", P.vram(d)]] : []).concat([
        ["UPTIME", P.uptime(d.uptime)],
        ["LOAD", String(d.load || "--").split(" ")[0]],
        ["TASKS", d.procs || "--"],
        ["HOST", (info.host || "--").toUpperCase()],
        ["KERNEL", String(info.kernel || "--").split("-")[0]],
        ["TEMP", P.temp(d.cpuTemp)]
    ])
    property bool tick: true
    Timer { interval: 1000; running: h.motion; repeat: true; onTriggered: h.tick = !h.tick }
    onMotionChanged: if (!motion) tick = true
    readonly property int half: Math.ceil(tracks.length / 2)
    readonly property int hot: Number(d.cpu) > Number(d.mem) ? 2 : 3

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        RowLayout {
            spacing: 10
            Text { text: "["; color: h.accent; font.family: h.face; font.pixelSize: 54; opacity: h.tick ? 1 : 0.45 }   // idle: the brackets beat with the seconds
            Text { text: Qt.formatTime(h.now, "hh:mm"); color: h.text; font.family: h.face; font.pixelSize: 50 }
            Text { text: "]"; color: h.accent; font.family: h.face; font.pixelSize: 54; opacity: h.tick ? 1 : 0.45 }
            Rectangle { Layout.fillHeight: true; Layout.topMargin: 14; Layout.bottomMargin: 14; width: 2; color: h.muted }
            Text { text: Qt.formatDate(h.now, "dddd").toUpperCase(); color: h.muted; font.family: h.face; font.pixelSize: 20; font.letterSpacing: 2 }
        }
        GridLayout {
            Layout.fillWidth: true; Layout.topMargin: 6
            columns: 2; columnSpacing: 22; rowSpacing: 3
            Repeater {
                model: h.tracks.length
                RowLayout {
                    Layout.fillWidth: true
                    spacing: 8
                    readonly property int n: index % 2 === 0 ? index / 2 : h.half + (index - 1) / 2   // fill column by column
                    Text { text: (n + 1 < 10 ? "0" : "") + (n + 1); color: n === h.hot ? h.accent : h.muted; font.family: h.face; font.pixelSize: 15 }
                    Rectangle { width: 1.5; height: 14; color: h.muted; opacity: 0.6 }
                    Text { text: h.tracks[n][0]; color: n === h.hot ? h.accent : h.text; font.family: h.face; font.pixelSize: 15 }
                    Item { Layout.fillWidth: true }
                    Text { text: h.tracks[n][1]; color: h.text; font.family: h.face; font.pixelSize: 15; elide: Text.ElideRight; Layout.maximumWidth: 120 }
                }
            }
        }
    }
}
