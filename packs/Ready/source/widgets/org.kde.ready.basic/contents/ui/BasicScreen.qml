import QtQuick
import "../code/parse.js" as P

// A 40-column BASIC screen in its border. The program it LISTs is your system, renumbered every two seconds.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text; property color muted; property color accent; property color link
    property color neutral; property color negative; property color positive
    readonly property color scr: "#40318d"
    readonly property color brd: "#7869c4"
    readonly property color ink: "#a59cf0"
    property string face: "Sixtyfour"
    property date now: new Date()
    property bool blink: true
    implicitWidth: 560
    implicitHeight: Math.round(implicitWidth * 0.72)
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    Timer { interval: 530; running: c.motion; repeat: true; onTriggered: c.blink = !c.blink }
    onMotionChanged: if (!motion) blink = true

    function n(v) { return isFinite(Number(v)) ? Math.round(Number(v)) : 0 }
    function up(s) {
        s = Number(s); if (!isFinite(s)) return "0"
        var dd = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60)
        return (dd ? dd + "D " : "") + h + "H " + m + "M"
    }
    function sz(b) {
        b = Number(b); if (!isFinite(b)) return "0"
        if (b >= 1073741824) return (b / 1073741824).toFixed(1) + "G"
        if (b >= 1048576) return (b / 1048576).toFixed(1) + "M"
        return Math.round(b / 1024) + "K"
    }
    function pad(x) { return (x < 10 ? "0" : "") + x }
    readonly property var lines: {
        var D = c.d, free = Number(D.memTotal) - Number(D.memUsed)
        var ram = isFinite(Number(D.memTotal)) ? Math.round(Number(D.memTotal) / 1073741824) + "G" : "64K"
        var L = [
            "    **** " + ram + " HOME BASIC V2 ****",
            "",
            " " + ram + " RAM SYSTEM  " + (isFinite(free) ? Math.round(free) : 38911) + " BYTES FREE",
            "",
            "READY.",
            "LIST",
            "",
            "10 CPU=" + c.n(D.cpu) + ":MEM=" + c.n(D.mem) + ":DSK=" + c.n(D.disk),
            "20 LOAD=\"" + (D.load || "0 0 0").toString().toUpperCase() + "\"",
            "30 UP=\"" + c.up(D.uptime) + "\"",
            "40 PROCS=" + (D.procs || 0) + (isFinite(Number(D.cpuTemp)) ? ":TEMP=" + c.n(D.cpuTemp) : ""),
            "50 RX=\"" + c.sz(D.rx) + "\":TX=\"" + c.sz(D.tx) + "\"",
            "60 IF CPU>80 THEN PRINT \"BUSY\"",
            "70 GOTO 10",
            "READY.",
            "PRINT TI$",
            " " + c.pad(c.now.getHours()) + c.pad(c.now.getMinutes()) + c.pad(c.now.getSeconds()),
            "",
            "READY."
        ]
        if (P.hasGpu(D)) L.splice(11, 0, "45 GPU=" + c.n(D.gpu) + ":VRAM=\"" + c.sz(D.vramUsed) + "/" + c.sz(D.vramTotal) + "\"")
        return L
    }

    Rectangle {
        anchors.fill: parent
        color: c.brd
        Rectangle {
            id: scr
            anchors.fill: parent
            anchors.margins: Math.round(parent.width * 0.05)
            color: c.scr
            clip: true
            FontMetrics { id: fm; font.family: c.face; font.pixelSize: 100 }
            readonly property real cell: width / 40
            readonly property int px: Math.max(6, Math.floor(cell / (fm.averageCharacterWidth / 100)))
            Column {
                x: 0; y: 0
                Repeater {
                    model: c.lines
                    Text {
                        text: modelData === "" ? " " : modelData
                        color: c.ink
                        font.family: c.face; font.styleName: "Maximum"; font.pixelSize: scr.px
                        height: scr.cell * 1.25
                        verticalAlignment: Text.AlignVCenter
                    }
                }
                Rectangle { width: scr.cell; height: scr.cell; color: c.blink ? c.ink : "transparent" }
            }
        }
    }
}
