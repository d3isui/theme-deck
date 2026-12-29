.pragma library

// Parse "key=value" lines from hud.sh into an object; per-core lines go to .cores
function parse(text) {
    var o = { cores: [] };
    var lines = String(text || "").split("\n");
    for (var i = 0; i < lines.length; i++) {
        var ln = lines[i];
        var eq = ln.indexOf("=");
        if (eq < 1) continue;
        var k = ln.slice(0, eq).trim();
        var v = ln.slice(eq + 1).trim();
        var m = /^core(\d+)$/.exec(k);
        if (m) {
            var p = v.split(/\s+/);
            o.cores[parseInt(m[1], 10)] = [Number(p[0]), Number(p[1])];
        } else {
            o[k] = v;
        }
    }
    return o;
}

function pair(s) {
    if (!s) return null;
    var p = String(s).split(/\s+/);
    if (p.length < 2) return null;
    return [Number(p[0]), Number(p[1])];
}

function busy(prev, cur) {
    if (!prev || !cur) return NaN;
    var dt = cur[0] - prev[0], di = cur[1] - prev[1];
    if (dt <= 0) return NaN;
    return Math.max(0, Math.min(100, 100 * (1 - di / dt)));
}

// prev/cur are parse() results; dtMs = time between samples
function derive(prev, cur, dtMs) {
    var r = {};
    r.cpu = busy(prev && pair(prev.cpu), pair(cur.cpu));
    r.cores = [];
    for (var i = 0; i < cur.cores.length; i++) {
        r.cores.push(busy(prev && prev.cores[i], cur.cores[i]));
    }
    var mt = Number(cur.mem_total) * 1024, ma = Number(cur.mem_avail) * 1024;
    r.memTotal = mt; r.memUsed = mt - ma; r.mem = mt > 0 ? 100 * (mt - ma) / mt : NaN;
    var st = Number(cur.swap_total) * 1024, sf = Number(cur.swap_free) * 1024;
    r.swapTotal = st; r.swapUsed = st - sf;
    var n1 = prev && pair(prev.net), n2 = pair(cur.net);
    if (n1 && n2 && dtMs > 0) {
        r.rx = Math.max(0, (n2[0] - n1[0]) * 1000 / dtMs);
        r.tx = Math.max(0, (n2[1] - n1[1]) * 1000 / dtMs);
    } else { r.rx = NaN; r.tx = NaN; }
    var dk = pair(cur.disk);
    r.diskUsed = dk ? dk[0] : NaN; r.diskTotal = dk ? dk[1] : NaN;
    r.disk = dk && dk[1] > 0 ? 100 * dk[0] / dk[1] : NaN;
    r.cpuTemp = cur.cpu_temp ? Number(cur.cpu_temp) / 1000 : NaN;
    r.gpu = cur.gpu_busy !== undefined ? Number(cur.gpu_busy) : NaN;
    r.gpuTemp = cur.gpu_temp ? Number(cur.gpu_temp) / 1000 : NaN;
    var gv = pair(cur.gpu_vram);
    r.vramUsed = gv ? gv[0] : NaN; r.vramTotal = gv ? gv[1] : NaN;
    r.load = cur.load || "";
    r.procs = cur.procs ? String(cur.procs).split("/")[1] : "";
    r.uptime = Number(cur.uptime);
    return r;
}

function bytes(n, digits) {
    if (!isFinite(n)) return "--";
    var u = ["B", "K", "M", "G", "T"], i = 0;
    while (n >= 1024 && i < u.length - 1) { n /= 1024; i++; }
    return n.toFixed(i === 0 ? 0 : (digits === undefined ? 1 : digits)) + u[i];
}

function rate(n) { return isFinite(n) ? bytes(n, 1) + "/s" : "--"; }

function pct(n) { return isFinite(n) ? (n < 10 ? "0" : "") + Math.round(n) : "--"; }

function temp(n) { return isFinite(n) ? Math.round(n) + "°C" : "--"; }

function uptime(s) {
    if (!isFinite(s)) return "--";
    var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60);
    return (d > 0 ? d + "d " : "") + (h < 10 ? "0" : "") + h + "h " + (m < 10 ? "0" : "") + m + "m";
}

// "Intel(R) Core(TM) i7-12700K CPU @ 3.60GHz" -> "Core i7-12700K"
function tidyCpu(s) {
    return String(s || "").replace(/\((R|TM|tm|r)\)/g, "").replace(/\bCPU\b/, "")
        .replace(/@.*$/, "").replace(/\s+\d+-Core Processor/i, "").replace(/\s+/g, " ").trim();
}

// GPU: shown only when the probe finds one (amdgpu through sysfs, NVIDIA through nvidia-smi)
function hasGpu(d) { return !!d && (isFinite(d.gpu) || (isFinite(d.vramTotal) && d.vramTotal > 0)); }
function vram(d) { return d && isFinite(d.vramUsed) && isFinite(d.vramTotal) && d.vramTotal > 0 ? bytes(d.vramUsed) + " / " + bytes(d.vramTotal) : "--"; }
function vramPct(d) { return d && isFinite(d.vramUsed) && d.vramTotal > 0 ? 100 * d.vramUsed / d.vramTotal : NaN; }
