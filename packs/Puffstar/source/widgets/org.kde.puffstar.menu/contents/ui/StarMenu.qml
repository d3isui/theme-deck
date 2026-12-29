import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A game-select screen: a lavender ribbon banner holds the time, then a grid of badges, each a fat cartoon star
// that puffs up as its reading climbs. Badges for the graphics card hide when there is none.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#fff6fa"
    property color muted: "#beaabe"
    property color accent: "#ff78aa"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lilita One"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    // idle: a wave of little hops runs across the stars now and then
    property int hop: -1
    Timer { id: hopStep; interval: 110; repeat: true; onTriggered: { s.hop++; if (s.hop >= s.badges.length) { s.hop = -1; stop() } } }
    Timer { interval: 9000; running: s.motion; repeat: true; onTriggered: { s.hop = 0; hopStep.restart() } }
    readonly property var badges: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#ffde28" },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#ff78aa" }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#7ce282" },
        { n: "VIDEO MEM", s: P.vram(d).replace(" / ", "\nof ").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#b0a0ec" }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#5ad2e6" },
        { n: "HEAT", s: P.temp(d.cpuTemp), f: v(d.cpuTemp), c: "#ff9a50" },
        { n: "AWAKE", s: P.uptime(d.uptime).split(" ").slice(0, 2).join(" "), f: 50, c: "#f0b228" },
        { n: "LOAD", s: (d.load || "–").toString().split(" ")[0], f: Math.min(100, Number((d.load || "0").toString().split(" ")[0]) * 12.5), c: "#ffde28" }])

    component Star: Canvas {
        property color fill: "#ffde28"
        property real puff: 0.5
        onFillChanged: requestPaint(); onPuffChanged: requestPaint()
        onPaint: {
            var g = getContext("2d"); g.reset()
            var cx = width / 2, cy = height / 2 + 2, R = Math.min(width, height) / 2 - 6, r = R * (0.42 + 0.16 * puff)
            g.beginPath()
            for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r : R; g.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)) }
            g.closePath(); g.lineJoin = "round"
            g.lineWidth = 8; g.strokeStyle = "#140e14"; g.stroke()
            g.fillStyle = fill; g.lineWidth = 2.5; g.strokeStyle = fill; g.fill(); g.stroke()
            g.fillStyle = "rgba(255,255,255,0.8)"; g.beginPath(); g.arc(cx - R * 0.2, cy - R * 0.25, R * 0.1, 0, 2 * Math.PI); g.fill()
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        Item {   // the ribbon banner
            Layout.alignment: Qt.AlignHCenter
            width: 300; height: 70
            Rectangle { x: 0; y: 20; width: 40; height: 44; color: "#8c80bc" }
            Rectangle { x: 260; y: 20; width: 40; height: 44; color: "#8c80bc" }
            Rectangle { x: 18; y: 6; width: 264; height: 52; radius: 4; color: "#b0a0ec"; border.color: "#140e14"; border.width: 3
                Text { anchors.centerIn: parent; text: Qt.formatTime(s.now, "h:mm") + "  ·  " + Qt.formatDate(s.now, "ddd d").toUpperCase(); color: "#ffffff"; style: Text.Outline; styleColor: "#140e14"; font.family: s.face; font.pixelSize: 32 }
            }
        }
        Grid {
            Layout.alignment: Qt.AlignHCenter
            columns: 4; columnSpacing: 6; rowSpacing: 4
            Repeater {
                model: s.badges
                Item {
                    width: 104; height: 112
                    Star { width: 84; height: 84; anchors.horizontalCenter: parent.horizontalCenter; fill: modelData.c; puff: modelData.f / 100
                           y: index === s.hop ? -9 : 0; Behavior on y { NumberAnimation { duration: 170; easing.type: Easing.OutQuad } } }
                    Text { y: modelData.s.indexOf("\n") >= 0 ? 32 : 34; x: (parent.width - width) / 2; width: 56; height: modelData.s.indexOf("\n") >= 0 ? 30 : 22; lineHeight: 0.85; fontSizeMode: Text.Fit; horizontalAlignment: Text.AlignHCenter; verticalAlignment: Text.AlignVCenter; text: modelData.s; color: "#140e14"; font.family: s.face; font.pixelSize: modelData.s.indexOf("\n") >= 0 ? 11 : (modelData.s.length > 5 ? 13 : 17); minimumPixelSize: 8 }
                    Text { y: 86; width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: s.text; font.family: s.face; font.pixelSize: 14; font.letterSpacing: 1 }
                }
            }
        }
    }
}
