import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A translucent hologram console. A ring of light fills around the time as the processor works; glowing data towers
// rise for memory, the graphics card, its memory and disk; a scan line sweeps the whole panel.
Item {
    id: u
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ecf6ff"
    property color muted: "#96b4e6"
    property color accent: "#82c8ff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Orbitron"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight + 20
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: u.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: ringc.requestPaint()
    readonly property var towers: [
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)) }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk) }])
    property real scan: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (u.visible) && u.motion
        onTriggered: { var lo = 0, span = (1) - lo; u.scan = lo + ((u.scan - lo) + span * 83 / (3000)) % span }
    }

    Rectangle { anchors.fill: parent; radius: 6; color: "#0a2468"; border.color: "#5a96f0"; border.width: 1.5; opacity: 0.92 }
    Rectangle { x: 2; width: parent.width - 4; height: 2; y: 2 + u.scan * (parent.height - 6); color: "#ecf6ff"; opacity: 0.35 }
    ColumnLayout {
        id: col
        x: 14; y: 10; width: parent.width - 28; spacing: 8
        RowLayout {
            Layout.fillWidth: true; spacing: 12
            Canvas {
                id: ringc; width: 150; height: 150
                onPaint: {
                    var g = getContext("2d"); g.reset(); var cx = 75, cy = 75, f = u.v(u.d.cpu) / 100
                    var halo = g.createRadialGradient(cx, cy, 40, cx, cy, 74); halo.addColorStop(0, "rgba(130,200,255,0)"); halo.addColorStop(0.6, "rgba(130,200,255,0.35)"); halo.addColorStop(1, "rgba(130,200,255,0)")
                    g.fillStyle = halo; g.fillRect(0, 0, 150, 150)
                    g.lineWidth = 10; g.strokeStyle = "rgba(236,246,255,0.18)"; g.beginPath(); g.arc(cx, cy, 58, 0, 2 * Math.PI); g.stroke()
                    g.strokeStyle = "#ecf6ff"; g.lineCap = "round"; g.beginPath(); g.arc(cx, cy, 58, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, f)); g.stroke()
                    g.fillStyle = "#ecf6ff"; g.textAlign = "center"; g.font = "bold 30px '" + u.face + "'"; g.fillText(Qt.formatTime(u.now, "h:mm"), cx, cy + 4)
                    g.font = "bold 11px '" + u.face + "'"; g.fillStyle = "#82c8ff"; g.fillText("CPU " + Math.round(f * 100) + "%", cx, cy + 24)
                }
            }
            Row {
                Layout.fillWidth: true; spacing: 10; height: 150
                Repeater {
                    model: u.towers
                    Item {
                        width: 56; height: 150
                        Rectangle { y: 4; x: 12; width: 32; height: 104; color: "transparent"; border.color: "#5a96f0"; border.width: 1
                            Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 2; x: 2; width: parent.width - 4; height: Math.max(3, (parent.height - 4) * modelData.f / 100)
                                gradient: Gradient { GradientStop { position: 0; color: "#ecf6ff" } GradientStop { position: 1; color: "#1e64e6" } } }
                            Repeater { model: 6; Rectangle { x: 2; y: 8 + index * 16; width: parent.width - 4; height: 1; color: "#0a2468"; opacity: 0.6 } } }
                        Column { id: lbl; y: 114; anchors.horizontalCenter: parent.horizontalCenter
                            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#ecf6ff"; font.family: u.face; font.pixelSize: modelData.s.length > 5 ? 8 : 12; font.weight: Font.Bold }
                            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#82c8ff"; font.family: u.face; font.pixelSize: 10 } }
                    }
                }
            }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(u.now, "dddd d MMMM").toUpperCase(); color: "#96b4e6"; font.family: u.face; font.pixelSize: 11; font.letterSpacing: 3 }
    }
}
