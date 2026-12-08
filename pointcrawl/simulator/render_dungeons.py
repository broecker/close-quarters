"""Draw Point-crawl Dungeons v0.63 maps from the simulator, with danger in each room.

Needs networkx and matplotlib (pip install networkx matplotlib). From this folder:

    python3 render_dungeons.py                 # small_dungeons.png, medium_dungeons.png
    python3 render_dungeons.py --seed 7        # a different batch
"""
import argparse, random, math, networkx as nx, matplotlib
import pointcrawl_sim as dsim
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

CMAP = LinearSegmentedColormap.from_list('d', ['#fff7d6', '#f6c453', '#e8833a', '#c8442a', '#7a1a12'])
INK = '#1a2130'; WATER = '#2d6db3'
THEMES = ['Keep cellars', 'Caverns', 'Crypt', 'Cistern', 'Mine', 'Temple']
NAMES = [
    ['Guardroom','Wine cellar','Collapsed armoury','Barracks','Cold kitchen','Well room','Dungeon cells','Interrogation room','Storeroom','Chapel undercroft',"Steward's vault","Smugglers' landing"],
    ['Dripping grotto','Bat roost','Mushroom forest','Underground stream','Crystal pocket','Bone-strewn den','Sinkhole','Echoing gallery','Mudflat','Glow-worm cave','Narrow fissure','Stalagmite field'],
    ['Ossuary','Burial niches','Embalming room',"Mourners' hall",'Sealed tomb','Reliquary','Bone chapel','Sarcophagus hall','Charnel pit',"Priest's cell",'Hall of masks','Statue gallery'],
    ['Cistern basin','Pump room','Sluice gate','Drowned gallery','Overflow channel','Aqueduct arch','Filter beds','Valve chamber','Silted reservoir','Maintenance walkway','Drain grate','Inspection shaft'],
    ['Ore-cart junction','Collapsed shaft',"Miners' bunks",'Smelter','Timbered gallery','Lift cage','Powder store',"Foreman's office",'Flooded sump','Rich vein','Tool cache','Deep adit'],
    ['Nave','Offering shrine','Vestry','Choir loft','Font room','Scriptorium','Cloister','Altar of the black sun','Bell chamber',"Penitents' cells",'Treasury',"Oracle's pit"],
]
FACTIONS = {
    'goblins': ['Split-Ear tribe','Rat-Tooth tribe','Mudlick clan','Ninefinger tribe'],
    'bandits': ['Red Hand gang','Salt Knives','Lantern Men','Crowmoor Cutthroats'],
    'orcs': ['Broken Tusk','Iron Jaw','Bleeding Eye','Ash Dogs'],
    'undead': ['Hollow Court','Unquiet Choir','Pale Procession','Grey Watch'],
}
WAYON = ['stairs down','stairs down','long tunnel','rope bridge','flooded passage','ladder shaft']
CONN_NAME = {2:'chute',3:'rope bridge',4:'crawlway',5:'stuck door',6:'door',7:'passage',8:'passage',9:'door',10:'stair',11:'winding corridor',12:'flooded'}

def make(size, shape, seed):
    r = dsim.run(size=size, shape=shape, keep=True, seed=seed)
    rng = random.Random(seed * 7 + 1)
    # names per area
    names = {}
    for a in range(r['nareas']):
        pool = NAMES[r['themes'][a]][:]; rng.shuffle(pool)
        for x in [x for x in r['rooms_obj'] if x.area == a]:
            names[x.id] = pool.pop() if pool else 'Chamber'
    facs = list(FACTIONS); rng.shuffle(facs)
    holders = []
    for a in range(r['nareas']):
        if r['holder'][a]:
            t = facs.pop(); holders.append((t, rng.choice(FACTIONS[t])))
        else:
            holders.append(None)
    r['names'] = names; r['holders'] = holders; r['seed'] = seed
    r['wayon_type'] = {k: rng.choice(WAYON) for k, v in r['emeta'].items() if v['kind'] == 'wayon'}
    return r

def tick(ax, p, q, frac, half, n=1, gap=0.018, color=INK, lw=1.3):
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L; px, py = -uy, ux
    mx, my = x0 + dx * frac, y0 + dy * frac
    for i in range(n):
        o = (i - (n - 1) / 2) * gap
        cx, cy = mx + ux * o, my + uy * o
        ax.plot([cx - px * half, cx + px * half], [cy - py * half, cy + py * half], color=color, lw=lw, zorder=2, solid_capstyle='butt')

