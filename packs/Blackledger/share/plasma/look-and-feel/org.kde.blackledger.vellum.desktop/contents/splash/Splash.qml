import QtQuick

Rectangle {
    id: root
    color: "#eae0c8"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Blackledger"; color: "#1c1618"
            font.family: "UnifrakturMaguntia"; font.pixelSize: 76; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#821a22" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "every move written down in advance"; color: "#821a22"; opacity: 0.85
            font.family: "UnifrakturMaguntia"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
