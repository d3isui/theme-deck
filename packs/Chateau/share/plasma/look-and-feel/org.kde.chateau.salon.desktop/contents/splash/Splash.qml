import QtQuick

Rectangle {
    id: root
    color: "#dcc89a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "chateau"; color: "#281e18"
            font.family: "Italiana"; font.pixelSize: 62; font.weight: Font.Normal; font.letterSpacing: 12
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#286e6e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the guests are arriving"; color: "#286e6e"; opacity: 0.85
            font.family: "Italiana"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
