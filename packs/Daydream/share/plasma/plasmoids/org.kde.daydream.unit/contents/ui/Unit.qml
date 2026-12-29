import QtQuick
import "../code/parse.js" as P

// A little white memory unit. Its pale LCD shows the time in chunky pixel figures, four pixel bars for processor,
// memory, graphics load and video memory (disk and swap without a graphics card) and a tiny resident who blinks and
// glances around. Readings in Varela Round under the screen; a pad and two keys below, and the orange arcs.
Item {
    id: u
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#28282c"
    property color muted: "#767470"
    property color accent: "#f26522"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Varela Round"
    property date now: new Date()
    property bool blink: false
    property int look: 0
    readonly property color orange: "#f26522"
    implicitWidth: 400
    implicitHeight: 436
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: u.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var bars: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video mem", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed) + " / " + P.bytes(d.vramTotal) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    onBarsChanged: lcd.requestPaint()
    onNowChanged: lcd.requestPaint()
    onBlinkChanged: lcd.requestPaint()
    onLookChanged: lcd.requestPaint()

    Rectangle {   // the shell
        anchors.fill: parent; radius: 34; color: "#f0eee8"
        border.color: "#bcbab4"; border.width: 1.5
        Rectangle {   // the screen bezel
            x: 30; y: 26; width: parent.width - 60; height: 212; radius: 12; color: "#d8d6d0"
            Canvas {
                id: lcd
                x: 12; y: 12; width: parent.width - 24; height: parent.height - 24
                readonly property var glyphs: ({
                    "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"], "2": ["111", "001", "111", "100", "111"],
                    "3": ["111", "001", "111", "001", "111"], "4": ["101", "101", "111", "001", "001"], "5": ["111", "100", "111", "001", "111"],
                    "6": ["111", "100", "111", "101", "111"], "7": ["111", "001", "001", "001", "001"], "8": ["111", "101", "111", "101", "111"],
                    "9": ["111", "101", "111", "001", "111"], ":": ["0", "1", "0", "1", "0"] })
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    var cols = 48, rows = 30, px = Math.floor(Math.min(width / cols, height / rows)), ox = Math.floor((width - cols * px) / 2), oy = Math.floor((height - rows * px) / 2)
                    g.fillStyle = "#c2cfb2"; g.fillRect(0, 0, width, height)
                    var on = []
                    function set(c, r) { if (c >= 0 && c < cols && r >= 0 && r < rows) on.push([c, r]) }
                    // the time, glyphs drawn at twice size
                    var t = Qt.formatTime(u.now, "hh:mm"), cx = 6
                    for (var i = 0; i < t.length; i++) {
                        var gl = glyphs[t[i]]; if (!gl) continue
                        for (var r = 0; r < 5; r++) for (var cc = 0; cc < gl[r].length; cc++)
                            if (gl[r][cc] === "1") { set(cx + cc * 2, 2 + r * 2); set(cx + cc * 2 + 1, 2 + r * 2); set(cx + cc * 2, 3 + r * 2); set(cx + cc * 2 + 1, 3 + r * 2) }
                        cx += gl[0].length * 2 + 2
                    }
                    // four bars
                    for (var b = 0; b < 4; b++) {   // four solid bars standing on a baseline
                        var hgt = Math.max(1, Math.round(13 * u.bars[b].f / 100)), bx = 4 + b * 7
                        for (var y2 = 0; y2 < hgt; y2++) for (var xx = 0; xx < 5; xx++) set(bx + xx, 26 - y2)
                    }
                    for (var bl = 3; bl < 32; bl++) set(bl, 28)
                    // the resident: a round little blob with eyes that blink and look about
                    var sprite = ["00111100", "01111110", "11111111", "11111111", "11111111", "11111111", "01111110", "00100100"]
                    var sx = 36, sy = 16
                    for (var rr = 0; rr < 8; rr++) for (var c2 = 0; c2 < 8; c2++) if (sprite[rr][c2] === "1") set(sx + c2, sy + rr)
                    var faint = []
                    if (!u.blink) { var e = 2 + u.look; faint.push([sx + e, sy + 3]); faint.push([sx + e + 3, sy + 3]) }
                    else { faint.push([sx + 2, sy + 3]); faint.push([sx + 3, sy + 3]); faint.push([sx + 5, sy + 3]); faint.push([sx + 6, sy + 3]) }
                    // unlit pixels, faintly
                    g.fillStyle = "rgba(29,42,42,0.07)"
                    for (var a = 0; a < cols; a++) for (var bb = 0; bb < rows; bb++) g.fillRect(ox + a * px + 1, oy + bb * px + 1, px - 1, px - 1)
                    g.fillStyle = "#1d2a2a"
                    for (var k = 0; k < on.length; k++) g.fillRect(ox + on[k][0] * px + 1, oy + on[k][1] * px + 1, px - 1, px - 1)
                    g.fillStyle = "#c2cfb2"   // the eyes are holes in the blob
                    for (var m = 0; m < faint.length; m++) g.fillRect(ox + faint[m][0] * px + 1, oy + faint[m][1] * px + 1, px - 1, px - 1)
                }
            }
        }
        Grid {   // the readings under the screen
            x: 30; y: 252; width: parent.width - 60; columns: 2; rowSpacing: 6; columnSpacing: 10
            Repeater {
                model: u.bars
                Column {
                    width: (u.width - 70) / 2
                    Text { text: modelData.n; color: "#767470"; font.family: u.face; font.pixelSize: 13 }
                    Text { text: modelData.s; color: "#28282c"; font.family: u.face; font.pixelSize: modelData.s.length > 8 ? 15 : 20 }
                }
            }
        }
        Item {   // a pad and two keys
            x: 40; y: 356; width: parent.width - 80; height: 64
            Rectangle { x: 18; y: 4; width: 18; height: 54; radius: 4; color: "#d0cec8" }
            Rectangle { x: 0; y: 22; width: 54; height: 18; radius: 4; color: "#d0cec8" }
            Rectangle { x: parent.width - 118; y: 20; width: 30; height: 30; radius: 15; color: "#d0cec8" }
            Rectangle { x: parent.width - 80; y: 8; width: 30; height: 30; radius: 15; color: "#d0cec8" }
            Canvas {   // the orange arcs
                x: parent.width - 34; y: 4; width: 34; height: 40
                onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "#f26522"; g.lineCap = "round"
                           var rs = [14, 9, 4]; for (var i = 0; i < 3; i++) { g.lineWidth = 3; g.globalAlpha = 1 - i * 0.15; g.beginPath(); g.arc(18, 30, rs[i], Math.PI, 1.5 * Math.PI); g.stroke() } }
            }
        }
    }

    Timer {   // idle: the resident blinks, and now and then looks the other way
        interval: 3400; running: u.motion; repeat: true
        onTriggered: { u.blink = true; unblink.restart(); if (Math.random() < 0.35) u.look = u.look === 0 ? 1 : (u.look === 1 ? -1 : 0) }
    }
    Timer { id: unblink; interval: 180; onTriggered: u.blink = false }
}
