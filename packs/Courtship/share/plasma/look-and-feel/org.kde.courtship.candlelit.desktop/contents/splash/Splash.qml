import QtQuick

Rectangle {
    id: root
    color: "#18201c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Courtship"; color: "#f6ecda"
            font.family: "Sorts Mill Goudy"; font.pixelSize: 72; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c8aa64" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the next dance is promised"; color: "#c8aa64"; opacity: 0.85
            font.family: "Sorts Mill Goudy"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
