import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A brilliant-cut gem. Its clarity is how much room your system has left: load clouds it over.
Item {
    id: gm
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color tint: "#e85b9a"
    property color text: "#4c2840"
    property color muted: "#966e87"
    property color gold: "#d8a84a"
    property bool animate: true
    implicitWidth: 280
    implicitHeight: col.implicitHeight

    // load: worst of cpu, memory and heat
    readonly property real load: Math.max(isFinite(d.cpu) ? d.cpu : 0, isFinite(d.mem) ? d.mem * 0.9 : 0,
                                          isFinite(d.cpuTemp) ? Math.max(0, (d.cpuTemp - 45) * 2) : 0, isFinite(d.gpu) ? d.gpu * 0.9 : 0)
    property real murk: Math.max(0, Math.min(1, (load - 15) / 85))
    Behavior on murk { NumberAnimation { duration: 1500; easing.type: Easing.InOutSine } }
    onMurkChanged: art.requestPaint()
    property real spin: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (gm.animate && gm.visible && gm.murk > 0.05) && gm.motion
        onTriggered: { var lo = 0, span = (6.283) - lo; gm.spin = lo + ((gm.spin - lo) + span * 83 / (9000)) % span }
    }
    onSpinChanged: art.requestPaint()

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Canvas {
            id: art
            Layout.alignment: Qt.AlignHCenter
            width: 220; height: 220
            onPaint: {
                var c = getContext("2d"); c.reset()
                var cx = width / 2, cy = height / 2, R = width * 0.40
                var col = gm.tint
                function shade(k) { return Qt.rgba(Math.min(1, col.r * k), Math.min(1, col.g * k), Math.min(1, col.b * k), 1) }
                // glow
                var gl = c.createRadialGradient(cx, cy, R * 0.6, cx, cy, R * 1.25)
                gl.addColorStop(0, Qt.rgba(col.r, col.g, col.b, 0.35 * (1 - gm.murk))); gl.addColorStop(1, Qt.rgba(col.r, col.g, col.b, 0))
                c.fillStyle = gl; c.beginPath(); c.arc(cx, cy, R * 1.25, 0, 2 * Math.PI); c.fill()
                // octagonal brilliant: table + crown facets
                var n = 8, pts = [], inner = []
                for (var i = 0; i < n; i++) {
                    var a = -Math.PI / 2 + i * 2 * Math.PI / n
                    pts.push([cx + Math.cos(a) * R, cy + Math.sin(a) * R])
                    inner.push([cx + Math.cos(a + Math.PI / n) * R * 0.55, cy + Math.sin(a + Math.PI / n) * R * 0.55])
                }
                for (var f = 0; f < n; f++) {
                    var p1 = pts[f], p2 = pts[(f + 1) % n], q = inner[f], qp = inner[(f + n - 1) % n]
                    var lit = 0.75 + 0.45 * Math.cos(f * 2 * Math.PI / n + 2.2)
                    c.fillStyle = shade(lit); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.lineTo(q[0], q[1]); c.closePath(); c.fill()
                    c.fillStyle = shade(lit * 0.85); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(q[0], q[1]); c.lineTo(qp[0], qp[1]); c.closePath(); c.fill()
                }
                c.fillStyle = shade(1.15); c.beginPath(); c.moveTo(inner[0][0], inner[0][1])
                for (var k = 1; k < n; k++) c.lineTo(inner[k][0], inner[k][1]); c.closePath(); c.fill()
                // the murk: dark swirls that thicken with load
                if (gm.murk > 0.02) {
                    c.save(); c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (var m = 1; m < n; m++) c.lineTo(pts[m][0], pts[m][1]); c.closePath(); c.clip()
                    for (var s = 0; s < 5; s++) {
                        var ang = gm.spin + s * 1.256, rr = R * (0.25 + 0.15 * s)
                        var gx = cx + Math.cos(ang) * R * 0.25, gy = cy + Math.sin(ang * 1.3) * R * 0.25
                        var g2 = c.createRadialGradient(gx, gy, 0, gx, gy, rr)
                        g2.addColorStop(0, Qt.rgba(0.05, 0.02, 0.05, 0.55 * gm.murk)); g2.addColorStop(1, Qt.rgba(0.05, 0.02, 0.05, 0))
                        c.fillStyle = g2; c.beginPath(); c.arc(gx, gy, rr, 0, 2 * Math.PI); c.fill()
                    }
                    c.fillStyle = Qt.rgba(0.05, 0.02, 0.05, 0.45 * gm.murk * gm.murk); c.fillRect(0, 0, width, height)
                    c.restore()
                }
                // outline + sparkle
                c.strokeStyle = Qt.rgba(1, 1, 1, 0.7); c.lineWidth = 1.2
                c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (var o = 1; o < n; o++) c.lineTo(pts[o][0], pts[o][1]); c.closePath(); c.stroke()
                if (gm.murk < 0.6) {
                    var sx = cx - R * 0.35, sy = cy - R * 0.45, sr = 14 * (1 - gm.murk)
                    c.fillStyle = Qt.rgba(1, 1, 1, 0.9 * (1 - gm.murk))
                    c.beginPath(); c.moveTo(sx, sy - sr); c.lineTo(sx + sr * 0.2, sy - sr * 0.2); c.lineTo(sx + sr, sy); c.lineTo(sx + sr * 0.2, sy + sr * 0.2)
                    c.lineTo(sx, sy + sr); c.lineTo(sx - sr * 0.2, sy + sr * 0.2); c.lineTo(sx - sr, sy); c.lineTo(sx - sr * 0.2, sy - sr * 0.2); c.closePath(); c.fill()
                }
            }
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            text: "clarity " + Math.round((1 - gm.murk) * 100) + "%"
            color: gm.text; font.family: "serif"; font.italic: true; font.pixelSize: 22
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            text: "cpu " + P.pct(gm.d.cpu) + "% · mem " + P.pct(gm.d.mem) + "% · " + P.temp(gm.d.cpuTemp)
            color: gm.muted; font.pixelSize: 12; font.letterSpacing: 1
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            visible: P.hasGpu(gm.d)
            text: "gpu " + P.pct(gm.d.gpu) + "% · vram " + P.vram(gm.d)
            color: gm.muted; font.pixelSize: 12; font.letterSpacing: 1
        }
        Text {
            Layout.alignment: Qt.AlignHCenter
            visible: gm.murk > 0.75
            text: "rest a little ✦"
            color: gm.tint; font.pixelSize: 12; font.italic: true
        }
    }
}
