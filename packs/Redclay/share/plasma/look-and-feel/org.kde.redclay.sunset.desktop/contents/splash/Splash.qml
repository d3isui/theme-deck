import QtQuick

Rectangle {
    id: root
    color: "#24120e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Redclay"; color: "#ffe8ce"
            font.family: "Berkshire Swash"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f08232" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "red earth under a burning sky"; color: "#f08232"; opacity: 0.85
            font.family: "Berkshire Swash"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
