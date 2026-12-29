import QtQuick

Rectangle {
    id: root
    color: "#1f3a22"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "terrarium"; color: "#e8f4da"
            font.family: "Bricolage Grotesque"; font.pixelSize: 80; font.weight: Font.ExtraBold; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#acd62c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "sealed and growing"; color: "#acd62c"; opacity: 0.85
            font.family: "Bricolage Grotesque"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
