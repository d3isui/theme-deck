import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A fixed-width report: one line per subsystem, block-character gauges, green-bar rows, a READY prompt.
Item {
    id: j
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1e221e"
    property color muted: "#6e766c"
    property color accent: "#2e7c46"
    property color link: "#1e5a96"
    property color neutral: "#a87612"
    property color negative: "#b2281e"
    property color positive: "#2e7c46"
    property string mono: "IBM Plex Mono"
    property int px: 14
    property date now: new Date()
    property bool blink: true
    implicitWidth: 500
    implicitHeight: col.implicitHeight
    Timer { interval: 600; running: true; repeat: true; onTriggered: { j.blink = j.motion ? !j.blink : true; j.now = new Date() } }

    function bar(v, n) {
        var f = isFinite(v) ? Math.max(0, Math.min(1, v / 100)) : 0, k = Math.round(f * n), s = ""
        for (var i = 0; i < n; i++) s += i < k ? "█" : "░"
        return s
    }
    function pad(s, n) { s = String(s); while (s.length < n) s += " "; return s.slice(0, n) }
    function lpad(s, n) { s = String(s); while (s.length < n) s = " " + s; return s }
    function p3(v) { return isFinite(v) ? lpad(Math.round(v), 3) + "%" : " --%" }

    readonly property var lines: [
        pad("CPU", 6) + bar(Number(d.cpu), 16) + " " + p3(Number(d.cpu)) + "   " + (isFinite(Number(d.cpuTemp)) ? Math.round(d.cpuTemp) + "°C" : ""),
        pad("MEM", 6) + bar(Number(d.mem), 16) + " " + p3(Number(d.mem)) + "   " + P.bytes(d.memUsed, 1) + "/" + P.bytes(d.memTotal, 0),
        pad("DISK", 6) + bar(Number(d.disk), 16) + " " + p3(Number(d.disk)) + "   " + P.bytes(d.diskUsed, 0) + "/" + P.bytes(d.diskTotal, 0),
        pad("NET", 6) + "RX " + pad(P.rate(d.rx), 10) + " TX " + P.rate(d.tx),
        pad("LOAD", 6) + pad(d.load || "--", 16) + " PROCS " + (d.procs || "--"),
        pad("UP", 6) + P.uptime(d.uptime)]
    readonly property var gpuLines: P.hasGpu(d) ? [
        pad("GPU", 6) + bar(Number(d.gpu), 16) + " " + p3(Number(d.gpu)) + "   " + (isFinite(Number(d.gpuTemp)) ? Math.round(d.gpuTemp) + "°C" : ""),
        pad("VRAM", 6) + bar(P.vramPct(d), 16) + " " + p3(P.vramPct(d)) + "   " + P.bytes(d.vramUsed, 1) + "/" + P.bytes(d.vramTotal, 0)] : []
    readonly property var report: lines.slice(0, 3).concat(gpuLines, lines.slice(3))

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 0
        Text {
            text: "JOB STATUS  " + String(j.info.host || "LOCAL").toUpperCase() + "   " + Qt.formatDateTime(j.now, "dd MMM yyyy hh:mm").toUpperCase()
            color: j.text; font.family: j.mono; font.pixelSize: j.px; font.weight: Font.DemiBold
            Layout.bottomMargin: 6
        }
        Repeater {
            model: j.report
            Rectangle {
                Layout.fillWidth: true
                implicitHeight: j.px * 1.65
                color: Math.floor(index / 1) % 2 === 0 ? Qt.rgba(j.positive.r, j.positive.g, j.positive.b, 0.13) : "transparent"
                Text {
                    anchors.verticalCenter: parent.verticalCenter; x: 6
                    text: modelData; color: j.text; font.family: j.mono; font.pixelSize: j.px
                }
            }
        }
        Text {
            Layout.topMargin: 8
            text: "RC=0000  READY " + (j.blink ? "█" : " ")
            color: j.text; font.family: j.mono; font.pixelSize: j.px
        }
    }
}
