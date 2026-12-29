import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The time, a heat level (one star per 20% of processor), cash (free memory, a dollar a megabyte)
// and whatever the radio is playing this hour.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ffecf6"
    property color muted: "#b696c0"
    property color accent: "#ff40a0"
    property color link: "#40e0ff"
    property color neutral; property color negative; property color positive
    property string face: "Righteous"
    property date now: new Date()
    readonly property bool dark: text.r > 0.5
    readonly property color pink: dark ? "#ff40a0" : "#f0508c"
    readonly property color cyan: dark ? "#40e0ff" : "#00a8aa"
    implicitWidth: 400
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property int heat: Math.min(5, Math.ceil(v(d.cpu) / 20))
    readonly property real freeMB: { var f = Number(d.memTotal) - Number(d.memUsed); return isFinite(f) ? f / 1048576 : 0 }
    readonly property var stations: ["Flamingo FM", "Night Drive 98.3", "Bass Bay 101", "Coastline Talk", "Palm Static", "Sunset Soul 92"]
    function cash(n) { return "$" + Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",") }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Item {
            Layout.fillWidth: true; implicitHeight: 78
            // neon: a soft copy behind, the tube in front
            Text { x: 2; y: 2; text: Qt.formatTime(h.now, "h:mm AP").split(" ")[0]; color: h.pink; opacity: h.dark ? 0.45 : 0.25; font.family: h.face; font.pixelSize: 72 }
            Text { x: 0; y: 0; text: Qt.formatTime(h.now, "h:mm AP").split(" ")[0]; color: h.dark ? "#ffe6f4" : h.text; style: h.dark ? Text.Outline : Text.Normal; styleColor: h.pink; font.family: h.face; font.pixelSize: 72 }
            Text {   // idle: the AM/PM neon sputters now and then
                id: ampm
                SequentialAnimation {
                    id: neonA
                    PropertyAction { target: ampm; property: "opacity"; value: 0.25 } PauseAnimation { duration: 80 }
                    PropertyAction { target: ampm; property: "opacity"; value: 1 } PauseAnimation { duration: 120 }
                    PropertyAction { target: ampm; property: "opacity"; value: 0.4 } PauseAnimation { duration: 60 }
                    PropertyAction { target: ampm; property: "opacity"; value: 1 }
                }
                Timer { interval: 11000; running: h.motion; repeat: true; onTriggered: neonA.restart() }
                anchors.right: parent.right; anchors.bottom: parent.bottom; anchors.bottomMargin: 12; text: Qt.formatTime(h.now, "AP"); color: h.cyan; font.family: h.face; font.pixelSize: 24 }
        }
        Text { text: Qt.formatDate(h.now, "dddd, MMMM d"); color: h.muted; font.family: h.face; font.pixelSize: 16 }
        RowLayout {
            Layout.topMargin: 16
            spacing: 6
            Text { text: "HEAT"; color: h.text; font.family: h.face; font.pixelSize: 16; Layout.rightMargin: 6 }
            Repeater {
                model: 5
                Canvas {
                    width: 28; height: 28
                    property bool lit: index < h.heat
                    onLitChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); g.beginPath()
                        for (var i = 0; i < 10; i++) {
                            var a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 5.5 : 13
                            var x = 14 + r * Math.cos(a), y = 15 + r * Math.sin(a)
                            if (i === 0) g.moveTo(x, y); else g.lineTo(x, y)
                        }
                        g.closePath()
                        if (lit) { g.fillStyle = "#ffce5a"; g.fill() }
                        g.lineWidth = 2; g.strokeStyle = lit ? "#ff8a3c" : (h.dark ? "rgba(255,255,255,0.35)" : "rgba(0,0,0,0.25)"); g.stroke()
                    }
                }
            }
        }
        RowLayout {
            Layout.topMargin: 8
            Text { text: "CASH"; color: h.text; font.family: h.face; font.pixelSize: 16; Layout.rightMargin: 12 }
            Text { text: h.cash(h.freeMB); color: h.dark ? "#78f0b4" : "#00a06e"; font.family: h.face; font.pixelSize: 28 }
        }
        RowLayout {   // the graphics card: turbo is its load, the trunk is its memory
            Layout.topMargin: 8; visible: P.hasGpu(h.d)
            Text { text: "TURBO"; color: h.text; font.family: h.face; font.pixelSize: 16; Layout.rightMargin: 6 }
            Text { text: P.pct(h.d.gpu) + "%"; color: h.cyan; font.family: h.face; font.pixelSize: 24 }
            Item { Layout.fillWidth: true }
            Text { text: "TRUNK"; color: h.text; font.family: h.face; font.pixelSize: 16; Layout.rightMargin: 6 }
            Text { text: P.vram(h.d); color: h.pink; font.family: h.face; font.pixelSize: 20 }
        }
        Rectangle { Layout.fillWidth: true; Layout.topMargin: 12; height: 2; radius: 1; color: h.cyan; opacity: 0.7 }
        RowLayout {
            Layout.topMargin: 6
            Text { text: "ON THE RADIO"; color: h.muted; font.family: h.face; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { text: h.stations[h.now.getHours() % h.stations.length]; color: h.pink; font.family: h.face; font.pixelSize: 18 }
        }
    }
}
