import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The machine as typewritten if-statements: each one is tested against a reading, prints its verdict, and
// gets a splat of red paint beside it when it comes true.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#101010"
    property color muted: "#646260"
    property color accent: "#c40614"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Special Elite"
    property date now: new Date()
    readonly property color red: "#c40614"
    implicitWidth: 460
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function n(x) { x = Number(x); return isFinite(x) ? x : NaN }
    readonly property var tests: [
        { cond: "if (cpu > 80)", val: n(d.cpu), lim: 80, yes: "the fans are screaming", no: "breathing fine", show: P.pct(d.cpu) + "%" },
        { cond: "if (memory > 85)", val: n(d.mem), lim: 85, yes: "running out of room", no: "plenty of room", show: P.pct(d.mem) + "%" }
    ].concat(P.hasGpu(d) ? [
        { cond: "if (gpu > 80)", val: n(d.gpu), lim: 80, yes: "drawing like mad", no: "sketching lightly", show: P.pct(d.gpu) + "%" },
        { cond: "if (vram > 90)", val: P.vramPct(d), lim: 90, yes: "out of canvas", no: "canvas to spare", show: P.vram(d) }] : []).concat([
        { cond: "if (disk > 90)", val: n(d.disk), lim: 90, yes: "the drawer is full", no: "the drawer has space", show: P.pct(d.disk) + "%" },
        { cond: "if (temp > 85)", val: n(d.cpuTemp), lim: 85, yes: "too hot to touch", no: "cool to the touch", show: P.temp(d.cpuTemp) }])

    // a splat drawn in paint: a lobed blot with a few droplets and a drip
    component Splat: Canvas {
        width: 26; height: 26
        onPaint: {
            var g = getContext("2d"); g.reset(); g.fillStyle = c.red
            g.beginPath()
            for (var i = 0; i <= 14; i++) { var a = i / 14 * 2 * Math.PI, r = 6 + (i % 3 === 0 ? 3 : 0); var x = 11 + r * Math.cos(a), y = 11 + r * 0.85 * Math.sin(a); if (i === 0) g.moveTo(x, y); else g.lineTo(x, y) }
            g.fill()
            var drops = [[22, 5, 1.4], [3, 4, 1.1], [23, 15, 1.0], [4, 19, 0.9]]
            for (var k = 0; k < drops.length; k++) { g.beginPath(); g.arc(drops[k][0], drops[k][1], drops[k][2], 0, 2 * Math.PI); g.fill() }
            g.fillRect(12, 14, 2, 10); g.beginPath(); g.arc(13, 24, 1.6, 0, 2 * Math.PI); g.fill()
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 3
        RowLayout {
            Layout.fillWidth: true
            Text { text: Qt.formatTime(c.now, "hh:mm"); color: c.text; font.family: c.face; font.pixelSize: 56; style: Text.Raised; styleColor: Qt.rgba(c.text.r, c.text.g, c.text.b, 0.25) }
            Item { Layout.fillWidth: true }
            Text { text: Qt.formatDate(c.now, "dddd\nd MMMM yyyy").toLowerCase(); color: c.muted; font.family: c.face; font.pixelSize: 15; horizontalAlignment: Text.AlignRight }
        }
        Rectangle {
            Layout.fillWidth: true; height: 2; color: c.text; opacity: 0.8; Layout.bottomMargin: 8
            Rectangle {   // idle: a drop of red paint drips from the rule now and then
                id: drop; width: 5; height: 7; radius: 2.5; color: c.red; y: 0; x: 120; opacity: 0
                SequentialAnimation {
                    id: dropA
                    PropertyAction { target: drop; property: "x"; value: 40 + Math.random() * 360 }
                    PropertyAction { target: drop; property: "y"; value: 0 }
                    NumberAnimation { target: drop; property: "opacity"; to: 1; duration: 200 }
                    NumberAnimation { target: drop; property: "height"; from: 4; to: 11; duration: 700; easing.type: Easing.InQuad }
                    ParallelAnimation {
                        NumberAnimation { target: drop; property: "y"; to: 30; duration: 600; easing.type: Easing.InQuad }
                        NumberAnimation { target: drop; property: "opacity"; to: 0; duration: 600; easing.type: Easing.InQuad }
                    }
                }
                Timer { interval: 9000; running: c.motion; repeat: true; onTriggered: dropA.restart() }
            }
        }
        Repeater {
            model: c.tests
            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                readonly property bool truth: isFinite(modelData.val) && modelData.val > modelData.lim
                Item { width: 26; height: 26; Splat { visible: parent.parent.truth } }
                ColumnLayout {
                    spacing: 0
                    Text { text: modelData.cond; color: c.muted; font.family: c.face; font.pixelSize: 15 }
                    Text { text: "  → " + (parent.parent.truth ? modelData.yes : "else: " + modelData.no); color: parent.parent.truth ? c.red : c.text; font.family: c.face; font.pixelSize: 16 }
                }
                Item { Layout.fillWidth: true }
                Text { text: modelData.show; color: c.text; font.family: c.face; font.pixelSize: 17; Layout.alignment: Qt.AlignVCenter | Qt.AlignRight }
            }
        }
    }
}
