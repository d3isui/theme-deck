import QtQuick

Rectangle {
    id: root
    color: "#2e2825"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "sorbet"; color: "#f6ece2"
            font.family: "JetBrains Mono"; font.pixelSize: 48; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#e8b096" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#e8b096"; opacity: 0.85
            font.family: "JetBrains Mono"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
