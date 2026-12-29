import QtQuick
import "../code/parse.js" as P

// The painting (always the dark square, as in the app) and its museum label.
Item {
    id: p
    property color ink: "#141312"
    property color muted: "#6f6a62"
    property color rule: "#d9d4ca"
    property color cobalt: "#2a4bd7"
    property color vermilion: "#d23a26"
    property color ochre: "#e8b33a"
    property color violet: "#5e48a3"
    property date now: new Date()
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    readonly property string serif: Qt.fontFamilies().indexOf("Instrument Serif") >= 0 ? "Instrument Serif" : "serif"
    readonly property string sans: Qt.fontFamilies().indexOf("Instrument Sans") >= 0 ? "Instrument Sans" : "sans-serif"
    implicitWidth: 300
    implicitHeight: col.implicitHeight

    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }

    readonly property var ones: ["twelve", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
                                 "twelve", "thirteen", "fourteen", "quarter", "sixteen", "seventeen", "eighteen", "nineteen"]
    readonly property var tens: ["", "", "twenty", "thirty", "forty", "fifty"]
    function words(d) {
        var h = d.getHours() % 12, m = d.getMinutes()
        var hw = ones[h]; hw = hw.charAt(0).toUpperCase() + hw.slice(1)
        if (m === 0) return hw + " o'clock"
        var mw = m < 20 ? (m === 15 ? "fifteen" : ones[m]) : tens[Math.floor(m / 10)] + (m % 10 ? "-" + ones[m % 10] : "")
        if (m < 10) mw = "oh-" + mw
        return hw + ", " + mw
    }

    Column {
        id: col
        width: parent.width
        spacing: 10

        Rectangle {
            id: canvasBox
            width: parent.width; height: width
            color: "#0b0b0a"
            readonly property real cx: width / 2
            Repeater {
                model: [0.68, 0.44, 0.22]
                Rectangle {
                    anchors.centerIn: parent
                    width: canvasBox.width * modelData; height: width; radius: width / 2
                    color: "transparent"; border.width: 1; border.color: "#4a4540"
                }
            }
            Rectangle {
                anchors.centerIn: parent
                width: canvasBox.width * 0.16; height: width; rotation: 45
                color: "transparent"; border.width: 1; border.color: "#8a837a"
            }
            Rectangle { anchors.centerIn: parent; width: canvasBox.width * 0.09; height: width; radius: width / 2; color: p.violet }

            component Planet: Item {
                id: pl
                property real orbit: 0.34
                property real angle: 0
                property real size: 0.1
                property color tint: "white"
                anchors.fill: parent
                rotation: angle
                Behavior on rotation { enabled: p.motion; RotationAnimation { duration: 900; direction: RotationAnimation.Clockwise; easing.type: Easing.OutCubic } }
                Rectangle {
                    width: canvasBox.width * pl.size; height: width; radius: width / 2
                    x: canvasBox.cx - width / 2
                    y: canvasBox.cx - canvasBox.width * pl.orbit - height / 2
                    color: pl.tint
                }
            }
            Planet { orbit: 0.34; size: 0.15; tint: Qt.darker(p.cobalt, 2.2); angle: (p.now.getHours() % 12 + p.now.getMinutes() / 60) * 30 }
            Planet { orbit: 0.22; size: 0.11; tint: Qt.darker(p.vermilion, 2.0); angle: (p.now.getMinutes() + p.now.getSeconds() / 60) * 6 }
            Planet { orbit: 0.11; size: 0.035; tint: p.ochre; angle: p.now.getSeconds() * 6 }
        }

        Text {
            text: p.words(p.now)
            color: p.ink; font.family: p.serif; font.pixelSize: 28
        }
        Text {
            text: Qt.formatDate(p.now, "dddd · d MMMM").toUpperCase()
            color: p.muted; font.family: p.sans; font.pixelSize: 11; font.letterSpacing: 2.5
        }
        Text {
            width: parent.width; wrapMode: Text.WordWrap
            text: "In the painting: the cobalt planet keeps the hour, the red one the minute, the small gold one the second."
            color: p.muted; font.family: p.sans; font.pixelSize: 12; font.italic: true
        }
        Text {
            visible: P.hasGpu(p.d)
            text: ("graphics " + P.pct(p.d.gpu) + "% · video memory " + P.vram(p.d)).toUpperCase()
            color: p.muted; font.family: p.sans; font.pixelSize: 11; font.letterSpacing: 2
        }
    }
}
