var SPEC = {
 "panels": [
  {
   "loc": "top",
   "h": 34,
   "widgets": [
    [
     "org.kde.plasma.kickoff",
     {}
    ],
    [
     "org.kde.plasma.appmenu",
     {}
    ],
    [
     "org.kde.plasma.pager",
     {}
    ],
    [
     "org.kde.plasma.panelspacer",
     {}
    ],
    [
     "org.kde.plasma.digitalclock",
     {
      "Appearance": {
       "showDate": true,
       "dateDisplayFormat": 1,
       "dateFormat": "custom",
       "customDateFormat": "MMM d",
       "autoFontAndSize": false,
       "fontFamily": "Cantarell",
       "fontWeight": 700,
       "fontStyleName": "",
       "fontSize": 11,
       "boldText": true,
       "italicText": false
      }
     }
    ],
    [
     "org.kde.plasma.panelspacer",
     {}
    ],
    [
     "systemmonitor.cpu",
     {}
    ],
    [
     "systemmonitor.memory",
     {}
    ],
    [
     "systemmonitor.net",
     {}
    ],
    [
     "org.kde.plasma.systemtray",
     {}
    ]
   ]
  },
  {
   "loc": "bottom",
   "h": 58,
   "length": "fit",
   "align": "center",
   "widgets": [
    [
     "org.kde.plasma.icontasks",
     {
      "General": {
       "fill": false
      }
     }
    ]
   ],
   "floating": true,
   "hiding": "autohide"
  }
 ]
};

// Theme layout, run once by install.sh. Your old panels were saved first and come back on uninstall.
var launchers = "";
panels().forEach(function (p) {
  p.widgets().forEach(function (w) {
    if (w.type === "org.kde.plasma.taskmanager" || w.type === "org.kde.plasma.icontasks") {
      w.currentConfigGroup = ["General"];
      var l = w.readConfig("launchers", "");
      if (l && l.length && !launchers) { launchers = l; }
    }
  });
});
var known = null;
try { known = {}; knownWidgetTypes.forEach(function (t) { known[t] = true; }); } catch (e) { known = null; }
function has(id) { return known === null || known[id] === true; }
panels().forEach(function (p) { p.remove(); });
SPEC.panels.forEach(function (s) {
  var p = new Panel;
  p.location = s.loc;
  p.height = s.h;
  try { p.floating = !!s.floating; } catch (e) {}
  if (s.length) { try { p.lengthMode = s.length; } catch (e) {} }
  if (s.align) { try { p.alignment = s.align; } catch (e) {} }
  if (s.hiding) { try { p.hiding = s.hiding; } catch (e) {} }
  s.widgets.forEach(function (spec) {
    var id = spec[0], cfg = spec[1];
    if (!has(id)) { return; }
    var w = p.addWidget(id);
    if (!w) { return; }
    for (var g in cfg) {
      w.currentConfigGroup = g.split("/");
      for (var k in cfg[g]) { w.writeConfig(k, cfg[g][k]); }
    }
    if (launchers && (id === "org.kde.plasma.taskmanager" || id === "org.kde.plasma.icontasks")) {
      w.currentConfigGroup = ["General"]; w.writeConfig("launchers", launchers);
    }
  });
});
