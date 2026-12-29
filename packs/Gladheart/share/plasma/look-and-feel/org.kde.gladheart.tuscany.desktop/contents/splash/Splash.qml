import QtQuick

Rectangle {
    id: root
    color: "#f4e6c4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Gladheart"; color: "#382616"
            font.family: "Playball"; font.pixelSize: 78; font.weight: Font.Normal; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c4643c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "downhill on a borrowed bicycle"; color: "#c4643c"; opacity: 0.85
            font.family: "Playball"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
