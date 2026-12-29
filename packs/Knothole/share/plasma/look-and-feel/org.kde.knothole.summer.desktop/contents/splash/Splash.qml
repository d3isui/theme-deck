import QtQuick

Rectangle {
    id: root
    color: "#efe2c4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Knothole"; color: "#32261a"
            font.family: "Goudy Bookletter 1911"; font.pixelSize: 68; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#965a28" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "somebody left something in the oak"; color: "#965a28"; opacity: 0.85
            font.family: "Goudy Bookletter 1911"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
