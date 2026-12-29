import QtQuick

Rectangle {
    id: root
    color: "#f6eedc"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "honeypot"; color: "#3c362e"
            font.family: "Short Stack"; font.pixelSize: 56; font.weight: Font.Normal; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c8821e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "nothing much to do today, which is nice"; color: "#c8821e"; opacity: 0.85
            font.family: "Short Stack"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
