import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasma5support as Plasma5Support
import org.kde.kirigami as Kirigami
import "../code/parse.js" as P

PlasmoidItem {
    id: root

    readonly property string probe: Qt.resolvedUrl("../code/hud.sh").toString().replace(/^file:\/\//, "")
    readonly property string cmdFast: "sh '" + probe + "' fast"
    readonly property string cmdSlow: "sh '" + probe + "' slow"

    property var last: null
    property double lastT: 0
    property var d: ({})
    property var info: ({})
    property var cpuHist: []
    property var rxHist: []
    property var txHist: []

    function push(arr, v) {
        var a = arr.slice(-59); a.push(v); return a
    }

    Plasmoid.backgroundHints: PlasmaCore.Types.DefaultBackground | PlasmaCore.Types.ConfigurableBackground
    preferredRepresentation: Plasmoid.formFactor === PlasmaCore.Types.Planar ? fullRepresentation : compactRepresentation
    toolTipMainText: "The Score"
    toolTipSubText: "CPU " + P.pct(d.cpu) + "%  ·  MEM " + P.pct(d.mem) + "%  ·  " + P.temp(d.cpuTemp)

    // Readings glide to each new sample instead of jumping (about 0.6 s at ~25 fps, then nothing until the next one).
    // Plasma's animation speed set to Instant turns this and every idle animation off.
    readonly property bool motionOn: Kirigami.Units.longDuration > 0
    property var dFrom: ({})
    property var dTo: ({})
    property int seq: 0
    property double glideT0: 0
    function blend(a, b, t) {
        var o = {}
        for (var k in b) {
            var x = a[k], y = b[k]
            if (k === "seq" || k === "raw") o[k] = y
            else if (typeof y === "number" && typeof x === "number" && isFinite(x) && isFinite(y)) o[k] = x + (y - x) * t
            else if (Array.isArray(y) && Array.isArray(x) && x.length === y.length) {
                var arr = []
                for (var i = 0; i < y.length; i++) arr.push(typeof y[i] === "number" && isFinite(x[i]) && isFinite(y[i]) ? x[i] + (y[i] - x[i]) * t : y[i])
                o[k] = arr
            } else o[k] = y
        }
        return o
    }
    function ease(n) {
        root.seq++; n.raw = Object.assign({}, n); n.seq = root.seq   // raw: the sample itself, for widgets that keep a history
        if (!root.motionOn || !isFinite(Number(root.d.cpu))) { glide.stop(); root.dTo = n; root.d = n; return }
        root.dFrom = root.d; root.dTo = n; root.glideT0 = Date.now(); glide.restart()
    }
    Timer {
        id: glide
        interval: 40; repeat: true
        onTriggered: {
            var t = Math.min(1, (Date.now() - root.glideT0) / 600), e = 1 - Math.pow(1 - t, 3)
            root.d = t >= 1 ? root.dTo : root.blend(root.dFrom, root.dTo, e)
            if (t >= 1) stop()
        }
    }

    Plasma5Support.DataSource {
        id: exec
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => {
            const cur = P.parse(data["stdout"])
            if (source === root.cmdSlow) {
                root.info = cur
            } else {
                const now = Date.now()
                const r = P.derive(root.last, cur, now - root.lastT)
                root.last = cur
                root.lastT = now
                root.ease(r)
                root.cpuHist = root.push(root.cpuHist, r.cpu)
                root.rxHist = root.push(root.rxHist, r.rx)
                root.txHist = root.push(root.txHist, r.tx)
            }
            disconnectSource(source)
        }
    }

    Timer {
        interval: 2000; running: true; repeat: true; triggeredOnStart: true
        onTriggered: exec.connectSource(root.cmdFast)
    }
    Timer {
        interval: 10 * 60 * 1000; running: true; repeat: true; triggeredOnStart: true
        onTriggered: exec.connectSource(root.cmdSlow)
    }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: compact.implicitWidth + 8
        onClicked: root.expanded = !root.expanded
        Text {
            id: compact
            anchors.centerIn: parent
            text: "CPU " + P.pct(root.d.cpu) + "%  " + P.temp(root.d.cpuTemp)
            color: root.d.cpu > 85 ? Kirigami.Theme.negativeTextColor : Kirigami.Theme.textColor
        }
    }

    // The deck's widget font (themes font widget …, or the picker): one family for every label in the widget, and a
    // size for the whole widget. Read from a small file every few seconds, so a change shows up without re-applying.
    // Labels keep their own font until you pick one, and get it back exactly when you reset.
    readonly property string fontCmd: "cat \"${XDG_DATA_HOME:-$HOME/.local/share}/theme-deck/widget-font\" 2>/dev/null; echo"
    property string fontFace: ""
    property real fontScale: 1
    property var fontOrig: new Map()
    function fontWalk(it) {
        if (!it) return
        if (it.font !== undefined && it.text !== undefined && it.font && typeof it.font.family === "string") {
            if (!root.fontOrig.has(it)) root.fontOrig.set(it, it.font.family)
            var want = root.fontFace || root.fontOrig.get(it)
            if (it.font.family !== want) it.font.family = want
        }
        var ch = it.children
        for (var i = 0; ch && i < ch.length; i++) root.fontWalk(ch[i])
    }
    function fontRead(out) {
        var face = "", sc = 1, lines = String(out || "").split("\n")
        for (var i = 0; i < lines.length; i++) {
            var m = lines[i].match(/^(face|scale)=(.*)$/)
            if (!m) continue
            if (m[1] === "face") face = m[2].trim()
            else { var n = parseFloat(m[2]); if (isFinite(n)) sc = Math.max(0.6, Math.min(2, n)) }
        }
        root.fontScale = sc
        var changed = face !== root.fontFace
        root.fontFace = face
        if (face !== "" || changed) root.fontWalk(root.fullRepresentationItem)
    }
    Plasma5Support.DataSource {
        id: fontSrc
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => { root.fontRead(data["stdout"]); disconnectSource(source) }
    }
    Timer { interval: 3000; running: true; repeat: true; triggeredOnStart: true; onTriggered: fontSrc.connectSource(root.fontCmd) }

    fullRepresentation: Item {
        Layout.minimumWidth: (360) * root.fontScale
        Layout.preferredWidth: (score.implicitWidth) * root.fontScale
        Layout.minimumHeight: (score.implicitHeight) * root.fontScale
        Layout.preferredHeight: (score.implicitHeight) * root.fontScale

        Score {
            scale: root.fontScale; transformOrigin: Item.TopLeft
            id: score
            width: parent.width / root.fontScale
            d: root.d
            motion: root.motionOn
            info: root.info
            ink: Kirigami.Theme.textColor
            muted: Kirigami.Theme.disabledTextColor
            rule: Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.16)
            cobalt: Kirigami.Theme.highlightColor
            vermilion: Kirigami.Theme.negativeTextColor
        }
    }
}
