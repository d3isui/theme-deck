import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A sheet of graph paper with everything labelled. The time is punched into black label tape, the date into purple,
// and each reading (processor, memory, graphics load, video memory used / total) gets its own strip of coloured tape
// that grows along a ruler as the reading climbs.
Item {
    id: l
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#221c28"
    property color muted: "#6e6878"
    property color accent: "#703896"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rubik Mono One"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 330
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: l.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var strips: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#f59e38" },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#703896" }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#e8382c" },
        { n: "VRAM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#1e6ebe" }] : [])

    Rectangle { anchors.fill: parent; color: "#f6f4ec" }
    Canvas {
        anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.strokeStyle = "#c8d6ea"; g.lineWidth = 1
            for (var x = 0.5; x < W; x += 12) { g.globalAlpha = (Math.round(x - 0.5) % 60 === 0) ? 0.9 : 0.45; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke() }
            for (var y = 0.5; y < H; y += 12) { g.globalAlpha = (Math.round(y - 0.5) % 60 === 0) ? 0.9 : 0.45; g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
            g.globalAlpha = 1; g.fillStyle = "#e8382c"; g.fillRect(0, 0, 6, H)
        }
    }
    component Strip: Item {
        id: st
        property color c: "#1e1a20"
        property string label: ""
        property int px: 20
        readonly property real tw: lbl.implicitWidth
        property real len: tw + 40
        width: len; height: px + 18
        Rectangle { width: parent.width - st.height / 2; height: parent.height; color: st.c }
        Rectangle { width: parent.width - st.height / 2; height: 2; color: "white"; opacity: 0.25 }
        Canvas {
            x: parent.width - st.height / 2; width: st.height / 2; height: st.height
            onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = st.c; g.beginPath(); g.moveTo(0, 0); g.lineTo(width, 0); g.lineTo(0, height / 2); g.lineTo(width, height); g.lineTo(0, height); g.closePath(); g.fill() }
        }
        Text { id: lbl; x: 12; anchors.verticalCenter: parent.verticalCenter; text: st.label; color: "#faf8f0"; style: Text.Raised; styleColor: Qt.darker(st.c, 1.6); font.family: l.face; font.pixelSize: st.px }
    }
    Strip {   // the time re-prints itself, sliding out of the label maker, when the minute changes
        id: timeTape; x: 24; y: 18; c: "#1e1a20"; px: 46; label: Qt.formatTime(l.now, "hh:mm")
        property real reveal: 1
        width: len * reveal; clip: true
        onLabelChanged: if (l.motion) printA.restart()
        NumberAnimation { id: printA; target: timeTape; property: "reveal"; from: 0.15; to: 1; duration: 650; easing.type: Easing.OutCubic }
    }
    Strip { x: 24; y: 92; c: "#703896"; px: 14; label: Qt.formatDate(l.now, "ddd d MMM").toUpperCase() }
    Column {
        x: 24; y: 136; spacing: 8
        Repeater {
            model: l.strips
            Strip { c: modelData.c; px: 13; label: modelData.n + " " + modelData.s; len: Math.max(tw + 40, (l.width - 48) * modelData.f / 100) }
        }
    }
    Canvas {
        x: 24; width: parent.width - 48; height: 14; y: parent.height - 24
        onPaint: {
            var g = getContext("2d"); g.reset(); g.fillStyle = "#6e6878"; g.fillRect(0, 0, width, 1.5)
            for (var i = 0; i <= 20; i++) { var x = Math.round(i * (width - 1) / 20); g.fillRect(x, 0, 1.2, i % 5 === 0 ? 9 : 4) }
        }
    }
}