def layout(G, rooms, seed):
    rng = random.Random(seed)
    n = len(rooms)
    dep = nx.single_source_shortest_path_length(G, 0)
    order = sorted(G.nodes, key=lambda i: dep.get(i, 0))
    th = {0: 0.0}
    for i in order:
        if i == 0: continue
        par = [v for v in G.neighbors(i) if dep.get(v, 0) == dep[i] - 1]
        th[i] = th[par[0]] + (rng.random() - .5) * 1.6 if par else rng.random() * 6.28
    P = {i: [math.cos(th[i]) * dep.get(i, 0) + rng.random() * .2, math.sin(th[i]) * dep.get(i, 0) + rng.random() * .2] for i in G.nodes}
    area = {x.id: x.area for x in rooms}
    T = 1.2
    for it in range(800):
        D = {i: [0.0, 0.0] for i in G.nodes}
        nodes = list(G.nodes)
        for a in range(len(nodes)):
            for b in range(a + 1, len(nodes)):
                i, j = nodes[a], nodes[b]
                dx, dy = P[i][0] - P[j][0], P[i][1] - P[j][1]; d2 = dx * dx + dy * dy + .01
                if d2 > 9: continue
                f = (1 if area[i] == area[j] else 1.4) / d2
                D[i][0] += dx * f; D[i][1] += dy * f; D[j][0] -= dx * f; D[j][1] -= dy * f
        for (u, v) in G.edges:
            dx, dy = P[u][0] - P[v][0], P[u][1] - P[v][1]; f = math.hypot(dx, dy) + .01
            D[u][0] -= dx * f; D[u][1] -= dy * f; D[v][0] += dx * f; D[v][1] += dy * f
        gx = sum(p[0] for p in P.values()) / n; gy = sum(p[1] for p in P.values()) / n
        for i in G.nodes:
            D[i][0] += (gx - P[i][0]) * .05; D[i][1] += (gy - P[i][1]) * .05
            m = math.hypot(*D[i]) or 1; s_ = min(m, T) / m
            P[i][0] += D[i][0] * s_; P[i][1] += D[i][1] * s_
        T = max(.01, T * .993)
    # keep rooms apart
    for _ in range(60):
        for a in range(len(nodes)):
            for b in range(a + 1, len(nodes)):
                i, j = nodes[a], nodes[b]
                dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]; d = math.hypot(dx, dy) or .01
                if d < .8:
                    q = (.8 - d) / 2 / d
                    P[i][0] -= dx * q; P[i][1] -= dy * q; P[j][0] += dx * q; P[j][1] += dy * q
    # entrance at top-left
    cx = sum(p[0] for p in P.values()) / n; cy = sum(p[1] for p in P.values()) / n
    if P[0][0] > cx: 
        for p in P.values(): p[0] = 2 * cx - p[0]
    if P[0][1] < cy:
        for p in P.values(): p[1] = 2 * cy - p[1]
    return {i: (p[0], p[1]) for i, p in P.items()}

