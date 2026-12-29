import QtQuick
import "../code/parse.js" as P

// Two glossy dials on a glass slab: CPU (large) and memory (small).
Item {
    id: m
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property real cpu: isFinite(d.cpu) ? d.cpu : 0
    property real mem: isFinite(d.mem) ? d.mem : 0
    property real gpu: isFinite(d.gpu) ? d.gpu : 0
    readonly property bool hasGpu: P.hasGpu(d)
    Behavior on gpu { NumberAnimation { duration: 700; easing.type: Easing.OutBack } }
    Behavior on cpu { NumberAnimation { duration: 700; easing.type: Easing.OutBack } }
    Behavior on mem { NumberAnimation { duration: 700; easing.type: Easing.OutBack } }
    implicitWidth: hasGpu ? 392 : 290
    implicitHeight: 210

    // glass slab
    Rectangle {
        anchors.fill: parent
        anchors.margins: 4
        radius: 18
        border.color: "#a0ffffff"
        gradient: Gradient {
            GradientStop { position: 0.0; color: "#c06aa8d8" }
            GradientStop { position: 0.5; color: "#b03a78b0" }
            GradientStop { position: 1.0; color: "#c0154a7a" }
        }
        Rectangle {
            x: 2; y: 2; width: parent.width - 4; height: parent.height * 0.46; radius: 16
            gradient: Gradient {
                GradientStop { position: 0.0; color: "#70ffffff" }
                GradientStop { position: 1.0; color: "#08ffffff" }
            }
        }
        // idle: a glint slides across the glass slab now and then
        Item {
            anchors.fill: parent; anchors.margins: 3
            clip: true
            Rectangle {
                id: glint
                width: 46; height: parent.height * 1.8; y: -parent.height * 0.4; x: -120; rotation: 22; opacity: 0.45
                gradient: Gradient { orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#a0ffffff" } GradientStop { position: 1; color: "#00ffffff" } }
            }
            NumberAnimation { id: glintA; target: glint; property: "x"; from: -120; to: m.width + 60; duration: 1600; easing.type: Easing.InOutQuad }
            Timer { interval: 13000; running: m.motion; repeat: true; onTriggered: glintA.restart() }
        }
    }

    component Dial: Item {
        id: dial
        property real value: 0
        property string label: ""
        property real size: 150
        width: size; height: size
        Canvas {
            id: face
            anchors.fill: parent
            onPaint: {
                var c = getContext("2d"); c.reset()
                var r = width / 2, cx = r, cy = r
                // chrome rim
                var g = c.createLinearGradient(0, 0, 0, height)
                g.addColorStop(0, "#ffffff"); g.addColorStop(0.45, "#9fb4c8"); g.addColorStop(0.55, "#6e8196"); g.addColorStop(1, "#e8f0f8")
                c.fillStyle = g; c.beginPath(); c.arc(cx, cy, r - 1, 0, 2 * Math.PI); c.fill()
                c.strokeStyle = "#203040"; c.lineWidth = 1; c.stroke()
                // face
                var f = c.createRadialGradient(cx, cy * 0.7, r * 0.1, cx, cy, r * 0.86)
                f.addColorStop(0, "#2a3a4e"); f.addColorStop(1, "#05090f")
                c.fillStyle = f; c.beginPath(); c.arc(cx, cy, r * 0.86, 0, 2 * Math.PI); c.fill()
                // ticks: 0..100 over 240 degrees
                for (var i = 0; i <= 20; i++) {
                    var a = (150 + i * 12) * Math.PI / 180
                    var big = i % 2 === 0
                    var r1 = r * (big ? 0.66 : 0.72), r2 = r * 0.80
                    c.strokeStyle = i >= 16 ? "#ff6a50" : "#d8e8f8"; c.lineWidth = big ? 2 : 1
                    c.beginPath(); c.moveTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1); c.lineTo(cx + Math.cos(a) * r2, cy + Math.sin(a) * r2); c.stroke()
                    if (big && i % 4 === 0 && dial.size > 120) {
                        c.fillStyle = "#b8cce0"; c.font = "bold " + Math.round(r * 0.13) + "px sans-serif"; c.textAlign = "center"; c.textBaseline = "middle"
                        c.fillText(String(i * 5), cx + Math.cos(a) * r * 0.52, cy + Math.sin(a) * r * 0.52)
                    }
                }
            }
        }
        // needle
        Item {
            anchors.fill: parent
            rotation: -120 + 240 * Math.max(0, Math.min(100, dial.value)) / 100
            Rectangle {
                x: parent.width / 2 - 1.5; y: parent.height * 0.14
                width: 3; height: parent.height * 0.40; radius: 1.5
                antialiasing: true
                gradient: Gradient {
                    GradientStop { position: 0; color: "#ff8a6a" }
                    GradientStop { position: 1; color: "#c01808" }
                }
            }
        }
        Rectangle {
            anchors.centerIn: parent; width: dial.size * 0.12; height: width; radius: width / 2
            gradient: Gradient { GradientStop { position: 0; color: "#ffffff" } GradientStop { position: 1; color: "#5a6c80" } }
        }
        // LCD readout
        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height * 0.70
            width: dial.size * 0.42; height: dial.size * 0.15; radius: 3
            color: "#0a1a12"; border.color: "#60ffffff"
            Text {
                anchors.centerIn: parent
                text: Math.round(dial.value) + "%"
                color: "#7dffb0"; font.family: "monospace"; font.bold: true
                font.pixelSize: dial.size * 0.10
            }
        }
        // glass highlight
        Rectangle {
            x: parent.width * 0.16; y: parent.height * 0.08
            width: parent.width * 0.68; height: parent.height * 0.36; radius: height / 2
            gradient: Gradient { GradientStop { position: 0; color: "#58ffffff" } GradientStop { position: 1; color: "#00ffffff" } }
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.bottom; anchors.topMargin: 2
            text: dial.label; color: "white"; font.pixelSize: 12; font.bold: true
            style: Text.Outline; styleColor: "#40000000"
        }
    }

    Dial { x: 14; y: 16; size: 160; value: m.cpu; label: "CPU" + (isFinite(m.d.cpuTemp) ? "  " + Math.round(m.d.cpuTemp) + "°C" : "") }
    Dial { x: 186; y: 50; size: 92; value: m.mem; label: "Memory" }
    Dial { visible: m.hasGpu; x: 288; y: 50; size: 92; value: m.gpu; label: "Graphics" }
    Text {
        visible: m.hasGpu
        x: 288; width: 92; y: 162
        horizontalAlignment: Text.AlignHCenter
        text: "VRAM " + P.vram(m.d)
        color: "white"; font.pixelSize: 11; font.bold: true
        style: Text.Outline; styleColor: "#30000000"
    }
    Text {
        anchors.right: parent.right; anchors.rightMargin: 16
        y: 18
        horizontalAlignment: Text.AlignRight
        text: P.uptime(m.d.uptime) + "\n" + (m.info.host || "")
        color: "white"; font.pixelSize: 12
        style: Text.Outline; styleColor: "#30000000"
    }
}
