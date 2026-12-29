import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A checklist of common services ([x] running, [ ] stopped, [!] failed) and htop-style bars underneath.
Item {
    id: n
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#c8d4d8"
    property color muted: "#7a8e96"
    property color accent: "#80cbc4"
    property color link: "#82aaff"
    property color neutral: "#ffcb6b"
    property color negative: "#f07178"
    property color positive: "#c3e88d"
    property string mono: "Fira Mono"
    implicitWidth: 340
    implicitHeight: col.implicitHeight

    readonly property var units: {
        var out = [], raw = String(info.units || "").split(",")
        for (var i = 0; i < raw.length; i++) {
            var p = raw[i].split(":"); if (p.length < 2 || !p[0]) continue
            out.push({ n: p[0].replace(/\.service$/, ""), s: p[1] })
        }
        return out
    }
    function bar(v, w) {
        var k = Math.round(Math.max(0, Math.min(1, (isFinite(v) ? v : 0) / 100)) * w), s = ""
        for (var i = 0; i < w; i++) s += i < k ? "|" : " "
        return s
    }
    property bool blink: true
    Timer { interval: 600; running: n.motion; repeat: true; onTriggered: n.blink = !n.blink }
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 4) : []

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 1
        Text { text: "units"; color: n.accent; font.family: n.mono; font.pixelSize: 14; font.bold: true; Layout.bottomMargin: 6 }
        Repeater {
            model: n.units
            Text {
                textFormat: Text.StyledText
                font.family: n.mono; font.pixelSize: 14
                readonly property bool on: modelData.s === "active"
                readonly property bool bad: modelData.s === "failed"
                text: "<font color='" + (bad ? n.negative : on ? n.positive : n.muted) + "'>[" + (bad ? "!" : on ? "x" : " ") + "]</font> " + modelData.n
                color: on || bad ? n.text : n.muted
            }
        }
        Text { visible: n.units.length === 0; text: "(no service list yet)"; color: n.muted; font.family: n.mono; font.pixelSize: 14 }
        Item { implicitHeight: 10 }
        Repeater {
            model: n.cores
            Text {
                textFormat: Text.StyledText; font.family: n.mono; font.pixelSize: 14; color: n.text
                text: (index + 1) + " [<font color='" + n.positive + "'>" + n.bar(Number(modelData), 16) + "</font>" + (isFinite(Number(modelData)) ? Number(modelData).toFixed(1) : "--") + "%]"
            }
        }
        Text {
            textFormat: Text.StyledText; font.family: n.mono; font.pixelSize: 14; color: n.text
            text: "Mem[<font color='" + n.link + "'>" + n.bar(Number(n.d.mem), 14) + "</font>" + P.bytes(n.d.memUsed, 1) + "/" + P.bytes(n.d.memTotal, 0) + "]"
        }
        Text {
            visible: P.hasGpu(n.d)
            textFormat: Text.StyledText; font.family: n.mono; font.pixelSize: 14; color: n.text
            text: "Gpu[<font color='" + n.neutral + "'>" + n.bar(Number(n.d.gpu), 14) + "</font>" + P.pct(n.d.gpu) + "%]"
        }
        Text {
            visible: P.hasGpu(n.d)
            textFormat: Text.StyledText; font.family: n.mono; font.pixelSize: 14; color: n.text
            text: "Vrm[<font color='" + n.link + "'>" + n.bar(P.vramPct(n.d), 14) + "</font>" + P.bytes(n.d.vramUsed, 1) + "/" + P.bytes(n.d.vramTotal, 0) + "]"
        }
        Text {
            font.family: n.mono; font.pixelSize: 14; color: n.muted; Layout.topMargin: 4
            text: "Load " + (n.d.load || "--") + "   Up " + P.uptime(n.d.uptime)
        }
        Text {   // idle: a prompt with a blinking block cursor
            font.family: n.mono; font.pixelSize: 14; color: n.accent; Layout.topMargin: 2
            text: "$ " + (n.blink ? "█" : " ")
        }
    }
}
