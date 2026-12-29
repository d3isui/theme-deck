import QtQuick

Rectangle {
    id: root
    color: "#f2e8d4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Redclay"; color: "#321e18"
            font.family: "Berkshire Swash"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#aa4628" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "red earth under a burning sky"; color: "#aa4628"; opacity: 0.85
            font.family: "Berkshire Swash"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
