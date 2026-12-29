import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A specimen label for the machine, with a pressed sprig whose leaves turn from green to rust under load.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#342c20"
    property color muted: "#7a6a54"
    property color accent: "#5c764a"
    property color link: "#744828"
    property color neutral: "#b07828"
    property color negative: "#9c3428"
    property color positive: "#567046"
    property string face: "IM FELL English"
    property date now: new Date()
    implicitWidth: 420
    implicitHeight: row.implicitHeight
    Timer { interval: 30000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }

    readonly property real load: isFinite(Number(d.cpu)) ? Number(d.cpu) : 0
    // green below 40 %, then toward amber, then rust
    function leafColor(v) {
        var t = Math.max(0, Math.min(1, (v - 40) / 50))
        var a = t < 0.5 ? s.positive : s.neutral, b = t < 0.5 ? s.neutral : s.negative, u = t < 0.5 ? t * 2 : (t - 0.5) * 2
        return Qt.rgba(a.r + (b.r - a.r) * u, a.g + (b.g - a.g) * u, a.b + (b.b - a.b) * u, 1)
    }
    onLoadChanged: sprig.requestPaint()
    function genus(h) { h = String(h || "machina"); return h.charAt(0).toUpperCase() + h.slice(1).toLowerCase() }

    RowLayout {
        id: row
        width: parent.width
        spacing: 16
        Canvas {
            id: sprig
            Layout.preferredWidth: 96; Layout.preferredHeight: 190; Layout.alignment: Qt.AlignTop
            transformOrigin: Item.Bottom   // idle: the pressed sprig sways a little from its base
            SequentialAnimation on rotation {
                id: swayA; running: false
                NumberAnimation { to: 2.6; duration: 1400; easing.type: Easing.InOutSine }
                NumberAnimation { to: -1.8; duration: 1600; easing.type: Easing.InOutSine }
                NumberAnimation { to: 0; duration: 1300; easing.type: Easing.InOutSine }
            }
            Timer { interval: 9000; running: s.motion; repeat: true; onTriggered: swayA.restart() }
            onPaint: {
                var g = getContext("2d"); g.reset()
                var ink = s.text, lc = s.leafColor(s.load)
                var pts = []
                for (var i = 0; i <= 20; i++) {
                    var t = i / 20
                    pts.push([48 + Math.sin(t * 2.6) * 10 * (1 - t * 0.3), 182 - t * 170])
                }
                g.strokeStyle = ink; g.lineWidth = 1.4; g.lineCap = "round"
                g.beginPath(); g.moveTo(pts[0][0], pts[0][1])
                for (var k = 1; k < pts.length; k++) g.lineTo(pts[k][0], pts[k][1]); g.stroke()
                for (var j = 2; j < 20; j++) {
                    var p = pts[j], side = j % 2 ? 1 : -1, L = 34 * (1 - j / 24)
                    var droop = 0.35 + 0.9 * Math.max(0, (s.load - 40) / 60)           // wilts under load
                    var ang = -Math.PI / 2 + side * (1.05 + droop * 0.5)
                    var tx = p[0] + Math.cos(ang) * L, ty = p[1] + Math.sin(ang) * L
                    var nx = -Math.sin(ang) * L * 0.3, ny = Math.cos(ang) * L * 0.3
                    g.beginPath(); g.moveTo(p[0], p[1])
                    g.quadraticCurveTo((p[0] + tx) / 2 + nx, (p[1] + ty) / 2 + ny, tx, ty)
                    g.quadraticCurveTo((p[0] + tx) / 2 - nx, (p[1] + ty) / 2 - ny, p[0], p[1])
                    g.fillStyle = lc; g.globalAlpha = 0.85; g.fill(); g.globalAlpha = 1
                    g.lineWidth = 0.7; g.stroke()
                }
            }
        }
        ColumnLayout {
            Layout.fillWidth: true
            spacing: 3
            RowLayout {
                Layout.fillWidth: true
                Text { text: "HERBARIUM"; color: s.muted; font.family: s.face; font.pixelSize: 13; font.letterSpacing: 2 }
                Item { Layout.fillWidth: true }
                Text { text: "No. " + String(Math.floor((s.d.uptime || 0) / 3600) % 10000).padStart(4, "0"); color: s.muted; font.family: s.face; font.pixelSize: 13 }
            }
            Rectangle { Layout.fillWidth: true; height: 1; color: s.text; opacity: 0.4 }
            Text { text: s.genus(s.info.host) + " " + String(s.info.os || "linux").split(" ")[0].toLowerCase(); color: s.text
                   font.family: s.face; font.italic: true; font.pixelSize: 26; Layout.topMargin: 4; elide: Text.ElideRight; Layout.fillWidth: true }
            Text { text: "Collected " + Qt.formatDate(s.now, "d MMMM yyyy"); color: s.muted; font.family: s.face; font.pixelSize: 14 }
            Item { implicitHeight: 6 }
            Repeater {
                model: [["Vigour", P.pct(s.d.cpu) + "% of the processor" + (isFinite(Number(s.d.cpuTemp)) ? ", " + Math.round(s.d.cpuTemp) + "°" : "")],
                        ["Reserves", P.pct(s.d.mem) + "% of memory in use"],
                        ["Root system", P.pct(s.d.disk) + "% of the disk filled"]].concat(P.hasGpu(s.d) ? [
                        ["Pigment", P.pct(s.d.gpu) + "% of the graphics card" + (isFinite(Number(s.d.gpuTemp)) ? ", " + Math.round(s.d.gpuTemp) + "°" : "")],
                        ["Seed bank", P.vram(s.d) + " of video memory"]] : []).concat([
                        ["Habitat", String(s.info.kernel || "—").split("-")[0] + " · " + (s.info.session || "—")],
                        ["In growth", P.uptime(s.d.uptime)]])
                RowLayout {
                    Layout.fillWidth: true; spacing: 8
                    Text { text: modelData[0]; color: s.muted; font.family: s.face; font.italic: true; font.pixelSize: 14; Layout.preferredWidth: 86 }
                    Text { text: modelData[1]; color: s.text; font.family: s.face; font.pixelSize: 15; elide: Text.ElideRight; Layout.fillWidth: true }
                }
            }
        }
    }
}
