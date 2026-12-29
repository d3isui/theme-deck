import QtQuick

Rectangle {
    id: root
    color: "#d4e6da"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "WARD"; color: "#1c2822"
            font.family: "Archivo Narrow"; font.pixelSize: 70; font.weight: Font.DemiBold; font.letterSpacing: 14
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#327860" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "lights out at nine"; color: "#327860"; opacity: 0.85
            font.family: "Archivo Narrow"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
