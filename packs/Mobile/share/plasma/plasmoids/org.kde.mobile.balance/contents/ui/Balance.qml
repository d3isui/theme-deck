import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A mobile in the corner of the gallery. The red disc weighs the processor; the arm on the right carries memory
// (the petal) and disk (the yellow disc). Each shape grows with its load and the arms tip toward the heavier side.
Item {
    id: m
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#141414"
    property color muted: "#78766f"
    property color accent: "#ce2c20"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Syne"
    readonly property bool dark: text.r > 0.5
    readonly property color wire: dark ? "#d2cec6" : "#181818"
    readonly property color cRed: dark ? "#e84834" : "#ce2c20"
    readonly property color cBlack: dark ? "#ece8de" : "#161616"
    readonly property color cYellow: dark ? "#f4c43c" : "#eeb818"
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real disk: v(d.disk)
    readonly property real gpu: v(d.gpu)
    readonly property bool hasGpu: P.hasGpu(d)
    readonly property color cBlue: dark ? "#5a8ce8" : "#1c4ab4"
    implicitWidth: 420
    implicitHeight: hasGpu ? 490 : 470

    // a slow sway shared by everything
    property real sway: 0
    SequentialAnimation on sway {
        loops: Animation.Infinite; running: m.motion
        NumberAnimation { from: -1; to: 1; duration: 3600; easing.type: Easing.InOutSine }
        NumberAnimation { from: 1; to: -1; duration: 3600; easing.type: Easing.InOutSine }
    }
    function size(x) { return 34 + x * 0.5 }
    // torque: weight of each side times its lever; the arm tips toward the heavier side
    property real tip1: Math.max(-14, Math.min(14, ((mem + disk) * 0.5 - cpu) * 0.18))
    property real tip2: Math.max(-16, Math.min(16, (disk - mem) * 0.2))
    Behavior on tip1 { SpringAnimation { spring: 1.2; damping: 0.12 } }
    Behavior on tip2 { SpringAnimation { spring: 1.4; damping: 0.12 } }

    Item {
        id: stage
        width: parent.width; height: 360
        // the ceiling hook and the main wire
        Rectangle { x: parent.width * 0.55 - 5; y: 0; width: 10; height: 2; color: m.wire }
        Rectangle { x: parent.width * 0.55 - 0.75; y: 0; width: 1.5; height: 60; color: m.wire }
        Item {   // the main arm, pivoting where the wire meets it
            id: arm1
            x: parent.width * 0.55; y: 60
            rotation: m.tip1 + m.sway * 1.6
            Canvas {   // a gently bowed wire
                id: bar1
                x: -stage.width * 0.40; y: -8; width: stage.width * 0.78; height: 16
                onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = m.wire; g.lineWidth = 1.6; g.beginPath(); g.moveTo(0, 8); g.quadraticCurveTo(width / 2, 1, width, 8); g.stroke() }
                Component.onCompleted: requestPaint()
            }
            // left end: processor, a red disc
            Item {
                x: -stage.width * 0.40; y: 0
                rotation: -arm1.rotation
                Rectangle { x: -0.6; y: 0; width: 1.2; height: 70; color: m.wire }
                Rectangle { width: m.size(m.cpu); height: width; radius: width / 2; color: m.cRed; x: -width / 2; y: 70
                    Behavior on width { NumberAnimation { duration: 900; easing.type: Easing.OutCubic } } }
            }
            // graphics: a blue triangle on a long wire, between the red disc and the pivot
            Item {
                visible: m.hasGpu
                x: -stage.width * 0.17; y: 0
                rotation: -arm1.rotation
                Rectangle { x: -0.6; y: 0; width: 1.2; height: 118; color: m.wire }
                Canvas {
                    id: tri
                    property real s: m.size(m.gpu) * 0.9
                    width: s; height: s * 0.87; x: -s / 2; y: 118
                    onSChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = m.cBlue; g.beginPath(); g.moveTo(width / 2, 0); g.lineTo(width, height); g.lineTo(0, height); g.closePath(); g.fill() }
                    Behavior on s { NumberAnimation { duration: 900; easing.type: Easing.OutCubic } }
                }
            }
            // right end: the second arm
            Item {
                x: stage.width * 0.38; y: 0
                rotation: -arm1.rotation
                Rectangle { x: -0.6; y: 0; width: 1.2; height: 50; color: m.wire }
                Item {
                    id: arm2
                    y: 50
                    rotation: m.tip2 - m.sway * 2.4
                    Rectangle { x: -stage.width * 0.17; y: -0.8; width: stage.width * 0.34; height: 1.6; color: m.wire }
                    Item {   // memory: a petal
                        x: -stage.width * 0.17; rotation: -arm2.rotation
                        Rectangle { x: -0.6; width: 1.2; height: 40; color: m.wire }
                        Canvas {
                            id: petal
                            property real s: m.size(m.mem) * 1.5
                            width: s; height: s * 0.55; x: -s / 2; y: 40
                            onSChanged: requestPaint()
                            onPaint: {
                                var g = getContext("2d"); g.reset(); g.fillStyle = m.cBlack
                                g.beginPath(); g.moveTo(0, height / 2)
                                g.bezierCurveTo(width * 0.3, -height * 0.2, width * 0.7, -height * 0.2, width, height / 2)
                                g.bezierCurveTo(width * 0.7, height * 1.2, width * 0.3, height * 1.2, 0, height / 2); g.fill()
                            }
                        }
                    }
                    Item {   // disk: a yellow disc
                        x: stage.width * 0.17; rotation: -arm2.rotation
                        Rectangle { x: -0.6; width: 1.2; height: 56; color: m.wire }
                        Rectangle { width: m.size(m.disk) * 0.9; height: width; radius: width / 2; color: m.cYellow; x: -width / 2; y: 56
                            Behavior on width { NumberAnimation { duration: 900; easing.type: Easing.OutCubic } } }
                    }
                }
            }
        }
    }

    // the museum label
    ColumnLayout {
        anchors.left: parent.left; anchors.right: parent.right; anchors.bottom: parent.bottom
        spacing: 2
        Rectangle { Layout.preferredWidth: 28; Layout.preferredHeight: 2; color: m.cRed; Layout.bottomMargin: 8 }
        Text { text: "Untitled (Load)"; color: m.text; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 19 }
        Text { text: (m.info.host || "this machine") + ", " + Qt.formatDate(new Date(), "yyyy"); color: m.muted; font.family: m.face; font.pixelSize: 13 }
        Text { text: "steel wire, sheet aluminium, paint"; color: m.muted; font.family: m.face; font.italic: true; font.pixelSize: 13 }
        Text {
            Layout.topMargin: 6
            text: "processor " + Math.round(m.cpu) + "   ·   memory " + Math.round(m.mem) + "   ·   disk " + Math.round(m.disk)
            color: m.text; font.family: m.face; font.pixelSize: 13; font.letterSpacing: 0.4
        }
        Text {
            visible: m.hasGpu
            text: "graphics " + Math.round(m.gpu) + "   ·   video memory " + P.vram(m.d)
            color: m.text; font.family: m.face; font.pixelSize: 13; font.letterSpacing: 0.4
        }
    }
}
