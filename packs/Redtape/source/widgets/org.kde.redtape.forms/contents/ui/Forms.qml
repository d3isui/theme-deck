import QtQuick
import "../code/parse.js" as P

// An in-tray on a sunny base office desk, a slow ceiling fan's shadow sweeping over it. Four forms in triplicate fill the
// tray — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — each with
// its reading typed in and a red stamp that thumps down in turn while idle: APPROVED, DENIED, RESUBMIT or SEE OVER. A desk
// clock and a duty card give the time, date, load and uptime, and a sign on the wall loops back on itself.
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#282218"
    property color muted: "#786a50"
    property color accent: "#c82828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Wallpoet"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var forms: [ { n: "FORM P-1  PROCESSOR", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "FORM M-2  MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                   gpu ? { n: "FORM G-3  GRAPHICS", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "FORM D-3  DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "FORM V-4  VIDEO MEMORY", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "FORM S-4  SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property var verdicts: ["APPROVED", "DENIED", "RESUBMIT", "SEE OVER"]
    readonly property int beat: Math.floor(t / 1.5)

    Rectangle { anchors.fill: parent; color: "#8a6e4a"; radius: 2 }
    Rectangle { x: f.motion ? -200 + (f.t * 40) % 860 : 100; y: 0; width: 120; height: parent.height; color: "#000000"; opacity: 0.06; rotation: 20 }
    Rectangle {   // wall sign
        x: 14; y: 12; width: 432; height: 30; color: "#efe2c0"; border.color: "#5a5a38"
        Text { anchors.centerIn: parent; text: "SUBMIT FORM A TO OBTAIN FORM B. FORM B REQUIRED FOR FORM A."; color: "#5a5a38"; font.family: f.face; font.pixelSize: 9 }
    }
    Column {
        x: 14; y: 54; spacing: 6
        Repeater { model: f.forms
            Item { width: 290; height: 86
                Rectangle { x: 4; y: 4; width: 286; height: 82; color: "#d8c8a0" }
                Rectangle { width: 286; height: 82; color: "#f6eed6"; border.color: "#b8a478"
                    Text { x: 8; y: 6; text: modelData.n; color: "#5a5a38"; font.family: f.face; font.pixelSize: 11 }
                    Rectangle { x: 8; y: 24; width: 170; height: 1; color: "#b8a478" }
                    Text { x: 8; y: 30; text: modelData.s; color: "#282218"; font.family: f.face; font.pixelSize: modelData.s.length > 8 ? 13 : 20 }
                    Row { x: 8; y: 62; spacing: 2; Repeater { id: ticks; property real pf: modelData.f; model: 20; Rectangle { width: 7; height: 8; color: index < Math.round(ticks.pf / 5) ? (ticks.pf > 85 ? "#c82828" : "#5a5a38") : "#e4d8b8" } } }
                    Rectangle {
                        property bool down: !f.motion || f.beat % 4 >= index
                        x: 186; y: 16; width: 92; height: 36; radius: 4; color: "transparent"; border.color: "#c82828"; border.width: 2; rotation: -12
                        opacity: down ? 0.85 : 0; scale: down ? 1 : 1.4
                        Behavior on scale { enabled: f.motion; NumberAnimation { duration: 140 } }
                        Text { anchors.centerIn: parent; text: f.verdicts[(index + f.beat) % 4]; color: "#c82828"; font.family: f.face; font.pixelSize: 12 } } } } }
    }
    Rectangle {   // desk clock
        x: 318; y: 56; width: 128; height: 128; radius: 64; color: "#3a3a28"; border.color: "#1e1e14"; border.width: 3
        Rectangle { anchors.fill: parent; anchors.margins: 8; radius: 56; color: "#f6eed6" }
        Rectangle { x: 62; y: 30; width: 4; height: 34; radius: 2; color: "#282218"; transformOrigin: Item.Bottom; rotation: (f.now.getHours() % 12 + f.now.getMinutes() / 60) * 30 }
        Rectangle { x: 63; y: 20; width: 2; height: 44; color: "#282218"; transformOrigin: Item.Bottom; rotation: f.now.getMinutes() * 6 }
        Rectangle { x: 58; y: 58; width: 12; height: 12; radius: 6; color: "#c82828" }
    }
    Rectangle {   // duty card
        x: 318; y: 200; width: 128; height: 180; color: "#f6eed6"; rotation: 3; border.color: "#b8a478"
        Text { x: 10; y: 6; text: Qt.formatTime(f.now, "HHmm"); color: "#282218"; font.family: f.face; font.pixelSize: 30 }
        Text { x: 10; y: 46; text: Qt.formatDate(f.now, "ddd d MMM").toUpperCase(); color: "#5a5a38"; font.family: f.face; font.pixelSize: 11 }
        Text { x: 10; y: 72; text: "LOAD " + String(f.d.load || "0").split(" ")[0]; color: "#5a5a38"; font.family: f.face; font.pixelSize: 11 }
        Text { x: 10; y: 92; text: "MISSIONS"; color: "#5a5a38"; font.family: f.face; font.pixelSize: 11 }
        Text { x: 10; y: 108; text: P.uptime(f.d.uptime).toUpperCase(); color: "#282218"; font.family: f.face; font.pixelSize: 13 }
        Text { x: 10; y: 140; text: "+ ONE MORE"; color: "#c82828"; font.family: f.face; font.pixelSize: 11 }
    }
    Timer { interval: 100; running: f.motion; repeat: true; onTriggered: f.t += 0.1 }
}
