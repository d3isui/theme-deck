import QtQuick

Rectangle {
    id: root
    color: "#141214"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "chateau"; color: "#f4ecdc"
            font.family: "Italiana"; font.pixelSize: 62; font.weight: Font.Normal; font.letterSpacing: 12
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c8a65a" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the guests are arriving"; color: "#c8a65a"; opacity: 0.85
            font.family: "Italiana"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