def draw(ax, r, title):
    rooms = r['rooms_obj']; meta = r['emeta']
    G = nx.Graph(); G.add_nodes_from(x.id for x in rooms); G.add_edges_from(meta.keys())
    pos = layout(G, rooms, r['seed'])
    R = 0.22
    for (u, v), m in meta.items():
        p, q = pos[u], pos[v]
        k = m['kind']
        if m['secret']:
            ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=1.2, ls=(0, (1, 2.2)), zorder=1)
            ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 'S', fontsize=8, fontweight='bold', ha='center', va='center',
                    color=INK, bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none'), zorder=3)
            continue
        if k == 'wayon':
            ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=3.2, zorder=1)
            tick(ax, p, q, 0.5, R * 0.55, n=4, gap=R * 0.32, lw=1.4)
            lab = r['wayon_type'][(u, v)]
            ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + R * 0.9, lab, fontsize=7, ha='center', va='bottom', style='italic',
                    color=INK, bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.85), zorder=3)
            continue
        hearts = [x.id for x in rooms if x.kind == 'heart']
        if hearts and hearts[0] in (u, v) and m['kind'] != 'wayon':
            ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=1.6, zorder=1)
            tick(ax, p, q, 0.5, R * 0.55, n=1, lw=1.6)
            mx_, my_ = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            ax.add_patch(plt.Rectangle((mx_ - R * .22, my_ - R * .22), R * .44, R * .44, fc=INK, ec=INK, zorder=3))
            continue
        style = '-'; col = INK; lw = 1.4
        if k in (4, 11): style = (0, (5, 3))
        if k == 12: style = (0, (5, 3)); col = WATER
        if k == 3:
            dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1; o = R * 0.18
            for s_ in (-1, 1):
                ax.plot([p[0] - dy / L * o * s_, q[0] - dy / L * o * s_], [p[1] + dx / L * o * s_, q[1] + dx / L * o * s_], color=INK, lw=1, zorder=1)
        else:
            ax.plot([p[0], q[0]], [p[1], q[1]], color=col, lw=lw, ls=style, zorder=1)
        if k in (5, 6, 9): tick(ax, p, q, 0.5, R * 0.45, n=2 if k == 5 else 1, gap=R * 0.25)
        if k == 10: tick(ax, p, q, 0.5, R * 0.4, n=3, gap=R * 0.25, lw=1.1)
        if m['oneway'] is not None:
            a, b = (p, q) if m['oneway'] == u else (q, p)
            ax.annotate('', xy=(a[0] + (b[0] - a[0]) * 0.62, a[1] + (b[1] - a[1]) * 0.62),
                        xytext=(a[0] + (b[0] - a[0]) * 0.45, a[1] + (b[1] - a[1]) * 0.45),
                        arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3, mutation_scale=13), zorder=3)
    # unexplored stubs
    for x in rooms:
        if x.stubs <= 0: continue
        nb = list(G.neighbors(x.id)); cx, cy = pos[x.id]
        if nb:
            ax_ = sum(pos[n][0] - cx for n in nb); ay_ = sum(pos[n][1] - cy for n in nb)
            base = math.atan2(-ay_, -ax_)
        else:
            base = 0
        for j in range(x.stubs):
            ang = base + (j - (x.stubs - 1) / 2) * 0.7
            ex, ey = cx + math.cos(ang) * R * 2.3, cy + math.sin(ang) * R * 2.3
            ax.plot([cx, ex], [cy, ey], color='#8a94a6', lw=1.2, ls=(0, (2, 2)), zorder=1)
            ax.text(cx + math.cos(ang) * R * 2.8, cy + math.sin(ang) * R * 2.8, '?', fontsize=9, fontweight='bold',
                    color='#c22f1b', ha='center', va='center', zorder=3)
    for x in rooms:
        px, py = pos[x.id]
        col = CMAP((x.danger - 1) / 5)
        lw = 1.3; ec = INK
        if x.kind in ('lair', 'guard'): lw = 2.8
        if x.kind == 'heart': lw = 3.2; ec = '#7a1a12'
        if x.kind == 'entrance':
            ax.add_patch(plt.Circle((px, py), R * 1.3, fill=False, ec=INK, lw=1.2, zorder=3))
        ax.add_patch(plt.Circle((px, py), R, fc=col, ec=ec, lw=lw, zorder=4))
        ax.text(px, py, str(x.danger), ha='center', va='center', fontsize=9.5, fontweight='bold',
                color='white' if x.danger >= 4 else INK, zorder=5)
        c = x.c; tags = []
        if x.kind == 'entrance': tags.append('entrance')
        elif x.kind == 'heart': tags.append('HEART')
        elif x.kind == 'lair': tags.append('LAIR')
        elif x.kind == 'guard': tags.append('GUARD')
        if x.kind == 'room':
            if c['safe']: tags.append('safe')
            if c['mon']: tags.append('M')
            if c['trap'] or c['tre'] == 2: tags.append('T')
            if c['tre']: tags.append('$')
            if c['feat']: tags.append('F')
        if r['key_room'] == x.id + 1: tags.append('KEY')
        ax.text(px, py - R * 1.35, r['names'][x.id], ha='center', va='top', fontsize=6.6, color=INK, zorder=5,
                bbox=dict(boxstyle='round,pad=0.05', fc='white', ec='none', alpha=0.75))
        if tags:
            ax.text(px, py - R * 2.45, ' '.join(tags), ha='center', va='top', fontsize=6.8, fontweight='bold',
                    color='#c22f1b' if ('M' in tags or 'LAIR' in tags or 'HEART' in tags or 'GUARD' in tags) else INK, zorder=5)
    ax.set_aspect('equal'); ax.axis('off'); ax.margins(0.12)
    sub = []
    for a in range(r['nareas']):
        h = r['holders'][a]
        sub.append(f"Area {a+1}: {THEMES[r['themes'][a]]}, " + (f"the {h[1]} ({h[0]})" if h else 'beasts'))
    ax.set_title(title + '\n' + '\n'.join(sub), fontsize=9.5, loc='left', color=INK, linespacing=1.4)

from matplotlib.legend_handler import HandlerBase

class Sym:
    def __init__(self, label, ticks=0, double=False, lw=1.4, ls='-', color=INK, square=False, arrow=False, spacing=4.0, tlw=1.3):
        self.label = label; self.ticks = ticks; self.double = double; self.lw = lw; self.ls = ls
        self.color = color; self.square = square; self.arrow = arrow; self.spacing = spacing; self.tlw = tlw
    def get_label(self): return self.label

