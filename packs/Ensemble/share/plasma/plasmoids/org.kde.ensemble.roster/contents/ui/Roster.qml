import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A team-up poster pyramid. The time headlines at the top in italic chrome; under it the cast stands in rows that
// widen downwards, each a lit portrait ring whose rim fills with its reading. Two light beams slice the backdrop.
Item {
    id: r
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#eeecfc"
    property color muted: "#a096cc"
    property color accent: "#9678ff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Russo One"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var cast: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#6eaaff" },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#dc46c8" }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#ff5a5a" },
        { n: "VIDEO MEM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#e2b050" }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#6edca0" }])
    // rows of 2 then 3 (or 3 alone without a graphics card)
    readonly property var rows: cast.length > 3 ? [cast.slice(0, 2), cast.slice(2)] : [cast]

    component Portrait: Item {
        property var m: ({})
        width: 104; height: 116
        Canvas {
            id: ring; width: 92; height: 92; anchors.horizontalCenter: parent.horizontalCenter
            property real f: parent.m.f || 0
            property color c: parent.m.c || "#fff"
            onFChanged: requestPaint(); onCChanged: requestPaint()
            onPaint: {
                var g = getContext("2d"); g.reset(); var cx = 46, cy = 46
                var bg = g.createRadialGradient(cx - 10, cy - 14, 4, cx, cy, 40)
                bg.addColorStop(0, Qt.rgba(c.r, c.g, c.b, 0.45)); bg.addColorStop(1, Qt.rgba(0.08, 0.05, 0.18, 0.9))
                g.fillStyle = bg; g.beginPath(); g.arc(cx, cy, 38, 0, 2 * Math.PI); g.fill()
                g.lineWidth = 3; g.strokeStyle = Qt.rgba(1, 1, 1, 0.15); g.beginPath(); g.arc(cx, cy, 42, 0, 2 * Math.PI); g.stroke()
                g.lineWidth = 5; g.lineCap = "round"; g.strokeStyle = c; g.beginPath(); g.arc(cx, cy, 42, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, f / 100)); g.stroke()
            }
            Text { anchors.centerIn: parent; text: parent.parent.m.s || ""; color: "white"; font.family: r.face; font.pixelSize: (parent.parent.m.s || "").length > 6 ? 12 : 20; font.italic: true }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 96; text: parent.m.n || ""; color: r.muted; font.family: r.face; font.pixelSize: 13; font.letterSpacing: 1 }
    }

    Canvas {   // the backdrop beams
        anchors.fill: parent; z: -1
        onWidthChanged: requestPaint(); onHeightChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset()
            function beam(x0, x1, col, a) { var gr = g.createLinearGradient(width, 0, 0, height); gr.addColorStop(0, Qt.rgba(col[0], col[1], col[2], a)); gr.addColorStop(1, Qt.rgba(col[0], col[1], col[2], 0))
                g.fillStyle = gr; g.beginPath(); g.moveTo(width, x0); g.lineTo(width, x0 + 6); g.lineTo(0, x1 + 30); g.lineTo(0, x1); g.closePath(); g.fill() }
            beam(0, height * 0.7, [0.43, 0.67, 1], 0.5); beam(30, height, [0.86, 0.27, 0.78], 0.35)
        }
    }
    ColumnLayout {
        id: col
        width: parent.width
        spacing: 4
        Item {
            Layout.fillWidth: true; implicitHeight: 92
            Text { id: t; anchors.horizontalCenter: parent.horizontalCenter; y: 2; text: Qt.formatTime(r.now, "h:mm"); font.family: r.face; font.pixelSize: 64; font.italic: true; color: "#e2b050" }
            Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.horizontalCenterOffset: -2; y: 0; text: t.text; font: t.font
                color: "#e6eaf6"; style: Text.Raised; styleColor: "#8c98c0" }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 72; text: Qt.formatDate(r.now, "dddd  ·  d MMMM").toUpperCase(); color: r.muted; font.family: r.face; font.pixelSize: 13; font.letterSpacing: 4 }
        }
        Repeater {
            model: r.rows
            Row { Layout.alignment: Qt.AlignHCenter; spacing: 8; Repeater { model: modelData; Portrait { m: modelData } } }
        }
    }

    // idle: a soft light passes over now and then
    Item {
        anchors.fill: parent; clip: true; z: 50
        Rectangle {
            id: sweep
            width: 90; height: parent.height * 1.8; y: -parent.height * 0.4; x: -width * 2; rotation: 18; opacity: 0.12
            gradient: Gradient { orientation: Gradient.Horizontal
                GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#ffffffff" } GradientStop { position: 1; color: "#00ffffff" } }
        }
        NumberAnimation { id: sweepA; target: sweep; property: "x"; from: -sweep.width * 2; to: r.width + sweep.width; duration: 2600; easing.type: Easing.InOutSine }
        Timer { interval: 10000; running: r.motion; repeat: true; onTriggered: sweepA.restart() }
    }
}
