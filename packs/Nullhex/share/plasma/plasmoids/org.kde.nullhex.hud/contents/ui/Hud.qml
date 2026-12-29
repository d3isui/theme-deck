import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An esports overlay. The clock is the match timer in an acid slab, and each reading is a player card: a hex badge
// with the number and a slanted stat bar.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0f6f0"
    property color muted: "#96a696"
    property color accent: "#4cf028"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Chakra Petch"
    property date now: new Date()
    readonly property color acid: "#4cf028"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    property int hexIdx: -1
    Timer { id: hexStep; interval: 160; repeat: true; onTriggered: { h.hexIdx++; if (h.hexIdx >= h.cards.length) { h.hexIdx = -1; stop() } } }
    Timer { interval: 9000; running: h.motion; repeat: true; onTriggered: { h.hexIdx = 0; hexStep.restart() } }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var cards: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d), f: v(P.vramPct(d)) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true; spacing: 0
            Rectangle { implicitWidth: tm.implicitWidth + 40; implicitHeight: 78; color: h.acid
                Text { id: tm; anchors.centerIn: parent; text: Qt.formatTime(h.now, "h:mm"); color: "#161818"; font.family: h.face; font.pixelSize: 60; font.weight: Font.Bold } }
            Canvas { width: 30; height: 78; onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#4cf028"; g.beginPath(); g.moveTo(0, 0); g.lineTo(30, 0); g.lineTo(0, 78); g.closePath(); g.fill() } }
            Item { Layout.fillWidth: true }
            Column {
                Text { anchors.right: parent.right; text: "MATCH DAY"; color: h.muted; font.family: h.face; font.pixelSize: 13; font.weight: Font.Bold; font.letterSpacing: 3 }
                Text { anchors.right: parent.right; text: Qt.formatDate(h.now, "ddd d MMM").toUpperCase(); color: h.text; font.family: h.face; font.pixelSize: 22; font.weight: Font.Bold }
            }
        }
        Repeater {
            model: h.cards
            RowLayout {
                Layout.fillWidth: true; spacing: 10
                Canvas {
                    width: 46; height: 40
                    scale: index === h.hexIdx ? 1.18 : 1   // idle: the badges light up in turn now and then
                    Behavior on scale { NumberAnimation { duration: 140; easing.type: Easing.OutQuad } }
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#4cf028"; g.beginPath()
                        for (var i = 0; i < 6; i++) { var a = Math.PI / 6 + i * Math.PI / 3; g.lineTo(23 + 20 * Math.cos(a), 20 + 20 * Math.sin(a)) } g.closePath(); g.fill()
                        g.fillStyle = "#161818"; g.beginPath(); for (var k = 0; k < 6; k++) { var b = Math.PI / 6 + k * Math.PI / 3; g.lineTo(23 + 15 * Math.cos(b), 20 + 15 * Math.sin(b)) } g.closePath(); g.fill() }
                    Text { anchors.centerIn: parent; text: modelData.n; color: "#4cf028"; font.family: h.face; font.pixelSize: modelData.n.length > 3 ? 9 : 11; font.weight: Font.Bold }
                }
                Canvas {
                    Layout.fillWidth: true; height: 20
                    property real f: modelData.f
                    onFChanged: requestPaint(); onWidthChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); var W = width, k = 10
                        g.fillStyle = "rgba(128,140,128,0.25)"; g.beginPath(); g.moveTo(k, 0); g.lineTo(W, 0); g.lineTo(W - k, 20); g.lineTo(0, 20); g.closePath(); g.fill()
                        var e = Math.max(k + 2, W * f / 100); g.fillStyle = f > 85 ? "#ff5046" : "#4cf028"; g.beginPath(); g.moveTo(k, 0); g.lineTo(e, 0); g.lineTo(e - k, 20); g.lineTo(0, 20); g.closePath(); g.fill() }
                }
                Text { text: modelData.s; color: h.text; font.family: h.face; font.pixelSize: 18; font.weight: Font.Bold; Layout.minimumWidth: 104; horizontalAlignment: Text.AlignRight }
            }
        }
    }
}
