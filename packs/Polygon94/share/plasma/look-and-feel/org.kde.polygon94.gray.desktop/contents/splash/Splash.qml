import QtQuick

Rectangle {
    id: root
    color: "#000000"
    property int stage
    property int beat: 0
    Timer { interval: 260; running: true; repeat: true; onTriggered: root.beat = (root.beat + 1) % 4 }
    Column {
        anchors.centerIn: parent
        spacing: 28
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 26
            Repeater {
                model: [["△", "#40dcbe"], ["○", "#ff606e"], ["✕", "#78a0ff"], ["□", "#ff8cd2"]]
                Text {
                    text: modelData[0]; color: modelData[1]
                    font.pixelSize: 44; font.bold: true
                    y: root.beat === index ? -10 : 0
                    Behavior on y { NumberAnimation { duration: 160; easing.type: Easing.OutQuad } }
                }
            }
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "POLYGON 94"; color: "white"
            font.family: "monospace"; font.pixelSize: 28; font.bold: true; font.letterSpacing: 6
        }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 3
            Repeater {
                model: 15
                Rectangle {
                    width: 16; height: 16
                    color: index < root.stage * 2.5 ? "#78a0ff" : "#1a1d4a"
                    border.color: "#c8ceff"; border.width: 1
                }
            }
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "CHECKING MEMORY CARD..."; color: "#8c92c8"
            font.family: "monospace"; font.pixelSize: 13; font.letterSpacing: 2
        }
    }
}
