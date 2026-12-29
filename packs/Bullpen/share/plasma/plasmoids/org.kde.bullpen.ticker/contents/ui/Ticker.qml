import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The big board. The time sits on a slab of trading-floor yellow in heavy capitals; below it each part of the
// machine is quoted like a share: symbol, price (its reading), the change since the last tick with an arrow, and a
// little chart of its recent moves. A tape of the same quotes runs along the bottom.
Item {
    id: k
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#eceef4"
    property color muted: "#969cb0"
    property color accent: "#ffc400"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Oswald"
    property date now: new Date()
    readonly property color yel: "#ffc400"
    readonly property color up: "#28be5a"
    readonly property color down: "#e23832"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    property var hist: ({ CPU: [], MEM: [], GPU: [], VRAM: [] })
    property int lastSeq: -1
    onDChanged: {
        if (d.cpu === undefined || d.seq === lastSeq) return   // one point per real sample, not per easing frame
        lastSeq = d.seq === undefined ? -1 : d.seq
        var r = d.raw || d
        var h = hist, now = { CPU: v(r.cpu), MEM: v(r.mem), GPU: v(r.gpu), VRAM: v(P.vramPct(r)) }
        for (var s in now) { var a = h[s].slice(-23); a.push(now[s]); h[s] = a }
        hist = h
    }
    function chg(s) { var a = hist[s]; return a.length > 1 ? a[a.length - 1] - a[a.length - 2] : 0 }
    readonly property var quotes: [
        { sym: "CPU", name: "processor", px: P.pct(d.cpu) + "%" },
        { sym: "MEM", name: "memory", px: P.pct(d.mem) + "%" }
    ].concat(P.hasGpu(d) ? [
        { sym: "GPU", name: "graphics", px: P.pct(d.gpu) + "%" },
        { sym: "VRAM", name: "video memory", px: P.vram(d) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 84; color: k.yel
            Text { x: 14; anchors.verticalCenter: parent.verticalCenter; text: Qt.formatTime(k.now, "h:mm"); color: "#0e0e10"; font.family: k.face; font.pixelSize: 64; font.weight: Font.Bold }
            Column { anchors.right: parent.right; anchors.rightMargin: 14; anchors.verticalCenter: parent.verticalCenter
                Text { anchors.right: parent.right; text: "MARKET OPEN"; color: "#0e0e10"; font.family: k.face; font.pixelSize: 14; font.weight: Font.Bold; font.letterSpacing: 2 }
                Text { anchors.right: parent.right; text: Qt.formatDate(k.now, "ddd d MMM").toUpperCase(); color: "#0e0e10"; font.family: k.face; font.pixelSize: 24; font.weight: Font.Bold } }
        }
        Repeater {
            model: k.quotes
            RowLayout {
                Layout.fillWidth: true; spacing: 10
                readonly property real c: k.chg(modelData.sym)
                Text { text: modelData.sym; color: k.text; font.family: k.face; font.pixelSize: 24; font.weight: Font.Bold; Layout.preferredWidth: 62 }
                Text { text: modelData.name; color: k.muted; font.family: k.face; font.pixelSize: 14; Layout.preferredWidth: 90 }
                Canvas {
                    Layout.fillWidth: true; height: 26
                    property var pts: k.hist[modelData.sym]
                    onPtsChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var a = pts || []; if (a.length < 2) return
                        g.strokeStyle = a[a.length - 1] >= a[0] ? k.up : k.down; g.lineWidth = 2; g.beginPath()
                        for (var i = 0; i < a.length; i++) { var x = i * width / 23, y = height - 2 - a[i] / 100 * (height - 4); if (i) g.lineTo(x, y); else g.moveTo(x, y) }
                        g.stroke()
                    }
                }
                Text { text: modelData.px; color: k.text; font.family: k.face; font.pixelSize: 20; font.weight: Font.Bold; Layout.minimumWidth: 70; horizontalAlignment: Text.AlignRight }
                Text { text: (parent.c >= 0 ? "▲ " : "▼ ") + Math.abs(parent.c).toFixed(1); color: parent.c >= 0 ? k.up : k.down; font.family: k.face; font.pixelSize: 16; Layout.preferredWidth: 54; horizontalAlignment: Text.AlignRight }
            }
        }
        Rectangle {   // the tape
            Layout.fillWidth: true; implicitHeight: 26; color: "#0e0e10"; clip: true
            Text {
                id: tape; y: 3
                text: k.quotes.map(function (q) { return q.sym + " " + q.px + (k.chg(q.sym) >= 0 ? " ▲" : " ▼") }).join("    ·    ") + "    ·    "
                color: k.yel; font.family: k.face; font.pixelSize: 15; font.weight: Font.Bold
                NumberAnimation on x { from: 440; to: -tape.width; duration: 16000; loops: Animation.Infinite; running: k.visible && k.motion }
            }
        }
    }
}
