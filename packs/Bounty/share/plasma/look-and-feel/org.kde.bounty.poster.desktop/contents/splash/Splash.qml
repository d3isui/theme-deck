import QtQuick

Rectangle {
    id: root
    color: "#c8a46c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "bounty"; color: "#342418"
            font.family: "Sancreek"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#aa461e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "ride out at sundown"; color: "#aa461e"; opacity: 0.85
            font.family: "Sancreek"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
