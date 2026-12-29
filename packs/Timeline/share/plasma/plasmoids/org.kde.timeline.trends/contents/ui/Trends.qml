import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// "What's happening": each part of the machine as a trending topic, separated by hairlines.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e7e9ea"
    property color muted: "#71767b"
    property color accent: "#1d9bf0"
    property color link: "#1d9bf0"
    property color neutral: "#ffd400"
    property color negative: "#f91880"
    property color positive: "#00ba7c"
    property string face: "Figtree"
    implicitWidth: 380
    implicitHeight: col.implicitHeight

    function k(n) { return n >= 1000 ? (n / 1000).toFixed(1) + "K" : String(n) }
    readonly property var topics: [
        { ctx: "Trending in Hardware", tag: "#Processor", sub: P.pct(d.cpu) + "% busy" + (isFinite(Number(d.cpuTemp)) ? " · " + Math.round(d.cpuTemp) + "°C" : ""), hot: Number(d.cpu) > 80 },
        { ctx: "Memory · Trending", tag: "#RAM", sub: P.bytes(d.memUsed, 1) + " of " + P.bytes(d.memTotal, 0) + " in use", hot: Number(d.mem) > 85 },
        ].concat(P.hasGpu(d) ? [
        { ctx: "Trending in Graphics", tag: "#GPU", sub: P.pct(d.gpu) + "% busy · " + P.vram(d) + " VRAM", hot: Number(d.gpu) > 85 || P.vramPct(d) > 90 }] : []).concat([
        { ctx: "Trending in Storage", tag: "#Disk", sub: P.pct(d.disk) + "% full · " + P.bytes(d.diskTotal - d.diskUsed, 0) + " free", hot: Number(d.disk) > 90 },
        { ctx: "Network · Live", tag: "#Bandwidth", sub: "↓ " + P.rate(d.rx) + "  ↑ " + P.rate(d.tx), hot: false },
        { ctx: "Trending · " + (info.host || "this machine"), tag: "#Uptime", sub: P.uptime(d.uptime) + " · " + k(Number(d.procs) || 0) + " processes", hot: false }])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 0
        Text { text: "What's happening"; color: t.text; font.family: t.face; font.pixelSize: 22; font.weight: Font.ExtraBold; Layout.bottomMargin: 10 }
        Repeater {
            model: t.topics
            ColumnLayout {
                Layout.fillWidth: true; spacing: 2
                Rectangle { Layout.fillWidth: true; height: 1; color: t.muted; opacity: 0.35; visible: index > 0; Layout.bottomMargin: 8 }
                RowLayout {
                    Layout.fillWidth: true
                    Text { text: modelData.ctx; color: t.muted; font.family: t.face; font.pixelSize: 13 }
                    Item { Layout.fillWidth: true }
                    Text { text: "···"; color: t.muted; font.family: t.face; font.pixelSize: 15; font.bold: true }
                }
                Text { text: modelData.tag; color: modelData.hot ? t.negative : t.text; font.family: t.face; font.pixelSize: 16; font.weight: Font.Bold }
                Text { text: modelData.sub; color: t.muted; font.family: t.face; font.pixelSize: 13; Layout.bottomMargin: 10 }
            }
        }
        RowLayout {
            spacing: 6
            Rectangle {   // idle: the live dot ticks with each fresh sample
                width: 8; height: 8; radius: 4; color: t.negative
                opacity: !t.motion || (t.d.seq || 0) % 2 === 0 ? 1 : 0.35
            }
            Text { text: "Live · updated every 2 seconds"; color: t.muted; font.family: t.face; font.pixelSize: 13 }
        }
    }
}
