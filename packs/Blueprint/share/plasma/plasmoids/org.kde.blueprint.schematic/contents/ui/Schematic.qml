import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The machine as a drafted parts diagram: four parts on a bus, each with a dimension-line gauge, and a title block.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#14325e"
    property color muted: "#607896"
    property color accent: "#1c54a0"
    property color link: "#1c56a6"
    property color neutral: "#ba7612"
    property color negative: "#c43428"
    property color positive: "#24765a"
    property string hand: "Architects Daughter"
    implicitWidth: 420
    implicitHeight: col.implicitHeight

    readonly property var parts: [
        { tag: "P-01", n: "PROCESSOR", v: Number(d.cpu), sub: isFinite(Number(d.cpuTemp)) ? Math.round(d.cpuTemp) + " °C" : "" },
        { tag: "P-02", n: "MEMORY", v: Number(d.mem), sub: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
        { tag: "P-03", n: "STORAGE", v: Number(d.disk), sub: P.bytes(d.diskUsed, 0) + " / " + P.bytes(d.diskTotal, 0) },
        { tag: "P-04", n: "GRAPHICS", v: Number(d.gpu), sub: !P.hasGpu(d) ? "no sensor" : P.vram(d) + " VRAM" + (isFinite(Number(d.gpuTemp)) ? " · " + Math.round(d.gpuTemp) + " °C" : "") }]

    component Part: Item {
        id: part
        property var m: ({})
        implicitHeight: 92
        Layout.fillWidth: true
        Rectangle { anchors.fill: parent; color: "transparent"; border.color: s.text; border.width: 1.5 }
        Rectangle { x: 4; y: 4; width: parent.width - 8; height: parent.height - 8; color: "transparent"; border.color: s.text; border.width: 1; opacity: 0.3 }
        Text { x: 10; y: 8; text: part.m.tag + "  " + part.m.n; color: s.text; font.family: s.hand; font.pixelSize: 13 }
        Text { anchors.right: parent.right; anchors.rightMargin: 10; y: 6
               text: isFinite(part.m.v) ? Math.round(part.m.v) + "%" : "—"; color: part.m.v > 85 ? s.negative : s.text
               font.family: s.hand; font.pixelSize: 24 }
        Text { x: 10; y: 30; text: part.m.sub; color: s.muted; font.family: s.hand; font.pixelSize: 13 }
        // dimension line: |<———— value ————>| with the measured span solid
        Item {
            x: 10; y: 62; width: parent.width - 20; height: 16
            readonly property real f: Math.max(0.02, Math.min(1, (isFinite(part.m.v) ? part.m.v : 0) / 100))
            Rectangle { y: 7; width: parent.width; height: 1; color: s.text; opacity: 0.35 }
            Rectangle { y: 0; width: 1; height: 16; color: s.text }
            Rectangle { x: parent.width - 1; y: 4; width: 1; height: 8; color: s.text; opacity: 0.5 }
            Rectangle { y: 6; width: parent.width * parent.f; height: 3; color: part.m.v > 85 ? s.negative : s.text
                        Behavior on width { NumberAnimation { duration: 700; easing.type: Easing.OutCubic } } }
            Rectangle { x: parent.width * parent.f - 1; y: 0; width: 1; height: 16; color: s.text }
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true
            Text { text: "GENERAL ARRANGEMENT"; color: s.text; font.family: s.hand; font.pixelSize: 16; font.letterSpacing: 2 }
            Item { Layout.fillWidth: true }
            Text { text: "SCALE 1:1"; color: s.muted; font.family: s.hand; font.pixelSize: 12 }
        }
        GridLayout {
            id: grid
            Layout.fillWidth: true
            columns: 2; columnSpacing: 10; rowSpacing: 10
            Repeater { model: s.parts; Part { m: modelData } }
            // idle: the plotter pen's guide line sweeps across the drawing now and then
            Rectangle {
                id: plot
                parent: grid; x: -4; y: -4; width: 1; height: grid.height + 8
                color: s.accent; opacity: 0
            }
            SequentialAnimation {
                id: plotA
                NumberAnimation { target: plot; property: "opacity"; to: 0.55; duration: 200 }
                NumberAnimation { target: plot; property: "x"; from: -4; to: grid.width + 4; duration: 2200; easing.type: Easing.InOutSine }
                NumberAnimation { target: plot; property: "opacity"; to: 0; duration: 200 }
            }
            Timer { interval: 12000; running: s.motion; repeat: true; onTriggered: plotA.restart() }
        }
        // title block
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 40; color: "transparent"; border.color: s.text; border.width: 1.5
            RowLayout {
                anchors.fill: parent; anchors.margins: 6; spacing: 0
                Repeater {
                    model: [["DWG", s.info.host || "—"], ["KERNEL", String(s.info.kernel || "—").split("-")[0]], ["IN SERVICE", P.uptime(s.d.uptime)], ["NET", P.rate(s.d.rx)]]
                    ColumnLayout {
                        Layout.fillWidth: true; spacing: 0
                        Text { text: modelData[0]; color: s.muted; font.family: s.hand; font.pixelSize: 11; font.letterSpacing: 1 }
                        Text { text: modelData[1]; color: s.text; font.family: s.hand; font.pixelSize: 13; elide: Text.ElideRight; Layout.fillWidth: true }
                    }
                }
            }
        }
    }
}
