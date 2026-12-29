"""Small helpers shared by the later film themes, on top of kconsole."""
from kconsole import *

def cells(n, bx0, bw, step=24, inset=1, need=0):
    """(piece, x0, x1, bases) for a title-band piece: the start of every step-px cell, anchored so the pattern runs on
    unbroken across topleft / top / topright; cells that would cross the drawable run's ends are dropped (need = how much
    of the cell must fit, default all of it)"""
    nn, mx, x0, x1 = span(n, bx0, bw, inset)
    if nn not in ('topleft', 'top', 'topright'): return nn, x0, x1, []
    origin = bx0 + bw if nn == 'topleft' else bx0
    k0 = int((x0 - origin) // step) * step + origin
    need = need or step
    return nn, x0, x1, [b for b in range(int(k0), int(x1) + step, step) if b >= x0 and b + need <= x1]

def std_band(P, active):
    return P['band'] if active else mix(P['band'], P['win'], 0.5)

def top_rule(cols, inset=6):
    """panel_ex: rules along the top of the bar, cols = [(rgb, height, opacity), ...] stacked from y+1"""
    def f(P, n, x, y, w_, h_):
        if n not in ('top', 'topleft', 'topright'): return []
        i0 = inset if n == 'topleft' else 0; i1 = inset if n == 'topright' else 0
        out, yy = [], y + 1
        for c, h, op in cols:
            c = P[c] if isinstance(c, str) else c
            out.append(rect(x + i0, yy, w_ - i0 - i1, h, hexp(c, op))); yy += h
        return out
    return f

def focus_task(fill, mark, r=4, pad=6, alpha=0.16, mh=3, mr=1):
    def f(P, name, side):
        if name != 'focus': return None
        fc = P[fill] if isinstance(fill, str) else fill
        mc = P[mark] if isinstance(mark, str) else mark
        return dict(borders=task_borders(side, pad, pad), r=r, fill=hexp(fc, alpha), extra=pill_extra(side, hexp(mc), mh, mr))
    return f
