import QtQuick
import "../code/parse.js" as P

// An open salesman's case. In the lid: the clock on a brass plaque and a condition monitor whose heartbeat trace reads
// FINE, CAUTION or DANGER as the machine gets busier. In the body: an inventory grid where four items take up as many
// cells as their reading — processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card). The trace runs while idle.
Item {
    id: a
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#eee0c6"
    property color muted: "#aa967a"
    property color accent: "#cca048"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Eczar"
    property date now: new Date()
    property real beat: 0
    readonly property color brass: "#cca048"
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var items: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%", c: "#7c8a3a" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", c: "#a8844a" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", c: "#5e6a72" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", c: "#5e6a72" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), c: "#8a2c26" }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#8a2c26" }
    ]
    readonly property real load: Math.max(v(d.cpu), v(d.mem))
    readonly property string cond: load < 60 ? "FINE" : (load < 85 ? "CAUTION" : "DANGER")
    readonly property color condCol: load < 60 ? "#7cd05a" : (load < 85 ? "#e8c040" : "#e8483a")
    onBeatChanged: ecg.requestPaint()
    onCondChanged: ecg.requestPaint()

    Rectangle {   // the lid
        x: 0; y: 0; width: parent.width; height: 150; radius: 10; color: "#3a2a20"
        border.color: "#1a120c"; border.width: 2
        Rectangle { x: 8; y: 8; width: parent.width - 16; height: parent.height - 16; radius: 6; color: "transparent"; border.color: "#e2cea0"; border.width: 1; opacity: 0.5 }
        Rectangle {   // the brass plaque
            x: 22; y: 22; width: 220; height: 106; radius: 4
            gradient: Gradient { GradientStop { position: 0; color: "#e4bf70" } GradientStop { position: 1; color: "#a07a30" } }
            border.color: "#6a4c18"; border.width: 1.5
            Text { x: 14; y: -6; text: Qt.formatTime(a.now, "h:mm"); color: "#2a1a08"; font.family: a.face; font.pixelSize: 66; font.weight: Font.Bold }
            Text { x: 16; y: 74; text: Qt.formatDate(a.now, "dddd, d MMMM"); color: "#3a260c"; font.family: a.face; font.pixelSize: 15; font.weight: Font.DemiBold }
            Repeater { model: [[6, 6], [208, 6], [6, 94], [208, 94]]; Rectangle { x: modelData[0]; y: modelData[1]; width: 6; height: 6; radius: 3; color: "#6a4c18" } }
        }
        Rectangle {   // the condition monitor
            x: 258; y: 22; width: parent.width - 280; height: 106; radius: 4; color: "#0c0f0c"; border.color: "#6a4c18"; border.width: 1.5
            Canvas {
                id: ecg; anchors.fill: parent; anchors.margins: 6
                onPaint: {
                    var g = getContext("2d"); g.reset(); var W = width, H = height, mid = H * 0.6
                    g.strokeStyle = "rgba(124,208,90,0.12)"; g.lineWidth = 1
                    for (var gx = 0; gx < W; gx += 12) { g.beginPath(); g.moveTo(gx, 0); g.lineTo(gx, H); g.stroke() }
                    g.strokeStyle = a.condCol; g.lineWidth = 2; g.beginPath()
                    var period = a.cond === "DANGER" ? 40 : (a.cond === "CAUTION" ? 56 : 72)
                    for (var x = 0; x <= W; x += 1) {
                        var p = ((x + a.beat) % period) / period, y = mid
                        if (p > 0.40 && p < 0.46) y = mid - (p - 0.40) / 0.06 * H * 0.5
                        else if (p >= 0.46 && p < 0.52) y = mid - H * 0.5 + (p - 0.46) / 0.06 * H * 0.75
                        else if (p >= 0.52 && p < 0.56) y = mid + H * 0.25 - (p - 0.52) / 0.04 * H * 0.25
                        if (x === 0) g.moveTo(x, y); else g.lineTo(x, y)
                    }
                    g.stroke()
                }
            }
            Text { x: 10; y: 6; text: a.cond; color: a.condCol; font.family: a.face; font.pixelSize: 18; font.weight: Font.Bold; font.letterSpacing: 2 }
        }
    }
    Rectangle {   // the case body: worn lining and an inventory grid
        id: body
        x: 0; y: 160; width: parent.width; height: 260; radius: 10; color: "#2a201a"
        border.color: "#1a120c"; border.width: 2
        Grid {
            id: grid; x: 18; y: 18; columns: 12; rows: 4; columnSpacing: 2; rowSpacing: 30
            Repeater { model: 48; Rectangle { width: 33; height: 26; color: "#1c1612"; border.color: "#5a4632"; border.width: 1 } }
        }
        Repeater {   // the items, as many cells long as their reading
            model: a.items
            Item {
                x: 18; y: 18 + index * 56; width: grid.width; height: 26
                property int cells: Math.max(1, Math.round(12 * modelData.f / 100))
                Rectangle {
                    width: parent.cells * 35 - 2; height: 26; radius: 3; color: modelData.c; border.color: Qt.darker(modelData.c, 1.6); border.width: 1.5
                    Behavior on width { enabled: a.motion; NumberAnimation { duration: 500; easing.type: Easing.OutCubic } }
                    Rectangle { x: 3; y: 3; width: parent.width - 6; height: 4; radius: 2; color: "white"; opacity: 0.18 }
                }
                Text { x: 0; y: 28; text: modelData.n; color: "#c8b48e"; font.family: a.face; font.pixelSize: 13 }
                Text { anchors.right: parent.right; y: 28; text: modelData.s; color: "#eee0c6"; font.family: a.face; font.pixelSize: 13; font.weight: Font.Bold }
            }
        }
    }
    Timer { interval: 60; running: a.motion; repeat: true; onTriggered: a.beat += 2 }
}
