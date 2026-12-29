import QtQuick

Rectangle {
    id: root
    color: "#f8f8f6"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "popfruit"; color: "#0e0e0e"
            font.family: "Urbanist"; font.pixelSize: 60; font.weight: Font.DemiBold; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#c89600" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "silkscreened one at a time"; color: "#c89600"; opacity: 0.85
            font.family: "Urbanist"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
