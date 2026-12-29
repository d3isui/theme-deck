// Theme Deck — a picker window for the Plasma themes in ~/.local/share/theme-deck/library.
// It reads the library with `themes json`, switches with `themes apply` and keeps favourites with `themes fav`,
// so it does exactly what the terminal deck does (unwinds the current theme first, keeps your own panels backed up).
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Window
import QtCore
import org.kde.plasma.plasma5support as P5

ApplicationWindow {
    id: win
    width: 1360; height: 820
    minimumWidth: 980; minimumHeight: 620
    visible: true
    title: "Theme Deck"

    SystemPalette { id: pal; colorGroup: SystemPalette.Active }
    color: pal.window

    property var lib: ({ themes: [], current: { index: -1, variant: "" }, panels: "theme" })
    property int sel: -1            // index into lib.themes
    property string selVariant: ""
    property string busyText: ""
    property var fontCat: []          // every font you can pick (`themes font catalog`)
    property string fontBusy: ""      // what a font change is doing, while it runs
    property string log: ""
    property string filter: ""
    // filters: OR inside a group, AND across groups (tags come from tags.tsv via `themes json`)
    property var selSources: []
    property var selMoods: []
    property var selColours: []
    readonly property int activeFilters: selSources.length + selMoods.length + selColours.length
    readonly property var sourceList: ["Games", "Movies", "Books", "Albums", "Anime", "Consoles", "Originals"]
    readonly property var moodList: ["Cozy", "Moody", "Neon", "Retro", "Nature", "Space", "Minimal", "Playful", "Elegant", "Spooky", "Japanese", "Action"]
    readonly property var colourList: [["Red", "#d63a3a"], ["Orange", "#ef8a2c"], ["Yellow", "#f2c933"], ["Green", "#4caf50"], ["Teal", "#26a69a"], ["Blue", "#3a7bd5"],
                                       ["Purple", "#8e54c9"], ["Pink", "#ec6fa8"], ["Brown", "#8b5a3c"], ["Black", "#151515"], ["White", "#f6f6f6"], ["Grey", "#8a8a8a"]]
    property int cardW: 290           // grid card width, set with the size slider (remembered)
    property bool showFilters: true   // the filter panel (remembered)
    property bool bigOpen: false      // the large preview
    property string bigView: "desktop"   // desktop | title
    property bool bigZoom: false
    Settings {
        location: StandardPaths.writableLocation(StandardPaths.ConfigLocation) + "/theme-deck-picker.conf"
        property alias cardWidth: win.cardW
        property alias filtersShown: win.showFilters
    }
    property string bars: "theme"   // theme | 1 | 2 | keep
    // favourites: theme keys in the order they were added (kept by `themes fav` in ~/.local/share/theme-deck/favorites).
    // A toggle shows at once; the library is re-read right after so the picker and the terminal deck always agree.
    property var favKeys: lib.favorites || []
    readonly property var favThemes: {
        var out = []
        for (var k = 0; k < favKeys.length; k++)
            for (var i = 0; i < lib.themes.length; i++) if (lib.themes[i].key === favKeys[k]) { out.push(i); break }
        return out
    }
    readonly property color heart: "#e0456a"

    readonly property var selTheme: sel >= 0 && sel < lib.themes.length ? lib.themes[sel] : null
    function variantOf(t, id) { for (var i = 0; i < t.variants.length; i++) if (t.variants[i].id === id) return t.variants[i]; return t.variants[0] }
    function isCurrent(t) { return lib.current && lib.current.index === t.index }
    function isFav(t) { return !!t && favKeys.indexOf(t.key) >= 0 }
    function toggleFav(t) {
        if (!t) return
        var on = !isFav(t), keys = favKeys.slice()
        if (on) keys.push(t.key); else keys.splice(keys.indexOf(t.key), 1)
        favKeys = keys
        sh.connectSource("themes " + (on ? "fav " : "unfav ") + q(t.key) + " >/dev/null 2>&1; themes json")
    }
    function anyIn(list, picked) { if (!picked.length) return true; for (var i = 0; i < (list || []).length; i++) if (picked.indexOf(list[i]) >= 0) return true; return false }
    function shown(t) {
        if (selSources.length && selSources.indexOf(t.source || "Originals") < 0) return false
        if (!anyIn(t.moods, selMoods) || !anyIn(t.colours, selColours)) return false
        if (!filter) return true
        var f = filter.toLowerCase()
        return t.name.toLowerCase().indexOf(f) >= 0 || t.blurb.toLowerCase().indexOf(f) >= 0
            || (t.source || "").toLowerCase() === f || (t.moods || []).join(" ").toLowerCase().indexOf(f) >= 0 || (t.colours || []).join(" ").toLowerCase().indexOf(f) >= 0
    }
    // the themes the grid shows, in library order (theme indexes)
    readonly property var visibleIdx: {
        var o = []
        for (var i = 0; i < lib.themes.length; i++) if (shown(lib.themes[i])) o.push(i)
        return o
    }
    function toggleIn(name, value) { var a = win[name].slice(), k = a.indexOf(value); if (k >= 0) a.splice(k, 1); else a.push(value); win[name] = a }
    function clearFilters() { selSources = []; selMoods = []; selColours = []; search.text = "" }
    function countFor(group, value) {   // how many themes a chip would show, given the other groups
        var n = 0
        for (var i = 0; i < lib.themes.length; i++) {
            var t = lib.themes[i]
            if (group !== "s" && selSources.length && selSources.indexOf(t.source || "Originals") < 0) continue
            if (group !== "m" && !anyIn(t.moods, selMoods)) continue
            if (group !== "c" && !anyIn(t.colours, selColours)) continue
            if (group === "s" ? (t.source || "Originals") === value : (group === "m" ? (t.moods || []).indexOf(value) >= 0 : (t.colours || []).indexOf(value) >= 0)) n++
        }
        return n
    }
    function step(d) {   // the next / previous theme among the ones shown
        var L = visibleIdx.length ? visibleIdx : []
        if (!L.length) return
        var p = L.indexOf(sel)
        var n = p < 0 ? L[0] : L[(p + d + L.length) % L.length]
        pick(n, ""); grid.positionViewAtIndex(L.indexOf(n), GridView.Contain)
    }
    function openBig() { if (selTheme) { bigView = "desktop"; bigZoom = false; bigOpen = true } }
    function bigSource(v) { return v ? (v.big ? v.big : v.preview) : "" }
    function q(s) { return "'" + String(s).replace(/'/g, "'\\''") + "'" }
    function styleName(s) { return s === "2" ? "menu bar + dock" : "all-in-one bar" }

    // ---------------------------------------------------------------- running `themes`
    P5.DataSource {
        id: sh
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => {
            disconnectSource(source)
            var out = String(data["stdout"] || ""), err = String(data["stderr"] || "")
            if (source.indexOf("themes font catalog") >= 0) {
                try { win.fontCat = JSON.parse(out).fonts } catch (e) { win.log = "Couldn't read the font list: " + e }
                win.fontBusy = ""
                return
            }
            if (source.indexOf("themes json") >= 0 && source.indexOf("apply") < 0 && source.indexOf("restore") < 0) {
                try {
                    var keep = win.selTheme ? win.selTheme.dir : ""
                    win.lib = JSON.parse(out)
                    win.bars = win.lib.panels || "theme"
                    win.favKeys = win.lib.favorites || []
                    win.fontBusy = ""
                    var idx = -1
                    for (var i = 0; i < win.lib.themes.length; i++) if (win.lib.themes[i].dir === keep) idx = i
                    if (idx < 0 && win.lib.current.index >= 0) idx = win.lib.current.index
                    if (idx < 0 && win.lib.themes.length) idx = 0
                    win.pick(idx, idx >= 0 && win.lib.current.index === win.lib.themes[idx].index ? win.lib.current.variant : "")
                } catch (e) { win.log = "Couldn't read the theme library: " + e + "\n" + err }
                return
            }
            // an apply or a restore finished
            win.log = (out + (err ? "\n" + err : "")).replace(/\x1b\[[0-9;]*m/g, "").trim()
            win.busyText = ""
            win.reload()
        }
    }
    function reload() { sh.connectSource("themes json") }
    // fonts: a change runs `themes font …` and re-reads the library; adding your own re-reads the font list
    function fontRun(args, what) { fontBusy = what; sh.connectSource("themes font " + args + " >/dev/null 2>&1; themes json") }
    function fontAdd(paths) {
        var a = []
        for (var i = 0; i < paths.length; i++) a.push(q(paths[i]))
        fontBusy = "Adding your fonts…"
        sh.connectSource("themes font add " + a.join(" ") + " >/dev/null 2>&1; themes font catalog")
    }
    function run(cmd, what) { busyText = what; log = ""; sh.connectSource(cmd + " 2>&1; themes json >/dev/null") }
    function apply() {
        if (!selTheme) return
        var v = selVariant || selTheme.defaultVariant
        run("themes panels " + q(bars) + " >/dev/null; themes apply " + q(selTheme.key) + " " + q(v),
            "Switching to " + selTheme.name + " · " + variantOf(selTheme, v).label + "…")
    }
    function restore() { run("themes restore", "Putting your own desktop back…") }
    function pick(i, v) {
        sel = i
        if (i < 0) return
        var t = lib.themes[i]
        selVariant = v || t.defaultVariant
        grid.currentIndex = visibleIdx.indexOf(i)
    }
    Component.onCompleted: { reload(); sh.connectSource("themes font catalog") }

    // ---------------------------------------------------------------- layout
    header: ToolBar {
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 12; anchors.rightMargin: 12
            spacing: 12
            Label { text: "Theme Deck"; font.pixelSize: 20; font.bold: true }
            Label {
                text: win.lib.current.index >= 0
                      ? "In use: " + (function () { for (var i = 0; i < win.lib.themes.length; i++) if (win.lib.themes[i].index === win.lib.current.index) return win.lib.themes[i].name + " · " + win.variantOf(win.lib.themes[i], win.lib.current.variant).label; return "" })()
                      : "In use: your own desktop"
                opacity: 0.7
            }
            Item { Layout.fillWidth: true }
            Label { text: "Card size"; opacity: 0.7 }
            Slider {
                id: sizer
                from: 200; to: 620; stepSize: 10
                value: win.cardW
                Layout.preferredWidth: 140
                onMoved: win.cardW = value
                ToolTip.visible: hovered; ToolTip.delay: 600; ToolTip.text: "Make the theme cards bigger or smaller"
            }
            Button {
                text: win.activeFilters ? "Filters (" + win.activeFilters + ")" : "Filters"
                icon.name: "view-filter"
                checkable: true
                checked: win.showFilters
                onClicked: win.showFilters = checked
            }
            TextField {
                id: search
                placeholderText: "Search themes…"
                Layout.preferredWidth: 240
                onTextChanged: win.filter = text
            }
            Button {
                text: "Restore my desktop"
                icon.name: "edit-undo"
                enabled: win.busyText === "" && win.lib.current.index >= 0
                onClicked: win.restore()
            }
        }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        ColumnLayout {
        Layout.fillWidth: true; Layout.fillHeight: true
        spacing: 0

        // your favourites, for quick access: click to look, double-click to switch
        Rectangle {
        Layout.fillWidth: true
        implicitHeight: favCol.implicitHeight + 12
        color: pal.window
        ColumnLayout {
            id: favCol
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top
            anchors.leftMargin: 18; anchors.rightMargin: 18; anchors.topMargin: 12
            spacing: 8
            RowLayout {
                spacing: 8
                Label { text: "♥"; color: win.heart; font.pixelSize: 18 }
                Label { text: "Favourites"; font.bold: true; font.pixelSize: 16 }
                Label { visible: win.favThemes.length > 0; text: win.favThemes.length; opacity: 0.55 }
            }
            Label {
                visible: win.favThemes.length === 0
                Layout.fillWidth: true
                text: "Tap the ♡ on any theme (or press F) to keep it here for quick access."
                opacity: 0.6; wrapMode: Text.WordWrap
            }
            ListView {
                id: favList
                visible: win.favThemes.length > 0
                Layout.fillWidth: true; Layout.preferredHeight: 104
                orientation: ListView.Horizontal
                spacing: 10; clip: true
                boundsBehavior: Flickable.StopAtBounds
                model: win.favThemes
                ScrollBar.horizontal: ScrollBar { policy: favList.contentWidth > favList.width ? ScrollBar.AlwaysOn : ScrollBar.AsNeeded }
                delegate: Rectangle {
                    id: chip
                    required property var modelData
                    readonly property var th: win.lib.themes[modelData]
                    readonly property var v: win.sel === modelData ? win.variantOf(th, win.selVariant) : win.variantOf(th, th.defaultVariant)
                    width: 168; height: 94; radius: 7
                    color: pal.base
                    border.width: win.sel === modelData ? 2 : 1
                    border.color: win.sel === modelData ? pal.highlight : Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.15)
                    Rectangle {
                        x: 5; y: 5; width: parent.width - 10; height: 58; radius: 4; clip: true
                        color: chip.v.solid || "#808080"
                        Image { anchors.fill: parent; source: chip.v.preview ? "file://" + chip.v.preview : ""; sourceSize.width: 320; fillMode: Image.PreserveAspectCrop; asynchronous: true }
                        Rectangle {
                            visible: win.isCurrent(chip.th)
                            anchors.right: parent.right; anchors.top: parent.top; anchors.margins: 4
                            width: 9; height: 9; radius: 5; color: pal.highlight; border.color: "white"; border.width: 1.5
                        }
                    }
                    RowLayout {
                        anchors.left: parent.left; anchors.right: parent.right; anchors.bottom: parent.bottom
                        anchors.margins: 7; spacing: 6
                        Image {
                            visible: !!chip.th.icon
                            source: chip.th.icon ? "file://" + chip.th.icon : ""
                            sourceSize.width: 18; sourceSize.height: 18
                            Layout.preferredWidth: 18; Layout.preferredHeight: 18
                        }
                        Label { text: chip.th.name; font.bold: true; elide: Text.ElideRight; Layout.fillWidth: true }
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: { grid.forceActiveFocus(); win.pick(chip.modelData, ""); if (win.visibleIdx.indexOf(chip.modelData) >= 0) grid.positionViewAtIndex(win.visibleIdx.indexOf(chip.modelData), GridView.Contain) }
                        onDoubleClicked: { win.pick(chip.modelData, ""); win.apply() }
                    }
                }
            }
            Rectangle { Layout.fillWidth: true; Layout.topMargin: 4; height: 1; color: Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.12) }
        }
        }

        // filters: where the vibe comes from, the mood, and the colours
        Rectangle {
            Layout.fillWidth: true
            visible: win.showFilters
            implicitHeight: filterCol.implicitHeight + 16
            color: pal.window
            ColumnLayout {
                id: filterCol
                anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top
                anchors.leftMargin: 18; anchors.rightMargin: 18; anchors.topMargin: 8
                spacing: 8
                RowLayout {
                    spacing: 10
                    Label { text: "Inspired by"; font.bold: true; Layout.preferredWidth: 86 }
                    Flow {
                        Layout.fillWidth: true; spacing: 6
                        Repeater {
                            model: win.sourceList
                            Chip { required property var modelData; text: modelData; count: win.countFor("s", modelData); on: win.selSources.indexOf(modelData) >= 0; onToggled: win.toggleIn("selSources", modelData) }
                        }
                    }
                }
                RowLayout {
                    spacing: 10
                    Label { text: "Mood"; font.bold: true; Layout.preferredWidth: 86 }
                    Flow {
                        Layout.fillWidth: true; spacing: 6
                        Repeater {
                            model: win.moodList
                            Chip { required property var modelData; text: modelData; count: win.countFor("m", modelData); on: win.selMoods.indexOf(modelData) >= 0; onToggled: win.toggleIn("selMoods", modelData) }
                        }
                    }
                }
                RowLayout {
                    spacing: 10
                    Label { text: "Colour"; font.bold: true; Layout.preferredWidth: 86 }
                    Flow {
                        Layout.fillWidth: true; spacing: 6
                        Repeater {
                            model: win.colourList
                            Chip { required property var modelData; isSwatch: true; swatch: modelData[1]; text: modelData[0]; count: win.countFor("c", modelData[0]); on: win.selColours.indexOf(modelData[0]) >= 0; onToggled: win.toggleIn("selColours", modelData[0]) }
                        }
                    }
                    Item { Layout.fillWidth: true }
                    Label { text: win.visibleIdx.length + " of " + win.lib.themes.length + " themes"; opacity: 0.65 }
                    Button { text: "Clear"; flat: true; enabled: win.activeFilters > 0 || win.filter !== ""; onClicked: win.clearFilters() }
                }
                Rectangle { Layout.fillWidth: true; height: 1; color: Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.12) }
            }
        }

        // the grid of cards
        ScrollView {
            background: Rectangle { color: pal.window }
            Layout.fillWidth: true; Layout.fillHeight: true
            GridView {
                id: grid
                anchors.fill: parent
                anchors.margins: 12
                clip: true
                cellWidth: Math.floor(width / Math.max(1, Math.floor(width / win.cardW))); cellHeight: Math.round((cellWidth - 24) / 2.39) + 56
                model: win.visibleIdx
                keyNavigationEnabled: true
                focus: true
                onCurrentIndexChanged: if (currentIndex >= 0 && currentIndex < win.visibleIdx.length && win.visibleIdx[currentIndex] !== win.sel) win.pick(win.visibleIdx[currentIndex], "")
                delegate: Item {
                    id: card
                    required property var modelData     // the theme's index in the library
                    readonly property int ti: modelData
                    readonly property var th: win.lib.themes[ti]
                    width: grid.cellWidth; height: grid.cellHeight
                    readonly property var shownV: win.sel === ti ? win.variantOf(th, win.selVariant) : win.variantOf(th, th.defaultVariant)
                    Rectangle {
                        anchors.fill: parent; anchors.margins: 6
                        radius: 8
                        color: Qt.rgba(pal.base.r, pal.base.g, pal.base.b, 1)
                        border.width: win.sel === card.ti ? 3 : 1
                        border.color: win.sel === card.ti ? pal.highlight : Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.15)
                        Rectangle {   // the thumbnail, or the theme's background colour if there's no picture
                            id: thumb
                            x: 6; y: 6; width: parent.width - 12; height: width / 2.39
                            radius: 5; clip: true
                            color: card.shownV.solid || "#808080"
                            Image {
                                anchors.fill: parent
                                source: card.shownV.preview ? "file://" + card.shownV.preview : ""
                                sourceSize.width: 560
                                fillMode: Image.PreserveAspectCrop
                                asynchronous: true
                            }
                            Rectangle {
                                visible: win.isCurrent(card.th)
                                anchors.right: parent.right; anchors.top: parent.top; anchors.margins: 6
                                width: inUse.implicitWidth + 12; height: 20; radius: 10; color: pal.highlight
                                Label { id: inUse; anchors.centerIn: parent; text: "in use"; color: pal.highlightedText; font.pixelSize: 11; font.bold: true }
                            }
                        }
                        RowLayout {
                            anchors.left: parent.left; anchors.right: parent.right; anchors.bottom: parent.bottom
                            anchors.margins: 10
                            Image {   // the theme's Application Launcher icon
                                visible: !!card.th.icon
                                source: card.th.icon ? "file://" + card.th.icon : ""
                                sourceSize.width: 22; sourceSize.height: 22
                                Layout.preferredWidth: 22; Layout.preferredHeight: 22
                            }
                            Label { text: card.th.name; font.bold: true; font.pixelSize: 15; elide: Text.ElideRight; Layout.fillWidth: true }
                            Repeater {
                                model: card.th.variants
                                Rectangle {
                                    required property var modelData
                                    width: 14; height: 14; radius: 7
                                    color: modelData.solid || "#808080"
                                    border.width: 1; border.color: Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.35)
                                }
                            }
                        }
                        MouseArea {
                            anchors.fill: parent
                            hoverEnabled: true
                            onClicked: { grid.forceActiveFocus(); win.pick(card.ti, "") }
                            onDoubleClicked: { win.pick(card.ti, ""); win.apply() }
                        }
                        Rectangle {   // the favourite heart: always shown on favourites, on hover (or when selected) for the rest
                            id: heartBtn
                            readonly property bool on: win.isFav(card.th)
                            x: 12; y: 12; width: 30; height: 30; radius: 15
                            visible: on || cardHover.hovered || win.sel === card.ti
                            color: Qt.rgba(0, 0, 0, heartArea.containsMouse ? 0.6 : 0.42)
                            Label {
                                anchors.centerIn: parent; anchors.verticalCenterOffset: 1
                                text: heartBtn.on ? "♥" : "♡"; color: heartBtn.on ? win.heart : "white"
                                font.pixelSize: 18
                                scale: heartArea.pressed ? 0.85 : 1
                                Behavior on scale { NumberAnimation { duration: 90 } }
                            }
                            MouseArea {
                                id: heartArea
                                anchors.fill: parent; hoverEnabled: true
                                cursorShape: Qt.PointingHandCursor
                                onClicked: win.toggleFav(card.th)
                            }
                            ToolTip.visible: heartArea.containsMouse
                            ToolTip.text: heartBtn.on ? "Remove from favourites" : "Add to favourites"
                            ToolTip.delay: 500
                        }
                        HoverHandler { id: cardHover }
                    }
                }
                Label {
                    anchors.centerIn: parent
                    visible: win.visibleIdx.length === 0 && win.lib.themes.length > 0
                    text: "No themes match these filters."
                    opacity: 0.6; font.pixelSize: 16
                }
                Keys.onReturnPressed: win.apply()
                Keys.onSpacePressed: win.openBig()
                Keys.onPressed: (event) => { if (event.text === "f" || event.text === "F") { win.toggleFav(win.selTheme); event.accepted = true } }
            }
        }
        }

        // the detail pane
        Rectangle {
            Layout.preferredWidth: 480; Layout.fillHeight: true
            color: Qt.darker(pal.window, 1.04)
            ScrollView {
                anchors.fill: parent
                contentWidth: availableWidth
                ColumnLayout {
                    width: parent.width
                    spacing: 12
                    visible: win.selTheme !== null
                    Item { implicitHeight: 4 }
                    Rectangle {
                        Layout.leftMargin: 16; Layout.rightMargin: 16
                        Layout.fillWidth: true; Layout.preferredHeight: width / 2.39
                        radius: 6; clip: true
                        color: win.selTheme ? (win.variantOf(win.selTheme, win.selVariant).solid || "#808080") : "#808080"
                        Image {
                            anchors.fill: parent
                            source: win.selTheme && win.variantOf(win.selTheme, win.selVariant).preview ? "file://" + win.variantOf(win.selTheme, win.selVariant).preview : ""
                            sourceSize.width: 1000
                            fillMode: Image.PreserveAspectFit
                            asynchronous: true
                        }
                        Label {
                            anchors.centerIn: parent
                            visible: win.selTheme && !win.variantOf(win.selTheme, win.selVariant).preview
                            text: "no preview picture"; opacity: 0.6
                        }
                        Rectangle {   // "view large" hint, shown on hover
                            anchors.right: parent.right; anchors.bottom: parent.bottom; anchors.margins: 8
                            width: bigHint.implicitWidth + 16; height: 24; radius: 12
                            color: Qt.rgba(0, 0, 0, 0.6)
                            opacity: prevHover.hovered ? 1 : 0.0
                            Behavior on opacity { NumberAnimation { duration: 120 } }
                            Label { id: bigHint; anchors.centerIn: parent; text: "⤢  View large (Space)"; color: "white"; font.pixelSize: 12 }
                        }
                        HoverHandler { id: prevHover; cursorShape: Qt.PointingHandCursor }
                        TapHandler { onTapped: win.openBig() }
                    }
                    RowLayout {
                        Layout.leftMargin: 16; Layout.rightMargin: 16
                        spacing: 10
                        Image {
                            visible: !!(win.selTheme && win.selTheme.icon)
                            source: win.selTheme && win.selTheme.icon ? "file://" + win.selTheme.icon : ""
                            sourceSize.width: 36; sourceSize.height: 36
                            Layout.preferredWidth: 36; Layout.preferredHeight: 36
                        }
                        Label { text: win.selTheme ? win.selTheme.name : ""; font.pixelSize: 26; font.bold: true; Layout.fillWidth: true; elide: Text.ElideRight }
                        Button {
                            readonly property bool on: win.isFav(win.selTheme)
                            text: on ? "♥  Favourite" : "♡  Add to favourites"
                            palette.buttonText: on ? win.heart : pal.buttonText
                            onClicked: win.toggleFav(win.selTheme)
                            ToolTip.visible: hovered; ToolTip.delay: 600
                            ToolTip.text: on ? "Click to remove it from your favourites" : "Keep it in the Favourites row at the top (or press F)"
                        }
                    }
                    Label {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        text: win.selTheme ? win.selTheme.blurb : ""
                        wrapMode: Text.WordWrap; opacity: 0.85
                    }
                    Label { Layout.leftMargin: 16; text: "Version"; font.bold: true; Layout.topMargin: 6 }
                    Flow {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        spacing: 8
                        Repeater {
                            model: win.selTheme ? win.selTheme.variants : []
                            Button {
                                required property var modelData
                                text: modelData.label
                                checkable: true
                                checked: win.selVariant === modelData.id
                                onClicked: win.selVariant = modelData.id
                                icon.color: "transparent"
                            }
                        }
                    }
                    Label { Layout.leftMargin: 16; text: "Fonts"; font.bold: true; Layout.topMargin: 6 }
                    FontPreview {   // the theme's fonts, loaded from its own files: a live window title and the clock font
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        theme: win.selTheme
                        variant: win.selTheme ? win.variantOf(win.selTheme, win.selVariant) : null
                        catalog: win.fontCat
                    }
                    RowLayout {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.topMargin: 4
                        Label { text: "Choose fonts"; font.bold: true }
                        BusyIndicator { visible: win.fontBusy !== ""; running: visible; Layout.preferredWidth: 22; Layout.preferredHeight: 22 }
                        Label { visible: win.fontBusy !== ""; text: win.fontBusy; opacity: 0.7; elide: Text.ElideRight; Layout.fillWidth: true }
                    }
                    FontSettings {   // swap the titles, clock or widget font for any font the deck has, and set their sizes
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        theme: win.selTheme
                        catalog: win.fontCat
                        isCurrent: !!win.selTheme && win.isCurrent(win.selTheme)
                        busy: win.fontBusy !== ""
                        onCommand: (args, what) => win.fontRun(args, what)
                        onAddFonts: (paths) => win.fontAdd(paths)
                    }
                    Label { Layout.leftMargin: 16; text: "Bars"; font.bold: true; Layout.topMargin: 6 }
                    ComboBox {
                        id: barsBox
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        textRole: "text"; valueRole: "value"
                        model: [
                            { value: "theme", text: "The theme's own (" + (win.selTheme ? win.styleName(win.selTheme.defaultStyle) : "") + ")" },
                            { value: "1", text: "One all-in-one bar" },
                            { value: "2", text: "Menu bar on top + app dock" },
                            { value: "keep", text: "Keep my own panels" }]
                        currentIndex: Math.max(0, ["theme", "1", "2", "keep"].indexOf(win.bars))
                        onActivated: win.bars = currentValue
                    }
                    Label {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        text: "This choice is remembered for every switch, the same as  themes panels  in the terminal."
                        wrapMode: Text.WordWrap; opacity: 0.6; font.pixelSize: 11
                    }
                    RowLayout {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.topMargin: 8
                        Button {
                            text: win.selTheme && win.isCurrent(win.selTheme) && win.lib.current.variant === win.selVariant ? "Apply again" : "Apply"
                            icon.name: "dialog-ok-apply"
                            highlighted: true
                            enabled: win.busyText === "" && win.selTheme !== null
                            onClicked: win.apply()
                        }
                        Label { text: "or double-click a card"; opacity: 0.6 }
                    }
                    Label {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        visible: win.log !== ""
                        text: "Last run"
                        font.bold: true; Layout.topMargin: 6
                    }
                    TextArea {
                        Layout.leftMargin: 16; Layout.rightMargin: 16; Layout.fillWidth: true
                        visible: win.log !== ""
                        readOnly: true; wrapMode: Text.WordWrap
                        text: win.log
                        font.family: "monospace"; font.pixelSize: 11
                    }
                    Item { implicitHeight: 12 }
                }
            }
        }
    }

    // ---------------------------------------------------------------- large preview
    // Space (or a click on the detail picture) opens it; ←/→ step through the themes shown, V switches version,
    // T the title-bar close-up, Z zooms to the picture's own size, F favourites, Enter applies, Esc or Space closes.
    FocusScope {
        id: lightbox
        anchors.fill: parent
        visible: win.bigOpen
        z: 50
        onVisibleChanged: if (visible) lbKeys.forceActiveFocus(); else grid.forceActiveFocus()
        readonly property var th: win.selTheme
        readonly property var v: th ? win.variantOf(th, win.selVariant) : null
        readonly property string src: !v ? "" : (win.bigView === "title" && v.card ? v.card : win.bigSource(v))
        Rectangle { anchors.fill: parent; color: Qt.rgba(0.03, 0.03, 0.04, 0.94) }
        MouseArea { anchors.fill: parent; onClicked: win.bigOpen = false }   // a click on the backdrop closes it
        Item {
            id: lbKeys
            anchors.fill: parent
            focus: true
            Keys.onPressed: (e) => {
                var k = e.key, tx = e.text.toLowerCase()
                if (k === Qt.Key_Escape || k === Qt.Key_Space) win.bigOpen = false
                else if (k === Qt.Key_Left) win.step(-1)
                else if (k === Qt.Key_Right) win.step(1)
                else if (k === Qt.Key_Return || k === Qt.Key_Enter) { win.bigOpen = false; win.apply() }
                else if (tx === "v" && lightbox.th) { var vs = lightbox.th.variants, i = 0; for (; i < vs.length; i++) if (vs[i].id === win.selVariant) break; win.selVariant = vs[(i + 1) % vs.length].id }
                else if (tx === "t") win.bigView = win.bigView === "title" ? "desktop" : "title"
                else if (tx === "z") win.bigZoom = !win.bigZoom
                else if (tx === "f") win.toggleFav(lightbox.th)
                else return
                e.accepted = true
            }
        }
        // top: name, version, position
        RowLayout {
            id: lbTop
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top
            anchors.margins: 16
            spacing: 12
            Image {
                visible: !!(lightbox.th && lightbox.th.icon)
                source: lightbox.th && lightbox.th.icon ? "file://" + lightbox.th.icon : ""
                sourceSize.width: 32; sourceSize.height: 32
                Layout.preferredWidth: 32; Layout.preferredHeight: 32
            }
            Label { text: lightbox.th ? lightbox.th.name : ""; color: "white"; font.pixelSize: 24; font.bold: true }
            Label { text: lightbox.v ? lightbox.v.label : ""; color: "white"; opacity: 0.65; font.pixelSize: 16 }
            Label { text: lightbox.th && win.isFav(lightbox.th) ? "♥" : ""; color: win.heart; font.pixelSize: 20 }
            Item { Layout.fillWidth: true }
            Label {
                text: lightbox.th ? (win.visibleIdx.indexOf(win.sel) + 1) + " / " + win.visibleIdx.length : ""
                color: "white"; opacity: 0.6
            }
            Button { text: "✕"; flat: true; palette.buttonText: "white"; onClicked: win.bigOpen = false; ToolTip.visible: hovered; ToolTip.text: "Close (Esc)" }
        }
        // the picture: fitted, or at its own size and draggable when zoomed
        Flickable {
            id: lbFlick
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: lbTop.bottom; anchors.bottom: lbBottom.top
            anchors.margins: 16
            clip: true
            contentWidth: win.bigZoom ? Math.max(width, lbImg.implicitWidth) : width
            contentHeight: win.bigZoom ? Math.max(height, lbImg.implicitHeight) : height
            boundsBehavior: Flickable.StopAtBounds
            interactive: win.bigZoom
            Image {
                id: lbImg
                width: lbFlick.contentWidth; height: lbFlick.contentHeight
                source: lightbox.src ? "file://" + lightbox.src : ""
                fillMode: win.bigZoom ? Image.Pad : Image.PreserveAspectFit
                asynchronous: true; smooth: true; mipmap: true
                MouseArea { anchors.fill: parent; onDoubleClicked: win.bigZoom = !win.bigZoom; onClicked: (m) => m.accepted = true }
            }
            BusyIndicator { anchors.centerIn: parent; running: lbImg.status === Image.Loading; visible: running }
        }
        // left / right
        RoundButton {
            anchors.left: parent.left; anchors.leftMargin: 24; anchors.verticalCenter: lbFlick.verticalCenter
            text: "‹"; font.pixelSize: 30; width: 52; height: 52
            visible: win.visibleIdx.length > 1
            onClicked: win.step(-1)
            ToolTip.visible: hovered; ToolTip.text: "Previous theme (←)"
        }
        RoundButton {
            anchors.right: parent.right; anchors.rightMargin: 24; anchors.verticalCenter: lbFlick.verticalCenter
            text: "›"; font.pixelSize: 30; width: 52; height: 52
            visible: win.visibleIdx.length > 1
            onClicked: win.step(1)
            ToolTip.visible: hovered; ToolTip.text: "Next theme (→)"
        }
        // bottom: what to look at, which version, and apply
        RowLayout {
            id: lbBottom
            anchors.left: parent.left; anchors.right: parent.right; anchors.bottom: parent.bottom
            anchors.margins: 16
            spacing: 8
            Button { text: "Desktop"; checkable: true; checked: win.bigView === "desktop"; onClicked: win.bigView = "desktop" }
            Button {
                text: "Title bar close-up"; checkable: true; checked: win.bigView === "title"
                enabled: !!(lightbox.v && lightbox.v.card)
                onClicked: win.bigView = "title"
                ToolTip.visible: hovered; ToolTip.text: "The window title bar and buttons at full size (T)"
            }
            Button { text: win.bigZoom ? "Fit to window" : "Actual size"; onClicked: win.bigZoom = !win.bigZoom; ToolTip.visible: hovered; ToolTip.text: "Z, or double-click the picture" }
            Item { Layout.preferredWidth: 16 }
            Repeater {
                model: lightbox.th ? lightbox.th.variants : []
                Button {
                    required property var modelData
                    text: modelData.label; checkable: true
                    checked: win.selVariant === modelData.id
                    onClicked: win.selVariant = modelData.id
                }
            }
            Item { Layout.fillWidth: true }
            Label { text: "←/→ browse · V version · F favourite"; color: "white"; opacity: 0.5 }
            Button {
                text: win.isFav(lightbox.th) ? "♥" : "♡"
                palette.buttonText: win.isFav(lightbox.th) ? win.heart : pal.buttonText
                onClicked: win.toggleFav(lightbox.th)
            }
            Button {
                text: "Apply"; icon.name: "dialog-ok-apply"; highlighted: true
                enabled: win.busyText === "" && lightbox.th !== null
                onClicked: { win.bigOpen = false; win.apply() }
            }
        }
    }

    // a filter chip: a word, or a colour swatch, with how many themes it would show
    component Chip: Rectangle {
        id: chipR
        property string text
        property bool on: false
        property bool isSwatch: false
        property color swatch: "transparent"
        property int count: 0
        signal toggled()
        SystemPalette { id: cp; colorGroup: SystemPalette.Active }
        implicitWidth: isSwatch ? 30 : chipLab.implicitWidth + 22
        implicitHeight: isSwatch ? 30 : 28
        radius: height / 2
        opacity: count === 0 && !on ? 0.4 : 1
        color: isSwatch ? "transparent" : (on ? cp.highlight : Qt.rgba(cp.windowText.r, cp.windowText.g, cp.windowText.b, chipHover.hovered ? 0.12 : 0.06))
        border.width: isSwatch ? (on ? 3 : 0) : 1
        border.color: on ? cp.highlight : Qt.rgba(cp.windowText.r, cp.windowText.g, cp.windowText.b, 0.18)
        Label {
            id: chipLab
            visible: !chipR.isSwatch
            anchors.centerIn: parent
            text: chipR.text + "  " + chipR.count
            color: chipR.on ? cp.highlightedText : cp.windowText
            font.pixelSize: 12
        }
        Rectangle {
            visible: chipR.isSwatch
            anchors.centerIn: parent
            width: chipR.on ? 20 : 24; height: width; radius: width / 2
            color: chipR.swatch
            border.width: 1; border.color: Qt.rgba(cp.windowText.r, cp.windowText.g, cp.windowText.b, 0.35)
            scale: chipHover.hovered ? 1.1 : 1
            Behavior on scale { NumberAnimation { duration: 90 } }
        }
        HoverHandler { id: chipHover; cursorShape: Qt.PointingHandCursor }
        TapHandler { onTapped: chipR.toggled() }
        ToolTip.visible: chipHover.hovered && chipR.isSwatch
        ToolTip.text: chipR.text + " · " + chipR.count + " themes"
        ToolTip.delay: 300
    }

    // ---------------------------------------------------------------- busy veil
    Rectangle {
        anchors.fill: parent
        visible: win.busyText !== ""
        color: Qt.rgba(0, 0, 0, 0.45)
        MouseArea { anchors.fill: parent; hoverEnabled: true }   // swallow clicks while it works
        ColumnLayout {
            anchors.centerIn: parent
            spacing: 14
            BusyIndicator { Layout.alignment: Qt.AlignHCenter; running: parent.visible }
            Label { Layout.alignment: Qt.AlignHCenter; text: win.busyText; color: "white"; font.pixelSize: 18; font.bold: true }
            Label { Layout.alignment: Qt.AlignHCenter; text: "Plasma may blink for a moment while the bars are swapped."; color: "white"; opacity: 0.8 }
        }
    }
}
