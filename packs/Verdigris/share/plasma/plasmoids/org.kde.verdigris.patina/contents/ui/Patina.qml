import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Old copper gone green. A copper arch with whiplash curls holds the clock; below it four copper rings, and teal
// patina creeps around each ring as its load rises: processor, memory, graphics load and video memory used / total
// (disk and swap when there's no graphics card). Now and then a drop of water falls from the arch.
Item {
    id: vg
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#dee8e4"
    property color muted: "#86aaa0"
    property color accent: "#8cd6c4"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Federant"
    readonly property color copper: "#c47242"
    readonly property color copperHi: "#e8a470"
    readonly property color teal: "#34a896"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 344
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: vg.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rings: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%", sub: isFinite(Number(d.cpuTemp)) ? Math.round(d.cpuTemp) + "°C" : "" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", sub: P.bytes(d.memUsed, 1) },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", sub: isFinite(Number(d.gpuTemp)) ? Math.round(d.gpuTemp) + "°C" : "" }
            : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", sub: P.bytes(d.diskUsed, 0) },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: Math.round(v(P.vramPct(d))) + "%", sub: P.vram(d) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: Number(d.swapTotal) > 0 ? Math.round(100 * d.swapUsed / d.swapTotal) + "%" : "--", sub: P.bytes(d.swapUsed, 1) }
    ]

    Canvas {   // the arch, its curls and the patina at its feet
        id: arch
        anchors.left: parent.left; anchors.right: parent.right; height: 150
        onWidthChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, cx = W / 2
            g.lineCap = "round"
            function archPath(inset) { g.beginPath(); g.moveTo(cx - 150 + inset, 146); g.lineTo(cx - 150 + inset, 86); g.bezierCurveTo(cx - 150 + inset, 20 + inset, cx + 150 - inset, 20 + inset, cx + 150 - inset, 86); g.lineTo(cx + 150 - inset, 146) }
            g.strokeStyle = "#804222"; g.lineWidth = 5; archPath(0); g.stroke()
            g.strokeStyle = vg.copper; g.lineWidth = 3; archPath(0); g.stroke()
            g.strokeStyle = vg.copperHi; g.lineWidth = 1; archPath(-1.2); g.stroke()
            g.strokeStyle = vg.teal; g.lineWidth = 1.4; archPath(8); g.stroke()
            // whiplash curls springing from the arch's shoulders
            function curl(x, y, s, f) {
                g.beginPath(); g.moveTo(x, y)
                g.bezierCurveTo(x + f * 10 * s, y - 2 * s, x + f * 14 * s, y + 8 * s, x + f * 9 * s, y + 11 * s)
                g.bezierCurveTo(x + f * 5 * s, y + 13 * s, x + f * 3 * s, y + 8 * s, x + f * 6 * s, y + 6.5 * s)
                g.bezierCurveTo(x + f * 8 * s, y + 5.5 * s, x + f * 9.5 * s, y + 8 * s, x + f * 8 * s, y + 9 * s); g.stroke()
            }
            g.strokeStyle = vg.teal; g.lineWidth = 2; curl(cx - 150, 86, 2.1, -1); curl(cx + 150, 86, 2.1, 1)
            g.strokeStyle = vg.copper; g.lineWidth = 1.6; curl(cx - 150, 112, 1.3, -1); curl(cx + 150, 112, 1.3, 1)
            // keystone leaf
            g.fillStyle = vg.copper; g.beginPath(); g.moveTo(cx, 26); g.quadraticCurveTo(cx + 9, 36, cx, 46); g.quadraticCurveTo(cx - 9, 36, cx, 26); g.fill()
            g.fillStyle = vg.teal; g.beginPath(); g.arc(cx, 36, 2.6, 0, 7); g.fill()
            // patina blooming at the arch's feet
            var spots = [[-150, 140, 5], [-146, 132, 3], [-154, 128, 2.4], [150, 138, 5], [147, 129, 3.4], [154, 124, 2]]
            g.fillStyle = vg.teal
            for (var i = 0; i < spots.length; i++) { g.globalAlpha = 0.75; g.beginPath(); g.arc(cx + spots[i][0], spots[i][1], spots[i][2], 0, 7); g.fill() }
            g.globalAlpha = 1
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 50; text: Qt.formatTime(vg.now, "h:mm"); color: vg.text; font.family: vg.face; font.pixelSize: 56 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 118; text: Qt.formatDate(vg.now, "dddd · d MMMM"); color: vg.copper; font.family: vg.face; font.pixelSize: 17 }

    Item {   // idle: a drop of water falls from the keystone and rings out
        id: dripBox; anchors.horizontalCenter: parent.horizontalCenter; y: 46; width: 40; height: 104
        Rectangle { id: drop; x: 17; y: 0; width: 6; height: 8; radius: 3; color: vg.teal; opacity: 0 }
        Rectangle { id: ring; anchors.horizontalCenter: parent.horizontalCenter; y: 96; width: 6; height: 3; radius: 2; color: "transparent"; border.color: vg.teal; border.width: 1.2; opacity: 0 }
        SequentialAnimation {
            id: dripA
            PropertyAction { target: drop; property: "y"; value: 0 }
            NumberAnimation { target: drop; property: "opacity"; to: 1; duration: 500 }
            NumberAnimation { target: drop; property: "y"; to: 92; duration: 620; easing.type: Easing.InQuad }
            PropertyAction { target: drop; property: "opacity"; value: 0 }
            ParallelAnimation {
                NumberAnimation { target: ring; property: "width"; from: 6; to: 40; duration: 700; easing.type: Easing.OutQuad }
                NumberAnimation { target: ring; property: "height"; from: 3; to: 8; duration: 700; easing.type: Easing.OutQuad }
                NumberAnimation { target: ring; property: "opacity"; from: 0.9; to: 0; duration: 700 }
            }
        }
        Timer { interval: 10000; running: vg.motion; repeat: true; onTriggered: dripA.restart() }
    }

    Row {
        id: gauges
        anchors.horizontalCenter: parent.horizontalCenter; y: 162; spacing: 10
        Repeater {
            model: vg.rings
            Column {
                width: 98; spacing: 2
                Canvas {
                    id: rc
                    width: 98; height: 92
                    property real f: modelData.f
                    onFChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var cx = 49, cy = 46, r = 38
                        g.lineCap = "butt"
                        g.strokeStyle = "#804222"; g.lineWidth = 9; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke()
                        g.strokeStyle = vg.copper; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke()
                        g.strokeStyle = vg.copperHi; g.lineWidth = 1; g.beginPath(); g.arc(cx, cy, r - 2.5, Math.PI * 1.05, Math.PI * 1.6); g.stroke()
                        // the patina spreads both ways from the bottom, like water creeping round the ring
                        var span = Math.PI * f / 100
                        if (f > 0.5) {
                            g.strokeStyle = vg.teal; g.lineWidth = 7; g.lineCap = "round"
                            g.beginPath(); g.arc(cx, cy, r, Math.PI / 2 - span, Math.PI / 2 + span); g.stroke()
                            g.strokeStyle = "#8cd6c4"; g.lineWidth = 1.2
                            g.beginPath(); g.arc(cx, cy, r + 2.4, Math.PI / 2 - span * 0.8, Math.PI / 2 + span * 0.8); g.stroke()
                        }
                    }
                }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: vg.muted; font.family: vg.face; font.pixelSize: 14 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.sub; visible: text !== ""; color: vg.muted; font.pixelSize: 12 }
            }
        }
    }
    Repeater {   // the readings sit inside the rings
        model: vg.rings
        Text {
            x: gauges.x + index * 108 + 49 - width / 2; y: gauges.y + 46 - height / 2
            text: modelData.s; color: vg.text; font.family: vg.face; font.pixelSize: modelData.s.length > 4 ? 18 : 22
        }
    }
    Text {
        anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 2
        text: "up " + P.uptime(d.uptime) + "   ·   load " + String(d.load || "0").split(" ")[0]; color: vg.muted; font.family: vg.face; font.pixelSize: 14
    }
}
