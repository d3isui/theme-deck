import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A small glanceable card: the time, the date, and three rings for processor, memory and disk.
Item {
    id: rg
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1d1d1f"
    property color muted: "#6e6e73"
    property date now: new Date()
    implicitWidth: 380
    implicitHeight: 170
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: rg.now = new Date() }

    readonly property var rings: [
        { v: Number(d.cpu), c: "#ff375f", n: "CPU" },
        { v: Number(d.mem), c: "#30d158", n: "Memory" },
        { v: Number(d.disk), c: "#0a84ff", n: "Disk" }].concat(P.hasGpu(d) ? [{ v: Number(d.gpu), c: "#bf5af2", n: "GPU", sub: P.vram(d) }] : [])
    onDChanged: art.requestPaint()
    property real sheen: 0
    onSheenChanged: art.requestPaint()
    NumberAnimation { id: sheenA; target: rg; property: "sheen"; from: 0; to: 1; duration: 1300; easing.type: Easing.InOutSine }
    Timer { interval: 9000; running: rg.motion; repeat: true; onTriggered: sheenA.restart() }

    RowLayout {
        anchors.fill: parent
        spacing: 18
        Canvas {
            id: art
            Layout.preferredWidth: 150; Layout.preferredHeight: 150
            onPaint: {
                var c = getContext("2d"); c.reset()
                var cx = width / 2, cy = height / 2
                var n = rg.rings.length, step = n > 3 ? 16 : 19
                for (var i = 0; i < n; i++) {
                    var r = 66 - i * step, col = rg.rings[i].c, v = isFinite(rg.rings[i].v) ? rg.rings[i].v : 0
                    c.lineWidth = n > 3 ? 12.5 : 15; c.lineCap = "round"
                    c.strokeStyle = Qt.rgba(Qt.color(col).r, Qt.color(col).g, Qt.color(col).b, 0.18)
                    c.beginPath(); c.arc(cx, cy, r, 0, 2 * Math.PI); c.stroke()
                    c.strokeStyle = col
                    var end = -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, Math.min(1, v / 100))
                    c.beginPath(); c.arc(cx, cy, r, -Math.PI / 2, end); c.stroke()
                    if (rg.sheen > 0 && rg.sheen < 1) {   // idle: a light runs along each ring
                        var at = -Math.PI / 2 + (end + Math.PI / 2) * rg.sheen
                        c.strokeStyle = Qt.rgba(1, 1, 1, 0.55 * Math.sin(Math.PI * rg.sheen)); c.lineWidth = n > 3 ? 6 : 7
                        c.beginPath(); c.arc(cx, cy, r, Math.max(-Math.PI / 2, at - 0.35), at); c.stroke()
                    }
                }
            }
        }
        ColumnLayout {
            Layout.fillWidth: true
            spacing: 2
            Text { text: Qt.formatTime(rg.now, "h:mm"); color: rg.text; font.pixelSize: 48; font.weight: Font.Light }
            Text { text: Qt.formatDate(rg.now, "dddd, d MMMM"); color: rg.muted; font.pixelSize: 14 }
            Item { implicitHeight: rg.rings.length > 3 ? 2 : 6 }
            Repeater {
                model: rg.rings.length
                RowLayout {
                    spacing: 6
                    Rectangle { width: 9; height: 9; radius: 4.5; color: rg.rings[index].c }
                    Text { text: rg.rings[index].n; color: rg.muted; font.pixelSize: 14; Layout.preferredWidth: 62 }
                    Text { text: P.pct(rg.rings[index].v) + "%"; color: rg.text; font.pixelSize: 14; font.weight: Font.DemiBold }
                    Text { visible: !!rg.rings[index].sub; text: rg.rings[index].sub || ""; color: rg.muted; font.pixelSize: 13 }
                }
            }
        }
    }
}
