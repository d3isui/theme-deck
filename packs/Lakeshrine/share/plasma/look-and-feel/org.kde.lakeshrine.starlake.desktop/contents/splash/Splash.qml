import QtQuick

Rectangle {
    id: root
    color: "#161428"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "lakeshrine"; color: "#f0ecfa"
            font.family: "Kalam"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f6becc" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "another visitor fell out of the sky today"; color: "#f6becc"; opacity: 0.85
            font.family: "Kalam"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
