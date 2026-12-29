import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Four vessels on a shelf, each filled to the level of what it measures, with a gallery label beneath.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#3e3832"
    property color muted: "#8a8074"
    property color accent: "#bc867c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cormorant Garamond"
    property date now: new Date()
    readonly property bool dark: text.r > 0.5
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 10000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real swapPct: Number(d.swapTotal) > 0 ? v(100 * Number(d.swapUsed) / Number(d.swapTotal)) : 0
    // profiles: [height fraction, half-width fraction], base first
    readonly property var shapes: ({
        bottle: [[0, .50], [.05, .52], [.55, .52], [.64, .34], [.70, .17], [.94, .17], [.97, .20], [1, .19]],
        jug: [[0, .40], [.06, .48], [.40, .52], [.62, .42], [.78, .30], [.90, .33], [1, .36]],
        tin: [[0, .50], [.98, .50], [1, .48]],
        flask: [[0, .48], [.30, .50], [.52, .44], [.62, .18], [.95, .16], [1, .19]],
        vase: [[0, .30], [.08, .40], [.30, .50], [.55, .40], [.72, .24], [.88, .22], [1, .30]]
    })
    readonly property var items: [
        { name: "processor", val: v(d.cpu), shape: "bottle", col: "#7a8594", h: 1.0 },
        { name: "memory", val: v(d.mem), shape: "jug", col: "#bc867c", h: 0.78 },
        { name: "disk", val: v(d.disk), shape: "tin", col: "#ceb284", h: 0.56 },
        { name: "swap", val: swapPct, shape: "flask", col: "#8e9c88", h: 0.86 }
    ].concat(P.hasGpu(d) ? [{ name: "graphics", val: v(d.gpu), shape: "vase", col: "#9a8aa6", h: 0.92, sub: P.vram(d) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Text { text: Qt.formatTime(s.now, "h:mm"); color: s.text; font.family: s.face; font.weight: Font.Light; font.pixelSize: 54 }
        Text { text: Qt.formatDate(s.now, "dddd, d MMMM"); color: s.muted; font.family: s.face; font.italic: true; font.pixelSize: 17; Layout.topMargin: -10 }
        Row {
            Layout.topMargin: 16
            Layout.fillWidth: true
            spacing: 0
            Repeater {
                model: s.items
                Column {
                    width: col.width / s.items.length
                    spacing: 2
                    Canvas {
                        id: cv
                        width: parent.width; height: 150
                        property real level: modelData.val
                        Behavior on level { NumberAnimation { duration: 1200; easing.type: Easing.InOutQuad } }
                        onLevelChanged: requestPaint()
                        onPaint: {
                            var g = getContext("2d"); g.reset()
                            var pr = s.shapes[modelData.shape], cx = width / 2, base = height - 8, H = (height - 14) * modelData.h, Wd = Math.min(width * 0.36, 40)
                            function outline() {
                                g.beginPath()
                                for (var i = 0; i < pr.length; i++) { var p = pr[i]; var x = cx + p[1] * Wd, y = base - p[0] * H; if (i === 0) g.moveTo(x, y); else g.lineTo(x, y) }
                                for (var j = pr.length - 1; j >= 0; j--) { var q = pr[j]; g.lineTo(cx - q[1] * Wd, base - q[0] * H) }
                                g.closePath()
                            }
                            // shadow on the shelf
                            g.fillStyle = Qt.rgba(0, 0, 0, s.dark ? 0.35 : 0.10); g.beginPath(); g.ellipse(cx - Wd * 0.7, base - 3, Wd * 2.2, 6); g.fill()
                            // the empty vessel: pale, chalky
                            outline(); g.fillStyle = Qt.lighter(modelData.col, s.dark ? 0.75 : 1.25); g.globalAlpha = 0.55; g.fill(); g.globalAlpha = 1
                            // the filled part, clipped to the vessel
                            g.save(); outline(); g.clip()
                            var top = base - H * level / 100
                            g.fillStyle = modelData.col; g.fillRect(0, top, width, base - top + 2)
                            g.fillStyle = Qt.rgba(1, 1, 1, 0.18); g.fillRect(cx - Wd, 0, Wd * 0.7, height)   // the lit side
                            g.fillStyle = Qt.rgba(0, 0, 0, 0.10); g.fillRect(cx + Wd * 0.35, 0, Wd, height)   // the turning-away side
                            g.restore()
                        }
                    }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: Math.round(modelData.val); color: s.text; font.family: s.face; font.weight: Font.Medium; font.pixelSize: 22 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.name; color: s.muted; font.family: s.face; font.italic: true; font.pixelSize: 15 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; visible: !!modelData.sub; text: modelData.sub || ""; color: s.muted; font.family: s.face; font.pixelSize: 13 }
                }
            }
        }
        Rectangle { Layout.fillWidth: true; Layout.topMargin: 14; height: 1; color: s.text; opacity: 0.12 }
        Text { Layout.topMargin: 8; text: "Natura morta (with load), " + Qt.formatDate(s.now, "yyyy"); color: s.text; font.family: s.face; font.italic: true; font.pixelSize: 16 }
        Text { text: "oil on canvas · " + (s.info.host || "this machine"); color: s.muted; font.family: s.face; font.pixelSize: 14 }
    }
    // idle: now and then a soft light passes over the table
    Item {
        anchors.fill: parent; clip: true; z: 50
        Rectangle {
            id: sweep
            width: 120; height: parent.height * 1.8; y: -parent.height * 0.4; x: -260; rotation: 14; opacity: 0.12
            gradient: Gradient { orientation: Gradient.Horizontal
                GradientStop { position: 0; color: "#00fff8e8" } GradientStop { position: 0.5; color: "#fffff8e8" } GradientStop { position: 1; color: "#00fff8e8" } }
        }
        NumberAnimation { id: sweepA; target: sweep; property: "x"; from: -260; to: s.width + 140; duration: 3600; easing.type: Easing.InOutSine }
        Timer { interval: 13000; running: s.motion; repeat: true; onTriggered: sweepA.restart() }
    }
}
