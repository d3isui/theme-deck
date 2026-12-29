import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A green guide sign (processor, memory, disk), a route shield counting days up, and an odometer of uptime miles
// (one mile a minute, the speed limit of a very relaxed road).
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#182448"
    property color muted: "#70768e"
    property color accent: "#b62234"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Overpass"
    readonly property color green: "#0b6b3e"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }

    function n(v) { return isFinite(Number(v)) ? Math.round(Number(v)) : 0 }
    readonly property real miles: isFinite(Number(d.uptime)) ? Number(d.uptime) / 60 : 0

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 12

        // ---- the guide sign, with an exit tab carrying the time
        Item {
            Layout.fillWidth: true
            implicitHeight: sign.height + 30
            Rectangle {
                anchors.right: parent.right; anchors.rightMargin: 24; y: 0
                width: tab.implicitWidth + 28; height: 38; radius: 6; color: c.green
                border.color: "white"; border.width: 2
                Text { id: tab; anchors.centerIn: parent; anchors.verticalCenterOffset: -3; text: "EXIT " + Qt.formatTime(c.now, "hh:mm"); color: "white"; font.family: c.face; font.weight: Font.ExtraBold; font.pixelSize: 18 }
            }
            Rectangle {
                id: sign
                y: 28; width: parent.width; height: rows.implicitHeight + 34
                radius: 12; color: c.green
                Rectangle { anchors.fill: parent; anchors.margins: 5; radius: 8; color: "transparent"; border.color: "white"; border.width: 2.5 }
                ColumnLayout {
                    id: rows
                    anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top
                    anchors.margins: 22; anchors.topMargin: 17
                    spacing: 4
                    Repeater {
                        model: [["processor", c.d.cpu, -90], ["memory", c.d.mem, -45], ["disk", c.d.disk, 0]].concat(P.hasGpu(c.d) ? [["graphics", c.d.gpu, 45]] : [])
                        RowLayout {
                            spacing: 14
                            Canvas {   // a sign arrow
                                width: 26; height: 26
                                rotation: modelData[2] + 90
                                onPaint: {
                                    var g = getContext("2d"); g.reset(); g.fillStyle = "white"
                                    g.beginPath(); g.moveTo(13, 1); g.lineTo(25, 13); g.lineTo(17, 13); g.lineTo(17, 25); g.lineTo(9, 25); g.lineTo(9, 13); g.lineTo(1, 13); g.closePath(); g.fill()
                                }
                            }
                            Text { text: modelData[0]; color: "white"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 26; font.capitalization: Font.Capitalize; Layout.fillWidth: true }
                            Text { text: c.n(modelData[1]); color: "white"; font.family: c.face; font.weight: Font.ExtraBold; font.pixelSize: 28 }
                            Text { text: "%"; color: "white"; opacity: 0.8; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 16; Layout.alignment: Qt.AlignBottom; bottomPadding: 6 }
                        }
                    }
                    Text { visible: P.hasGpu(c.d); Layout.leftMargin: 40; text: "VIDEO MEMORY  " + P.vram(c.d); color: "white"; opacity: 0.85; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 14; font.letterSpacing: 1 }
                }
            }
        }

        // ---- route shield + odometer
        RowLayout {
            Layout.fillWidth: true
            spacing: 16
            Item {
                width: 64; height: 64
                Canvas {
                    anchors.fill: parent
                    onPaint: {
                        var g = getContext("2d"); g.reset()
                        function shield(inset, col) {
                            var w = 64 - inset * 2, x = inset, y = inset, h = 64 - inset * 2
                            g.beginPath()
                            g.moveTo(x + w * 0.5, y + h * 0.08)
                            g.quadraticCurveTo(x + w * 0.75, y + h * 0.16, x + w, y)
                            g.lineTo(x + w, y + h * 0.42)
                            g.quadraticCurveTo(x + w * 0.96, y + h * 0.86, x + w * 0.5, y + h)
                            g.quadraticCurveTo(x + w * 0.04, y + h * 0.86, x, y + h * 0.42)
                            g.lineTo(x, y)
                            g.quadraticCurveTo(x + w * 0.25, y + h * 0.16, x + w * 0.5, y + h * 0.08)
                            g.closePath(); g.fillStyle = col; g.fill()
                        }
                        shield(0, c.text); shield(3, "white")
                    }
                }
                Text { anchors.centerIn: parent; anchors.verticalCenterOffset: 3; text: Math.floor(c.miles / 1440); color: "#111111"; font.family: c.face; font.weight: Font.ExtraBold; font.pixelSize: 26 }
            }
            ColumnLayout {
                spacing: 2
                Layout.fillWidth: true
                Text { text: "MILES ON THIS ROAD"; color: c.muted; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 12; font.letterSpacing: 1.5 }
                Row {
                    spacing: 2
                    Repeater {
                        model: 7
                        Rectangle {
                            id: drum
                            readonly property string digits: ("0000000" + Math.floor(c.miles * 10)).slice(-7)
                            readonly property string ch: digits.charAt(index)
                            property real roll: 0   // the drum turns up to its new digit
                            onChChanged: if (c.motion) rollA.restart()
                            NumberAnimation { id: rollA; target: drum; property: "roll"; from: drum.height * 0.7; to: 0; duration: 420; easing.type: Easing.OutCubic }
                            clip: true
                            width: 26; height: 36; radius: 3
                            color: index === 6 ? "#f4efe2" : "#16181c"
                            Rectangle { anchors.fill: parent; radius: 3; gradient: Gradient {
                                GradientStop { position: 0; color: Qt.rgba(0, 0, 0, 0.45) } GradientStop { position: 0.3; color: "transparent" }
                                GradientStop { position: 0.7; color: "transparent" } GradientStop { position: 1; color: Qt.rgba(0, 0, 0, 0.45) } } }
                            Text { anchors.centerIn: parent; anchors.verticalCenterOffset: drum.roll; text: drum.ch; color: index === 6 ? "#b62234" : "#f4efe2"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 22 }
                        }
                    }
                }
            }
        }
    }
}
