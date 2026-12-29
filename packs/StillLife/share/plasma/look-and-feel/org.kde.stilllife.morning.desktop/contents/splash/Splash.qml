import QtQuick

Rectangle {
    id: root
    color: "#ece6db"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "natura morta"; color: "#3e3832"
            font.family: "Cormorant Garamond"; font.pixelSize: 56; font.weight: Font.Medium; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#bc867c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "arranging"; color: "#bc867c"; opacity: 0.85
            font.family: "Cormorant Garamond"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
