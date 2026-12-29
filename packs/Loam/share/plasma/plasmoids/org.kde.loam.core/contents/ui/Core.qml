import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A page from a soil surveyor's field notebook. The time and site at the top; a soil core down the left, its four
// horizons each tied by a leader line to a field note: processor, memory, graphics load and video memory used / total
// (disk and swap when there's no graphics card), each with a ruled bar. A sprout grows from the core with the uptime and
// sways in the breeze now and then.
Item {
    id: lm
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#eee2d0"
    property color muted: "#ac9a84"
    property color accent: "#d6ae7a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Zilla Slab"
    readonly property color moss: "#78a640"
    readonly property color iron: "#b84a28"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 392
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: lm.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var layers: [
        { h: "O", soil: "#2e2016", n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%", note: isFinite(Number(d.cpuTemp)) ? Math.round(d.cpuTemp) + "°C at depth" : "" },
        { h: "A", soil: "#6e4c30", n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", note: P.bytes(d.memUsed, 1) + " of " + P.bytes(d.memTotal, 0) },
        gpu ? { h: "B", soil: "#a0704a", n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", note: isFinite(Number(d.gpuTemp)) ? Math.round(d.gpuTemp) + "°C at depth" : "" }
            : { h: "B", soil: "#a0704a", n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", note: P.bytes(d.diskUsed, 0) + " used" },
        gpu ? { h: "C", soil: "#c8a87e", n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), note: Math.round(v(P.vramPct(d))) + "% of the card" }
            : { h: "C", soil: "#c8a87e", n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), note: "" }
    ]
    readonly property int site: Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000)
    readonly property real days: isFinite(Number(d.uptime)) ? d.uptime / 86400 : 0

    Text { x: 0; y: 0; text: "FIELD NOTES  ·  SITE " + lm.site; color: lm.muted; font.family: lm.face; font.pixelSize: 13; font.weight: Font.DemiBold; font.letterSpacing: 2 }
    Text { x: 0; y: 16; text: Qt.formatTime(lm.now, "h:mm"); color: lm.text; font.family: lm.face; font.pixelSize: 56; font.weight: Font.DemiBold }
    Column {
        anchors.right: parent.right; y: 24; spacing: 2
        Text { anchors.right: parent.right; text: Qt.formatDate(lm.now, "dddd"); color: lm.text; font.family: lm.face; font.pixelSize: 19; font.weight: Font.DemiBold }
        Text { anchors.right: parent.right; text: Qt.formatDate(lm.now, "d MMMM yyyy"); color: lm.muted; font.family: lm.face; font.pixelSize: 16 }
    }

    Item {   // the sprout: taller the longer the machine has been up (a week makes a full sprout)
        id: sprout
        x: 24; y: 112 - height; width: 48; height: 16 + 30 * Math.min(1, lm.days / 7)
        transformOrigin: Item.Bottom
        Canvas {
            anchors.fill: parent
            onHeightChanged: requestPaint()
            onPaint: {
                var g = getContext("2d"); g.reset(); var H = height, cx = 24
                g.strokeStyle = lm.moss; g.lineWidth = 2.6; g.lineCap = "round"
                g.beginPath(); g.moveTo(cx, H); g.quadraticCurveTo(cx - 3, H * 0.5, cx, 6); g.stroke()
                g.fillStyle = "#8cc850"
                g.beginPath(); g.moveTo(cx, 10); g.quadraticCurveTo(cx - 14, -2, cx - 20, 8); g.quadraticCurveTo(cx - 10, 14, cx, 10); g.fill()
                g.beginPath(); g.moveTo(cx, 8); g.quadraticCurveTo(cx + 12, -4, cx + 20, 4); g.quadraticCurveTo(cx + 10, 12, cx, 8); g.fill()
            }
        }
        SequentialAnimation {   // idle: a breeze
            id: sway
            NumberAnimation { target: sprout; property: "rotation"; to: 9; duration: 600; easing.type: Easing.InOutSine }
            NumberAnimation { target: sprout; property: "rotation"; to: -5; duration: 700; easing.type: Easing.InOutSine }
            NumberAnimation { target: sprout; property: "rotation"; to: 2; duration: 600; easing.type: Easing.InOutSine }
            NumberAnimation { target: sprout; property: "rotation"; to: 0; duration: 500; easing.type: Easing.InOutSine }
        }
        Timer { interval: 7000; running: lm.motion; repeat: true; onTriggered: sway.restart() }
    }

    Canvas {   // the core, and the leader lines out to each note
        id: core
        x: 0; y: 110; width: parent.width; height: 248
        onWidthChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx0 = 22, cw = 52, lh = 58
            g.fillStyle = Qt.rgba(lm.text.r, lm.text.g, lm.text.b, 0.12); g.fillRect(4, 0, 88, 2)   // the ground line
            for (var i = 0; i < 4; i++) {
                var y0 = 4 + i * lh, L = lm.layers[i]
                g.fillStyle = L.soil; g.fillRect(cx0, y0, cw, lh)
                // stones and roots, the same every time
                for (var k = 0; k < 7; k++) {
                    var h = (k * 37 + i * 53) % 97
                    g.fillStyle = i < 2 ? "rgba(255,240,220,0.22)" : "rgba(40,24,12,0.28)"
                    g.beginPath(); g.ellipse(cx0 + 4 + (h % 40), y0 + 6 + (h % 44), 3 + h % 4, 2 + h % 3); g.fill()
                }
                if (i === 0) { g.strokeStyle = "rgba(160,200,110,0.55)"; g.lineWidth = 1; g.beginPath(); g.moveTo(cx0 + 26, y0); g.quadraticCurveTo(cx0 + 20, y0 + 20, cx0 + 30, y0 + 40); g.stroke() }
                g.strokeStyle = Qt.rgba(lm.muted.r, lm.muted.g, lm.muted.b, 0.7); g.lineWidth = 1; g.setLineDash([3, 3])
                g.beginPath(); g.moveTo(cx0 + cw + 4, y0 + lh / 2); g.lineTo(cx0 + cw + 26, y0 + lh / 2); g.stroke(); g.setLineDash([])
            }
            g.strokeStyle = Qt.rgba(lm.text.r, lm.text.g, lm.text.b, 0.6); g.lineWidth = 1.5; g.strokeRect(cx0, 4, cw, 4 * lh)
            // horizon letters
            g.fillStyle = "#f0e8d8"; g.font = "bold 14px '" + lm.face + "'"
            for (var j = 0; j < 4; j++) { g.fillStyle = j < 2 ? "#f0e8d8" : "#2e2016"; g.fillText(lm.layers[j].h, cx0 + 5, 4 + j * lh + 18) }
        }
    }
    onLayersChanged: core.requestPaint()

    Column {
        x: 104; y: 114; width: parent.width - 104; spacing: 0
        Repeater {
            model: lm.layers
            Item {
                width: parent.width; height: 58
                Text { x: 0; y: 2; text: modelData.n; color: lm.muted; font.family: lm.face; font.pixelSize: 15 }
                Text { anchors.right: parent.right; y: 0; text: modelData.s; color: lm.text; font.family: lm.face; font.pixelSize: modelData.s.length > 6 ? 17 : 20; font.weight: Font.DemiBold }
                Canvas {   // a ruled bar, like a pencilled reading on graph paper
                    y: 24; width: parent.width; height: 14
                    property real f: modelData.f
                    onFChanged: requestPaint()
                    onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var W = width
                        g.fillStyle = Qt.rgba(lm.muted.r, lm.muted.g, lm.muted.b, 0.22); g.fillRect(0, 3, W, 7)
                        g.fillStyle = lm.accent; g.fillRect(0, 3, W * f / 100, 7)
                        g.fillStyle = Qt.rgba(lm.muted.r, lm.muted.g, lm.muted.b, 0.8)
                        for (var t = 0; t <= 10; t++) g.fillRect(Math.min(W - 1, t * W / 10), 11, 1, t % 5 === 0 ? 3 : 2)
                    }
                }
                Text { x: 0; y: 39; text: modelData.note; visible: text !== ""; color: lm.muted; font.family: lm.face; font.pixelSize: 13 }
            }
        }
    }
    Text {
        anchors.left: parent.left; anchors.bottom: parent.bottom
        text: "in the ground " + P.uptime(d.uptime) + "   ·   load " + String(d.load || "0").split(" ")[0]
        color: lm.muted; font.family: lm.face; font.pixelSize: 14
    }
    Rectangle { anchors.right: parent.right; anchors.bottom: parent.bottom; anchors.bottomMargin: 4; width: 10; height: 7; color: lm.iron }   // the survey flag
    Rectangle { anchors.right: parent.right; anchors.rightMargin: 9; anchors.bottom: parent.bottom; width: 1.5; height: 16; color: lm.muted }
}
