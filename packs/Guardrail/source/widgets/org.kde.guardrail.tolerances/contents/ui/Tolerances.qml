import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Each reading against a marked limit, with one plain word for its state. Nothing to decode.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1a1c1e"
    property color muted: "#5c6064"
    property color accent: "#ffc800"
    property color link; property color neutral: "#e87800"; property color negative: "#cc1e1e"; property color positive: "#008048"
    property string face: "Barlow Semi Condensed"
    property date now: new Date()
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 10000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : NaN }
    function word(x, lim) { return !isFinite(x) ? "NO DATA" : x >= lim ? "OVER" : x >= lim - 15 ? "WATCH" : "OK" }
    function tone(x, lim) { return !isFinite(x) ? t.muted : x >= lim ? t.negative : x >= lim - 15 ? t.neutral : t.positive }
    readonly property var rows: [
        { name: "PROCESSOR", val: v(d.cpu), lim: 85 },
        { name: "MEMORY", val: v(d.mem), lim: 85 },
        { name: "DISK", val: v(d.disk), lim: 90 },
        { name: "SWAP", val: Number(d.swapTotal) > 0 ? v(100 * Number(d.swapUsed) / Number(d.swapTotal)) : 0, lim: 50 },
        { name: "TEMPERATURE", val: isFinite(Number(d.cpuTemp)) ? Number(d.cpuTemp) : NaN, lim: 85, unit: "°C" }
    ].concat(P.hasGpu(d) ? [
        { name: "GRAPHICS", val: v(d.gpu), lim: 90 },
        { name: "VIDEO MEMORY  ·  " + P.vram(d), val: v(P.vramPct(d)), lim: 90 }] : [])
    // idle: every so often the status lamps run a quick self-test, top to bottom
    property int selftest: -1
    Timer { id: testStep; interval: 110; repeat: true; onTriggered: { t.selftest++; if (t.selftest >= t.rows.length) { t.selftest = -1; stop() } } }
    Timer { interval: 10000; running: t.motion; repeat: true; onTriggered: { t.selftest = 0; testStep.restart() } }
    readonly property int over: { var n = 0; for (var i = 0; i < rows.length; i++) if (rows[i].val >= rows[i].lim) n++; return n }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Text { text: "TOLERANCES"; color: t.text; font.family: t.face; font.weight: Font.Bold; font.pixelSize: 20; font.letterSpacing: 1.5 }
            Item { Layout.fillWidth: true }
            Text { text: Qt.formatTime(t.now, "HH:mm"); color: t.muted; font.family: t.face; font.weight: Font.DemiBold; font.pixelSize: 20 }
        }
        Repeater {
            model: t.rows
            ColumnLayout {
                Layout.fillWidth: true
                spacing: 3
                RowLayout {
                    Layout.fillWidth: true
                    Text { text: modelData.name; color: t.text; font.family: t.face; font.weight: Font.DemiBold; font.pixelSize: 15; font.letterSpacing: 1 }
                    Item { Layout.fillWidth: true }
                    Text { text: isFinite(modelData.val) ? Math.round(modelData.val) + (modelData.unit || "%") : "—"; color: t.text; font.family: t.face; font.weight: Font.Bold; font.pixelSize: 17 }
                    Rectangle {
                        Layout.preferredWidth: 72; Layout.preferredHeight: 22; radius: 2
                        color: t.tone(modelData.val, modelData.lim)
                        opacity: index === t.selftest ? 0.45 : 1
                        Text { anchors.centerIn: parent; text: t.word(modelData.val, modelData.lim); color: "white"; font.family: t.face; font.weight: Font.Bold; font.pixelSize: 13; font.letterSpacing: 1 }
                    }
                }
                Item {   // the bar, with the limit marked
                    Layout.fillWidth: true; implicitHeight: 10
                    Rectangle { anchors.fill: parent; color: t.text; opacity: 0.10 }
                    Rectangle { width: parent.width * Math.min(1, (isFinite(modelData.val) ? modelData.val : 0) / (modelData.unit ? 110 : 100)); height: parent.height; color: t.tone(modelData.val, modelData.lim) }
                    Rectangle { x: parent.width * modelData.lim / (modelData.unit ? 110 : 100) - 1; width: 2; height: parent.height + 6; y: -3; color: t.text }
                }
            }
        }
        Rectangle { Layout.fillWidth: true; Layout.topMargin: 4; height: 2; color: t.text; opacity: 0.2 }
        Text {
            text: t.over === 0 ? "All readings within limits." : t.over + (t.over === 1 ? " reading over its limit." : " readings over their limits.")
            color: t.over === 0 ? t.text : t.negative; font.family: t.face; font.weight: Font.DemiBold; font.pixelSize: 16
        }
        Text { text: "Up " + P.uptime(t.d.uptime) + " · load " + (t.d.load || "—"); color: t.muted; font.family: t.face; font.pixelSize: 14 }
    }
}
