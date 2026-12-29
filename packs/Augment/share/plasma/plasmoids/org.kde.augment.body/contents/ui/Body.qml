import QtQuick
import "../code/parse.js" as P

// The augmented agent's status screen. A body diagram stands on the left, split into head, torso, arms and legs, each
// shaded from green through amber to red by a reading — processor for the head, memory for the torso, graphics load (or
// disk) for the arms and the load for the legs — with a scan line passing down it while idle. Beside it, a blue
// bio-energy bar (memory headroom), the time and date in condensed type, and an uplink box whose lines type themselves
// out with video memory used / total (or swap) and the uptime.
Item {
    id: a
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#cedee8"
    property color muted: "#74889c"
    property color accent: "#6ed2e6"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Saira Condensed"
    property date now: new Date()
    property real scan: 0
    property int typed: 999
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    function shade(f) { return f > 75 ? "#dc3c32" : (f > 45 ? "#f0aa32" : "#5ac86e") }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)
    readonly property string uplink: "> VIDEO MEM " + (gpu ? P.vram(d) : "n/a") + "\n> SWAP " + P.bytes(d.swapUsed, 1) + "\n> UPTIME " + P.uptime(d.uptime).toUpperCase() + "\n> LOAD " + String(d.load || "0").split(" ")[0]
    onScanChanged: body.requestPaint()

    Rectangle { anchors.fill: parent; radius: 3; color: "#0e1420"; border.color: "#2c3848"; border.width: 2 }
    Canvas {
        id: body; x: 16; y: 16; width: 170; height: 408
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width
            g.strokeStyle = "rgba(110,210,230,0.25)"; g.lineWidth = 1
            for (var y = 0; y < height; y += 12) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
            var cx = W / 2
            function part(path, f) { g.fillStyle = a.shade(f); g.globalAlpha = 0.75; path(); g.fill(); g.globalAlpha = 1; g.strokeStyle = "#6ed2e6"; g.lineWidth = 1.5; path(); g.stroke() }
            part(function () { g.beginPath(); g.ellipse(cx - 22, 20, 44, 52) }, a.v(a.d.cpu))
            part(function () { g.beginPath(); g.moveTo(cx - 40, 84); g.lineTo(cx + 40, 84); g.lineTo(cx + 32, 210); g.lineTo(cx - 32, 210); g.closePath() }, a.v(a.d.mem))
            var armF = a.gpu ? a.v(a.d.gpu) : a.v(a.d.disk)
            part(function () { g.beginPath(); g.moveTo(cx - 46, 88); g.lineTo(cx - 70, 200); g.lineTo(cx - 58, 204); g.lineTo(cx - 40, 120); g.closePath() }, armF)
            part(function () { g.beginPath(); g.moveTo(cx + 46, 88); g.lineTo(cx + 70, 200); g.lineTo(cx + 58, 204); g.lineTo(cx + 40, 120); g.closePath() }, armF)
            part(function () { g.beginPath(); g.moveTo(cx - 30, 216); g.lineTo(cx - 4, 216); g.lineTo(cx - 10, 380); g.lineTo(cx - 32, 380); g.closePath() }, a.loadF)
            part(function () { g.beginPath(); g.moveTo(cx + 30, 216); g.lineTo(cx + 4, 216); g.lineTo(cx + 10, 380); g.lineTo(cx + 32, 380); g.closePath() }, a.loadF)
            if (a.motion) { var sy = (a.scan % 1) * 400; var gr = g.createLinearGradient(0, sy - 20, 0, sy); gr.addColorStop(0, "rgba(110,210,230,0)"); gr.addColorStop(1, "rgba(110,210,230,0.5)")
                g.fillStyle = gr; g.fillRect(0, sy - 20, W, 20); g.fillStyle = "#6ed2e6"; g.fillRect(0, sy, W, 1) }
        }
    }
    Column {
        x: 206; y: 18; spacing: 2
        Text { text: Qt.formatTime(a.now, "HH:mm"); color: "#e2f2fa"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 76 }
        Text { text: Qt.formatDate(a.now, "dddd, d MMMM yyyy").toUpperCase(); color: "#74889c"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
    }
    Column {
        x: 206; y: 160; spacing: 6
        Text { text: "BIO-ENERGY"; color: "#6ed2e6"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 13 }
        Rectangle { width: 230; height: 14; color: "#0a1428"; border.color: "#3c78e6"
            Rectangle { x: 2; y: 2; height: 10; width: (parent.width - 4) * (100 - a.v(a.d.mem)) / 100; color: "#3c78e6" } }
        Grid { columns: 2; columnSpacing: 18; rowSpacing: 2
            Repeater { model: [ ["HEAD · CPU", P.pct(a.d.cpu) + "%", a.v(a.d.cpu)], ["TORSO · MEM", P.pct(a.d.mem) + "%", a.v(a.d.mem)],
                                [a.gpu ? "ARMS · GPU" : "ARMS · DISK", (a.gpu ? P.pct(a.d.gpu) : P.pct(a.d.disk)) + "%", a.gpu ? a.v(a.d.gpu) : a.v(a.d.disk)], ["LEGS · LOAD", Math.round(a.loadF) + "%", a.loadF] ]
                Column { width: 106
                    Text { text: modelData[0]; color: "#74889c"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 12 }
                    Text { text: modelData[1]; color: a.shade(modelData[2]); font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 26 } } } }
    }
    Rectangle {   // uplink
        x: 206; y: 322; width: 236; height: 104; color: "#0a1018"; border.color: "#6ed2e6"; border.width: 1
        Rectangle { width: parent.width; height: 18; color: "#1c3448"
            Text { x: 6; anchors.verticalCenter: parent.verticalCenter; text: "UPLINK"; color: "#6ed2e6"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 12 } }
        Text { x: 8; y: 22; width: parent.width - 16; text: a.uplink.substring(0, a.typed); color: "#a8dcea"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 13; lineHeight: 0.85 }
    }
    Timer { interval: 60; running: a.motion; repeat: true; onTriggered: a.scan += 0.006 }
    Timer { interval: 50; running: a.motion; repeat: true; onTriggered: a.typed = a.typed > a.uplink.length + 80 ? 0 : a.typed + 1 }
}
