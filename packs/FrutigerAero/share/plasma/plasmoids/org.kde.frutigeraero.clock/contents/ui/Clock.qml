import QtQuick
import "../code/parse.js" as P

// Glossy analog clock gadget.
Item {
    id: clk
    property date now: new Date()
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    onDChanged: face.requestPaint()
    implicitWidth: 210
    implicitHeight: 210
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: clk.now = new Date() }

    Canvas {
        id: face
        // always a circle, centred, whatever shape the widget is given
        width: Math.max(0, Math.min(parent.width, parent.height) - 12); height: width
        anchors.centerIn: parent
        onPaint: {
            var c = getContext("2d"); c.reset()
            if (width < 20 || height < 20) return   // not laid out yet
            var r = width / 2, cx = r, cy = r
            var g = c.createLinearGradient(0, 0, width, height)
            g.addColorStop(0, "#e8f6ff"); g.addColorStop(0.5, "#5fa8e0"); g.addColorStop(1, "#0d3d74")
            c.fillStyle = g; c.beginPath(); c.arc(cx, cy, r - 1, 0, 2 * Math.PI); c.fill()
            c.strokeStyle = "#0a2240"; c.lineWidth = 1.2; c.stroke()
            var f = c.createRadialGradient(cx, cy * 0.8, r * 0.1, cx, cy, r * 0.88)
            f.addColorStop(0, "#ffffff"); f.addColorStop(0.8, "#eef5fb"); f.addColorStop(1, "#c8d8e8")
            c.fillStyle = f; c.beginPath(); c.arc(cx, cy, r * 0.88, 0, 2 * Math.PI); c.fill()
            for (var i = 0; i < 60; i++) {
                var a = i * Math.PI / 30, big = i % 5 === 0
                c.strokeStyle = big ? "#1b2a3a" : "#8aa0b8"; c.lineWidth = big ? 3 : 1
                var r1 = r * (big ? 0.70 : 0.76), r2 = r * 0.82
                c.beginPath(); c.moveTo(cx + Math.sin(a) * r1, cy - Math.cos(a) * r1); c.lineTo(cx + Math.sin(a) * r2, cy - Math.cos(a) * r2); c.stroke()
            }
            c.fillStyle = "#3399ff"; c.font = "bold " + Math.round(r * 0.11) + "px sans-serif"; c.textAlign = "center"
            if (P.hasGpu(clk.d)) {   // graphics load and video memory under the hands
                c.fillText("GPU " + P.pct(clk.d.gpu) + "%", cx, cy + r * 0.34)
                c.fillStyle = "#5a7088"; c.font = Math.round(r * 0.085) + "px sans-serif"
                c.fillText(P.vram(clk.d), cx, cy + r * 0.47)
            } else c.fillText("AERO", cx, cy + r * 0.38)
        }
    }
    component Hand: Rectangle {
        property real ang: 0
        property real len: 0.5
        x: face.x + face.width / 2 - width / 2
        y: face.y + face.height / 2 - face.height / 2 * len
        height: face.height / 2 * len + 8
        radius: width / 2
        antialiasing: true
        transform: Rotation { origin.x: width / 2; origin.y: face.height / 2 * len; angle: ang }
    }
    Hand { width: 6; len: 0.48; color: "#1b2a3a"; ang: (clk.now.getHours() % 12 + clk.now.getMinutes() / 60) * 30 }
    Hand { width: 4; len: 0.70; color: "#1b2a3a"; ang: (clk.now.getMinutes() + clk.now.getSeconds() / 60) * 6 }
    Hand { width: 2; len: 0.76; color: "#e04030"; ang: clk.now.getSeconds() * 6 }
    Rectangle { anchors.centerIn: face; width: 12; height: 12; radius: 6; color: "#e04030"; border.color: "#801010" }
    // gloss
    Rectangle {
        x: face.x + face.width * 0.15; y: face.y + face.height * 0.05
        width: face.width * 0.70; height: face.height * 0.42; radius: height / 2
        gradient: Gradient { GradientStop { position: 0; color: "#a0ffffff" } GradientStop { position: 1; color: "#00ffffff" } }
    }
    // idle: a soft glint slides across the glass now and then
    Item {   // the square inside the glass, so the glint never leaves the dial
        id: glass
        width: face.width * 0.70; height: width; anchors.centerIn: face
        clip: true
        Rectangle {
            id: glint
            width: parent.width * 0.16; height: parent.height * 1.6; y: -parent.height * 0.3
            x: -width * 2; rotation: 24; opacity: 0.55
            gradient: Gradient { orientation: Gradient.Horizontal
                GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#90ffffff" } GradientStop { position: 1; color: "#00ffffff" } }
        }
        NumberAnimation { id: glintA; target: glint; property: "x"; from: -glint.width * 2; to: glass.width + glint.width; duration: 1400; easing.type: Easing.InOutQuad }
        Timer { interval: 11000; running: clk.motion; repeat: true; onTriggered: glintA.restart() }
    }
}
