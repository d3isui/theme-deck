import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An adventurer's belt framed in iron and gold. Two great orbs flank the time: blood red fills with the processor,
// deep blue with memory. Between them hang flasks that fill for the graphics card, its memory, the disk and heat.
Item {
    id: f
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e2ded2"
    property color muted: "#969692"
    property color accent: "#c4a060"
    property color link; property color neutral; property color negative; property color positive
    property string face: "IM FELL English SC"
    property date now: new Date()
    readonly property color gold: "#c4a060"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var flasks: (P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#d8a030" },
        { n: "VIDEO MEM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#4ab08a" }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#8a7ab8" },
        { n: "HEAT", s: P.temp(d.cpuTemp), f: v(d.cpuTemp), c: "#d86a3a" }])

    // idle: now and then the potions slosh in their flasks
    property real slosh: 0
    SequentialAnimation {
        id: sloshA
        NumberAnimation { target: f; property: "slosh"; to: -5; duration: 260; easing.type: Easing.OutQuad }
        NumberAnimation { target: f; property: "slosh"; to: 3.5; duration: 320; easing.type: Easing.InOutQuad }
        NumberAnimation { target: f; property: "slosh"; to: -1.5; duration: 300; easing.type: Easing.InOutQuad }
        NumberAnimation { target: f; property: "slosh"; to: 0; duration: 340; easing.type: Easing.OutQuad }
    }
    Timer { interval: 8000; running: f.motion; repeat: true; onTriggered: sloshA.restart() }
    component Orb: Canvas {
        property real level: 0
        property real slosh: f.slosh
        onSloshChanged: requestPaint()
        property color hi; property color lo
        width: 120; height: 120
        onLevelChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = 60, cy = 60, r = 50
            g.fillStyle = "#0c0e12"; g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.fill()
            g.save(); g.beginPath(); g.arc(cx, cy, r - 2, 0, 2 * Math.PI); g.clip()
            var top = cy + r - 2 * r * level / 100 + slosh
            var gr = g.createLinearGradient(0, top, 0, cy + r); gr.addColorStop(0, hi); gr.addColorStop(1, lo)
            g.fillStyle = gr; g.fillRect(0, top, 120, 120)
            g.fillStyle = Qt.rgba(1, 1, 1, 0.25); g.fillRect(0, top, 120, 2)
            g.restore()
            g.strokeStyle = "#785c32"; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, r + 2, 0, 2 * Math.PI); g.stroke()
            g.strokeStyle = "#c4a060"; g.lineWidth = 1.5; g.beginPath(); g.arc(cx, cy, r + 5, 0, 2 * Math.PI); g.stroke()
            g.beginPath(); g.arc(cx, cy, r - 1, 0, 2 * Math.PI); g.stroke()
            g.fillStyle = "rgba(255,255,255,0.18)"; g.beginPath(); g.ellipse(cx - 30, cy - 40, 34, 20); g.fill()
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            Layout.fillWidth: true
            Column { spacing: 2
                Orb { level: f.v(f.d.cpu); hi: "#d8262c"; lo: "#4a0608" }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: "PROCESSOR " + P.pct(f.d.cpu) + "%"; color: f.muted; font.family: f.face; font.pixelSize: 14 } }
            Column {
                Layout.fillWidth: true; spacing: 4
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatTime(f.now, "h:mm"); color: f.gold; font.family: f.face; font.pixelSize: 52 }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 140; height: 1.5; color: f.gold }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatDate(f.now, "dddd"); color: f.text; font.family: f.face; font.pixelSize: 18 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatDate(f.now, "d MMMM"); color: f.muted; font.family: f.face; font.pixelSize: 15 }
            }
            Column { spacing: 2
                Orb { level: f.v(f.d.mem); hi: "#3a6ad8"; lo: "#081a4a" }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: "MEMORY " + P.pct(f.d.mem) + "%"; color: f.muted; font.family: f.face; font.pixelSize: 14 } }
        }
        Rectangle { Layout.fillWidth: true; height: 2; color: "#785c32" }
        Row {
            Layout.alignment: Qt.AlignHCenter; spacing: 18
            Repeater {
                model: f.flasks
                Column {
                    spacing: 3
                    Item {
                        anchors.horizontalCenter: parent.horizontalCenter; width: 40; height: 70
                        Rectangle { x: 14; y: 0; width: 12; height: 8; radius: 2; color: "#785c32" }   // the stopper
                        Rectangle { x: 15; y: 8; width: 10; height: 14; color: "#1a1e24"; border.color: "#c4a060"; border.width: 1 }
                        Rectangle { id: body; x: 2; y: 20; width: 36; height: 50; radius: 10; color: "#0c0e12"; border.color: "#c4a060"; border.width: 1.5; clip: true
                            Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 2; x: 2; width: parent.width - 4; radius: 8
                                height: Math.max(3, (parent.height - 4) * modelData.f / 100); color: modelData.c; opacity: 0.9 } }
                    }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: f.text; font.family: f.face; font.pixelSize: 14 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: f.muted; font.family: f.face; font.pixelSize: 11 }
                }
            }
        }
    }
}
