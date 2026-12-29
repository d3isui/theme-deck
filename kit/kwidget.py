"""Scaffold a desktop widget around one presentational component (contents/ui/<Comp>.qml, written by hand).
The scaffold reads the shared probe every 2 s (fast) and every 10 min (slow) and passes d / info / theme colours."""
import json, os

MAIN = '''import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasma5support as Plasma5Support
import org.kde.kirigami as Kirigami
import "../code/parse.js" as P

PlasmoidItem {
    id: root

    readonly property string probe: Qt.resolvedUrl("../code/hud.sh").toString().replace(/^file:\\/\\//, "")
    readonly property string cmdFast: "sh '" + probe + "' fast"
    readonly property string cmdSlow: "sh '" + probe + "' slow"

    property var last: null
    property double lastT: 0
    property var d: ({})
    property var info: ({})

    Plasmoid.backgroundHints: PlasmaCore.Types.DefaultBackground | PlasmaCore.Types.ConfigurableBackground
    preferredRepresentation: Plasmoid.formFactor === PlasmaCore.Types.Planar ? fullRepresentation : compactRepresentation
    toolTipMainText: "%(name)s"
    toolTipSubText: "CPU " + P.pct(d.cpu) + "%%  ·  MEM " + P.pct(d.mem) + "%%  ·  up " + P.uptime(d.uptime)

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
                root.d = P.derive(root.last, cur, now - root.lastT)
                root.last = cur
                root.lastT = now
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
            text: "CPU " + P.pct(root.d.cpu) + "%%"
            color: Kirigami.Theme.textColor
        }
    }

    fullRepresentation: Item {
        Layout.minimumWidth: %(minw)d
        Layout.preferredWidth: body.implicitWidth
        Layout.minimumHeight: body.implicitHeight
        Layout.preferredHeight: body.implicitHeight

        %(comp)s {
            id: body
            width: parent.width
            d: root.d
            info: root.info
            text: Kirigami.Theme.textColor
            muted: Kirigami.Theme.disabledTextColor
            accent: Kirigami.Theme.highlightColor
            link: Kirigami.Theme.linkColor
            neutral: Kirigami.Theme.neutralTextColor
            negative: Kirigami.Theme.negativeTextColor
            positive: Kirigami.Theme.positiveTextColor
        }
    }
}
'''

def scaffold(theme_dir, wid, name, desc, comp, minw=300, icon='utilities-system-monitor'):
    d = os.path.join(theme_dir, 'widgets', wid)
    os.makedirs(os.path.join(d, 'contents', 'ui'), exist_ok=True)
    os.makedirs(os.path.join(d, 'contents', 'code'), exist_ok=True)
    json.dump({"KPackageStructure": "Plasma/Applet",
               "KPlugin": {"Authors": [{"Name": name}], "Category": "System Information", "Description": desc, "Icon": icon,
                           "Id": wid, "License": "CC-BY-SA-4.0", "Name": name, "Version": "1.0"},
               "X-Plasma-API-Minimum-Version": "6.0"}, open(os.path.join(d, 'metadata.json'), 'w'), indent=2)
    open(os.path.join(d, 'contents', 'ui', 'main.qml'), 'w').write(MAIN % dict(name=name, comp=comp, minw=minw))
    return d

# Every component declares these so the scaffold can bind them.
PROPS = '''    property var d: ({})
    property var info: ({})
    property color text: "#202020"
    property color muted: "#808080"
    property color accent: "#3070d0"
    property color link: "#3070d0"
    property color neutral: "#c08020"
    property color negative: "#c03030"
    property color positive: "#309040"
'''
