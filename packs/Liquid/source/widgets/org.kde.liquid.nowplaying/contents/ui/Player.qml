import QtQuick
import QtQuick.Layouts
import "../code/hud.js" as H

// Now playing over three layered waves. Waves roll while music plays and settle when it stops.
Item {
    id: pl
    property var np: ({})
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property color text: "#d6ecf4"
    property color muted: "#7a96a6"
    property color accent: "#3fd0d9"
    property color violet: "#8c8cff"
    property color sun: "#ffb36b"
    property bool animate: true
    signal command(string what)

    readonly property bool playing: np.status === "Playing"
    readonly property bool present: !!np.status && np.status !== "None" && !!np.title
    property real pos: 0
    property real len: Number(np.length) || 0
    onNpChanged: pos = Number(np.position) || 0
    Timer { interval: 1000; running: pl.playing; repeat: true; onTriggered: pl.pos = Math.min(pl.len, pl.pos + 1e6) }

    function clock(us) {
        if (!isFinite(us) || us <= 0) return "0:00"
        var s = Math.floor(us / 1e6), m = Math.floor(s / 60); s = s % 60
        return m + ":" + (s < 10 ? "0" : "") + s
    }

    implicitWidth: 380
    implicitHeight: col.implicitHeight

    property real amp: playing ? 1 : 0.18
    Behavior on amp { NumberAnimation { duration: 1400; easing.type: Easing.InOutSine } }
    property real phase: 0
    // the waves move at full pace while music plays, and drift gently (a few frames a second) while idle
    Timer {
        interval: pl.playing ? 40 : 200; repeat: true
        running: pl.animate && pl.motion && pl.visible && pl.amp > 0.01
        onTriggered: { pl.phase += pl.playing ? 0.045 : 0.06; waves.requestPaint() }
    }
    property date now: new Date()
    Timer { interval: 5000; running: !pl.present; repeat: true; triggeredOnStart: true; onTriggered: pl.now = new Date() }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10

        Canvas {
            id: waves
            Layout.fillWidth: true
            implicitHeight: 92
            onPaint: {
                var c = getContext("2d"); c.reset()
                var H = height, W = width
                var layers = [[pl.violet, 0.9, 1.0, 0.55], [pl.accent, 1.4, 1.6, 0.8], [pl.sun, 2.1, 0.7, 0.5]]
                for (var k = 0; k < layers.length; k++) {
                    var col = layers[k][0], f = layers[k][1], sp = layers[k][2], al = layers[k][3]
                    var g = c.createLinearGradient(0, 0, W, 0)
                    g.addColorStop(0, Qt.rgba(col.r, col.g, col.b, 0))
                    g.addColorStop(0.5, Qt.rgba(col.r, col.g, col.b, al))
                    g.addColorStop(1, Qt.rgba(col.r, col.g, col.b, 0))
                    c.strokeStyle = g; c.lineWidth = 2.5
                    c.beginPath()
                    for (var x = 0; x <= W; x += 3) {
                        var t = x / W
                        var env = Math.sin(Math.PI * t)
                        var y = H / 2 + pl.amp * env * (H * 0.32) * Math.sin(t * Math.PI * 2 * f + pl.phase * sp + k)
                                + pl.amp * env * (H * 0.08) * Math.sin(t * Math.PI * 9 + pl.phase * 2.3)
                        if (x === 0) c.moveTo(x, y); else c.lineTo(x, y)
                    }
                    c.stroke()
                }
            }
        }

        RowLayout {   // nothing playing: the time, large and light, while the waves idle
            visible: !pl.present
            Layout.fillWidth: true; spacing: 14
            Text { text: Qt.formatTime(pl.now, "h:mm"); color: pl.text; font.pixelSize: 52; font.weight: Font.ExtraLight }
            ColumnLayout {
                spacing: 0; Layout.fillWidth: true
                Text { text: Qt.formatDate(pl.now, "dddd d MMMM"); color: pl.text; font.pixelSize: 15; elide: Text.ElideRight; Layout.fillWidth: true }
                Text { text: "nothing playing · put on something rolling"; color: pl.muted; font.pixelSize: 13; elide: Text.ElideRight; Layout.fillWidth: true }
            }
        }
        Text {
            visible: pl.present
            Layout.fillWidth: true; elide: Text.ElideRight
            text: pl.present ? pl.np.title : ""
            color: pl.text; font.pixelSize: 22; font.weight: Font.Light
        }
        Text {
            visible: pl.present
            Layout.fillWidth: true; elide: Text.ElideRight
            text: [pl.np.artist, pl.np.album].filter(function (s) { return !!s }).join("  ·  ")
            color: pl.muted; font.pixelSize: 14
        }
        // progress pill
        Item {
            Layout.fillWidth: true; implicitHeight: 14
            visible: pl.present && pl.len > 0
            Rectangle { anchors.verticalCenter: parent.verticalCenter; width: parent.width; height: 4; radius: 2; color: Qt.rgba(pl.text.r, pl.text.g, pl.text.b, 0.12) }
            Rectangle {
                anchors.verticalCenter: parent.verticalCenter
                width: Math.max(4, parent.width * Math.min(1, pl.pos / Math.max(1, pl.len))); height: 4; radius: 2
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: pl.violet }
                    GradientStop { position: 1; color: pl.accent }
                }
                Behavior on width { NumberAnimation { duration: 900 } }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            visible: pl.present
            Text { text: pl.clock(pl.pos); color: pl.muted; font.pixelSize: 12 }
            Item { Layout.fillWidth: true }
            Repeater {
                model: [["‹‹", "previous"], [pl.playing ? "❚❚" : "▶", "play-pause"], ["››", "next"]]
                Rectangle {
                    width: index === 1 ? 44 : 34; height: width; radius: width / 2
                    color: index === 1 ? Qt.rgba(pl.accent.r, pl.accent.g, pl.accent.b, ma.pressed ? 0.55 : (ma.containsMouse ? 0.4 : 0.28))
                                       : Qt.rgba(pl.text.r, pl.text.g, pl.text.b, ma.containsMouse ? 0.14 : 0.07)
                    border.color: Qt.rgba(1, 1, 1, 0.25)
                    Text { anchors.centerIn: parent; text: modelData[0]; color: pl.text; font.pixelSize: index === 1 ? 16 : 15; font.bold: true }
                    MouseArea { id: ma; anchors.fill: parent; hoverEnabled: true; onClicked: pl.command(modelData[1]) }
                }
            }
            Item { Layout.fillWidth: true }
            Text { text: pl.clock(pl.len); color: pl.muted; font.pixelSize: 12 }
        }
        Text {
            visible: pl.present && !!pl.np.player
            text: String(pl.np.player || "").toUpperCase()
            color: pl.muted; font.pixelSize: 11; font.letterSpacing: 2
        }
        Rectangle { Layout.fillWidth: true; height: 1; color: pl.text; opacity: 0.12 }
        Row {   // the machine, quietly, under the music
            id: stats
            Layout.fillWidth: true
            readonly property var cells: [["CPU", H.pct(pl.d.cpu) + "%"], ["MEM", H.pct(pl.d.mem) + "%"]].concat(H.hasGpu(pl.d) ? [["GPU", H.pct(pl.d.gpu) + "%"], ["VRAM", H.vram(pl.d)]] : [])
            Repeater {
                model: stats.cells
                Column {
                    width: stats.width / Math.max(1, stats.cells.length)
                    Text { text: modelData[0]; color: pl.muted; font.pixelSize: 11; font.letterSpacing: 2 }
                    Text { text: modelData[1]; color: pl.text; font.pixelSize: modelData[1].length > 6 ? 14 : 17; font.weight: Font.Light }
                }
            }
        }
    }
}
