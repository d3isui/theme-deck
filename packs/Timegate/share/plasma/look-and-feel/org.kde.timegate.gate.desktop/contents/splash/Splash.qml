import QtQuick

Rectangle {
    id: root
    color: "#141a3c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "timegate"; color: "#e8ecff"
            font.family: "Fondamento"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#6edce6" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the bell is ringing"; color: "#6edce6"; opacity: 0.85
            font.family: "Fondamento"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
