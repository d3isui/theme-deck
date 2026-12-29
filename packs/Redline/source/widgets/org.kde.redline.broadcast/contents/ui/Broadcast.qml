import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An emergency broadcast drawn as a manga panel. Orange-red scanlines run behind rows of repeating katakana ("sync,
// sync, sync…"); a huge red brush character in a thick black outline stands to one side; the time is inked in black
// with drips running from it; and each reading is a black ink bar with a purple halftone tail.
Item {
    id: r
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#0c080a"
    property color muted: "#6e544c"
    property color accent: "#ec481e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Potta One"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 360
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    // idle: one ink drip slowly lengthens and draws back
    property real drip: 0
    onDripChanged: drips.requestPaint()
    SequentialAnimation {
        id: dripA
        NumberAnimation { target: r; property: "drip"; to: 1; duration: 1800; easing.type: Easing.InOutSine }
        NumberAnimation { target: r; property: "drip"; to: 0; duration: 1400; easing.type: Easing.InOutSine }
    }
    Timer { interval: 10000; running: r.motion; repeat: true; onTriggered: dripA.restart() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var bars: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d).replace(/\.0G/g, "G"), f: v(P.vramPct(d)) }] : [])

    Rectangle { anchors.fill: parent; color: "#ec481e"; clip: true
        Column { y: 8; x: 6; spacing: 2
            Repeater { model: 13; Text { text: "シンクロシンクロシンクロシンクロ"; color: "#0c080a"; opacity: 0.28; font.family: r.face; font.pixelSize: 22 } } }
        Repeater { model: 90; Rectangle { y: index * 4; width: parent.width; height: 1.6; color: "#be2814"; opacity: 0.45 } }
        Canvas {   // ink drips from the top
            id: drips
            anchors.fill: parent
            onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#0c080a"; g.fillRect(0, 0, width, 14)
                var ds = [[30, 10, 60], [70, 18, 110], [120, 8, 40], [150, 22, 140], [210, 12, 80], [260, 16, 120], [300, 8, 50], [330, 20, 100]]
                for (var i = 0; i < ds.length; i++) { var x = ds[i][0], w = ds[i][1], h = ds[i][2] + (i === 3 ? 26 * r.drip : 0); g.fillRect(x, 0, w, h - w / 2); g.beginPath(); g.arc(x + w / 2, h - w / 2, w / 2, 0, Math.PI); g.fill() } }
        }
    }
    Text {   // the brush character
        anchors.right: parent.right; anchors.rightMargin: 6; y: 70
        text: "天\n使"; lineHeight: 0.86; color: "#e80c16"; style: Text.Outline; styleColor: "#0c080a"; font.family: r.face; font.pixelSize: 104
    }
    Text { x: 16; y: 150; text: Qt.formatTime(r.now, "h:mm"); color: "#0c080a"; style: Text.Outline; styleColor: "#f4ece2"; font.family: r.face; font.pixelSize: 76 }
    Text { x: 20; y: 238; text: Qt.formatDate(r.now, "ddd d MMM").toUpperCase(); color: "#f4ece2"; style: Text.Outline; styleColor: "#0c080a"; font.family: r.face; font.pixelSize: 18 }
    Column {
        x: 16; y: 270; width: parent.width - 170; spacing: 4
        Repeater {
            model: r.bars
            Row {
                spacing: 6
                Text { width: 44; text: modelData.n; color: "#0c080a"; font.family: r.face; font.pixelSize: 13 }
                Item { width: 130; height: 14
                    Rectangle { width: parent.width * Math.max(0.03, modelData.f / 100); height: 14; color: "#0c080a" }
                    Row { x: parent.width * Math.max(0.03, modelData.f / 100) + 2; y: 3; spacing: 2; Repeater { model: 5; Rectangle { width: 8 - index * 1.4; height: width; radius: width / 2; color: "#8654ba" } } } }
                Text { text: modelData.s; color: "#0c080a"; style: Text.Outline; styleColor: "#f4ece2"; font.family: r.face; font.pixelSize: 14 }
            }
        }
    }
}
