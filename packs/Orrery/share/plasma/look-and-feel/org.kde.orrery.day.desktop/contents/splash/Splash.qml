import QtQuick

Rectangle {
    id: root
    color: "#f2efe8"
    property int stage
    readonly property string serif: Qt.fontFamilies().indexOf("Instrument Serif") >= 0 ? "Instrument Serif" : "serif"
    readonly property string sans: Qt.fontFamilies().indexOf("Instrument Sans") >= 0 ? "Instrument Sans" : "sans-serif"

    Column {
        anchors.centerIn: parent
        spacing: 26
        Item {
            width: 220; height: 220
            anchors.horizontalCenter: parent.horizontalCenter
            Repeater {
                model: 3
                Rectangle {
                    anchors.centerIn: parent
                    width: 70 + index * 70; height: width; radius: width / 2
                    color: "transparent"; border.color: "#6f6a62"; border.width: 1; opacity: 0.5
                }
            }
            Rectangle { anchors.centerIn: parent; width: 24; height: 24; rotation: 45; color: "transparent"; border.color: "#141312"; border.width: 1 }
            Rectangle { anchors.centerIn: parent; width: 12; height: 12; radius: 6; color: "#5e48a3" }
            Repeater {
                model: [{ r: 35, s: 10, c: "#e8b33a", d: 1600 }, { r: 70, s: 16, c: "#d23a26", d: 3200 }, { r: 105, s: 22, c: "#2a4bd7", d: 6400 }]
                Item {
                    anchors.fill: parent
                    RotationAnimation on rotation { from: index * 120; to: index * 120 + 360; duration: modelData.d; loops: Animation.Infinite }
                    Rectangle {
                        x: parent.width / 2 + modelData.r - modelData.s / 2; y: parent.height / 2 - modelData.s / 2
                        width: modelData.s; height: modelData.s; radius: modelData.s / 2; color: modelData.c
                    }
                }
            }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "Orrery"; color: "#141312"; font.family: root.serif; font.pixelSize: 44 }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 0
            Rectangle { width: 180 * Math.min(root.stage, 6) / 6; height: 2; color: "#141312"; Behavior on width { NumberAnimation { duration: 400 } } }
            Rectangle { width: 180 - 180 * Math.min(root.stage, 6) / 6; height: 2; color: "#d9d4ca" }
        }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "TUNING THE SCORE"; color: "#6f6a62"; font.family: root.sans; font.pixelSize: 11; font.letterSpacing: 3 }
    }
}