class SymHandler(HandlerBase):
    def create_artists(self, legend, o, x0, y0, w, h, fontsize, trans):
        from matplotlib.lines import Line2D as L
        from matplotlib.patches import Rectangle, FancyArrowPatch
        arts = []; cy = y0 + h / 2
        if o.double:
            for dy in (-2.2, 2.2):
                arts.append(L([x0, x0 + w], [cy + dy, cy + dy], color=o.color, lw=1.0, transform=trans))
        else:
            arts.append(L([x0, x0 + w], [cy, cy], color=o.color, lw=o.lw, ls=o.ls, transform=trans))
        mx = x0 + w / 2
        for i in range(o.ticks):
            tx = mx + (i - (o.ticks - 1) / 2) * o.spacing
            arts.append(L([tx, tx], [cy - 5, cy + 5], color=o.color, lw=o.tlw, transform=trans))
        if o.square:
            arts.append(Rectangle((mx - 3, cy - 3), 6, 6, fc=o.color, ec=o.color, transform=trans))
        if o.arrow:
            arts.append(FancyArrowPatch((mx - 6, cy), (mx + 6, cy), arrowstyle='-|>', mutation_scale=11, color=o.color, lw=1.2, transform=trans))
        return arts

def legend(fig):
    items = [
        Sym('passage'),
        Sym('door', ticks=1),
        Sym('stuck door', ticks=2),
        Sym('short stair', ticks=3, tlw=1.1),
        Sym('rope bridge', double=True),
        Sym('crawlway / long corridor (2 turns)', ls=(0, (5, 3))),
        Sym('flooded passage (2 turns)', ls=(0, (5, 3)), color=WATER),
        Sym('chute: one-way drop', arrow=True),
        Sym('secret exit (S)', ls=(0, (1, 2.2)), lw=1.2),
        Sym('way on to the next area (2 turns)', lw=3.2, ticks=4, spacing=3.5),
        Sym('iron-bound locked door to the heart', ticks=1, square=True, lw=1.6),
        Sym('unexplored exit (?)', ls=(0, (2, 2)), color='#8a94a6', lw=1.2),
    ]
    fig.legend(handles=items, handler_map={Sym: SymHandler()}, loc='lower center', ncol=6, fontsize=9.5, frameon=False,
               bbox_to_anchor=(0.5, 0.0), handlelength=3.2, columnspacing=2.2)
    sm = plt.cm.ScalarMappable(cmap=CMAP, norm=plt.Normalize(0.5, 6.5)); sm.set_array([])
    cax = fig.add_axes([0.3, 0.095, 0.4, 0.012])
    cb = fig.colorbar(sm, cax=cax, orientation='horizontal', ticks=[1, 2, 3, 4, 5, 6])
    cb.set_label('Danger (the number in each room)  ·  M monsters   T trap   $ treasure   F feature   safe: a place to rest', fontsize=9.5)
    cb.ax.tick_params(labelsize=8)

def sheet(specs, fname, cols, rows, figsize, heading, top=0.86):
    fig, axes = plt.subplots(rows, cols, figsize=figsize)
    axes = axes.flatten() if hasattr(axes, 'flatten') else [axes]
    for ax, (size, shape, seed, label) in zip(axes, specs):
        r = make(size, shape, seed)
        draw(ax, r, f"{label}  ·  {size}, {shape}, {r['rooms']} rooms")
    fig.suptitle(heading, fontsize=15, x=0.01, y=0.985, ha='left', fontweight='bold', color=INK)
    legend(fig)
    fig.subplots_adjust(left=0.01, right=0.99, top=top, bottom=0.16, wspace=0.05, hspace=0.3)
    fig.savefig(fname, dpi=120, facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--seed', type=int, default=1, help='first seed of the batch')
    ap.add_argument('--out', default='.', help='folder for the PNGs')
    a = ap.parse_args()
    import os
    shapes = ['linear', 'branching', 'looping']
    small = [('small', shapes[i % 3], a.seed + i, f'Small {i + 1}') for i in range(6)]
    medium = [('medium', shapes[i % 3], a.seed + 100 + i, f'Medium {i + 1}') for i in range(4)]
    sheet(small, os.path.join(a.out, 'small_dungeons.png'), 3, 2, (21, 15), 'Point-crawl Dungeons v0.63: six small dungeons')
    sheet(medium, os.path.join(a.out, 'medium_dungeons.png'), 2, 2, (24, 22), 'Point-crawl Dungeons v0.63: four medium dungeons', top=0.92)
