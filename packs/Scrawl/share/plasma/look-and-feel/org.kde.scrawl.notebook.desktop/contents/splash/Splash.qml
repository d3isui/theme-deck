import QtQuick

Rectangle {
    id: root
    color: "#ece2c4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "scrawl"; color: "#1e2234"
            font.family: "Caveat"; font.pixelSize: 72; font.weight: Font.DemiBold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#3c4678" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "it is still raining"; color: "#3c4678"; opacity: 0.85
            font.family: "Caveat"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
