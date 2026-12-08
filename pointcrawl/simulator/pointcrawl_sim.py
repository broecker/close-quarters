"""Point-crawl Dungeons v0.63: simulate the solo tables.

One dungeon = setup, then an explorer who always heads for the nearest unexplored
exit in the open area (skipping exits in closed areas, which only loop back),
until the heart is found; then walks back out by the shortest known route.
Plays the current rules only, as the player aid states them (../player-aid.md;
../pointcrawl.md walks through it).
"""
import random, collections, statistics as st
from collections import deque

EXITS = {'linear': [0,1,1,1,1,2], 'branching': [0,1,1,2,2,3], 'looping': [1,1,2,2,2,3]}
LEADS = {  # index = min(roll,7)-1 ; rolls 1-3 share row
    'linear':    ['N','N','N','N','N','B','L'],
    'branching': ['N','N','N','N','L','B','L'],
    'looping':   ['N','N','N','L','L','L','L'],
}
CONN_LEN = {2:1,3:1,4:2,5:1,6:1,7:1,8:1,9:1,10:1,11:2,12:2}

def d6(): return random.randint(1,6)

# Contents by d6 + danger (+1 in crypt/temple). Returns (monsters, trap, treasure, feature, safe)
def contents(total):
    if total <= 3:  return dict(mon=0, trap=0, tre=0, feat=0, safe=1)
    if total == 4:  return dict(mon=0, trap=0, tre=0, feat=0, safe=0)
    if total == 5:  return dict(mon=0, trap=0, tre=1, feat=0, safe=0)   # hidden stash
    if total == 6:  return dict(mon=0, trap=0, tre=0, feat=1, safe=0)
    if total == 7:  return dict(mon=0, trap=1, tre=0, feat=0, safe=0)
    if total == 8:  return dict(mon=1, trap=0, tre=0, feat=0, safe=0)
    if total == 9:  return dict(mon=0, trap=0, tre=2, feat=0, safe=0)
    if total == 10: return dict(mon=1, trap=0, tre=1, feat=0, safe=0)
    if total == 11: return dict(mon=1, trap=0, tre=1, feat=1, safe=0)
    return dict(mon=1, trap=1, tre=1, feat=0, safe=0)

class Room:
    __slots__ = ('id','area','danger','stubs','kind','c','first_in_area','closing','secret')
    def __init__(s, i, area, danger):
        s.id=i; s.area=area; s.danger=danger; s.stubs=0; s.kind='room'; s.c=None
        s.first_in_area=False; s.closing=False; s.secret=0

def run(size=None, shape=None, policy='normal', seed=None, keep=False):
    """policy: 'normal' (never careful), 'careful' (always), 'smart' (careful at danger 4+)."""
    if seed is not None: random.seed(seed)
    if size is None: size = ['small','small','medium','medium','large','large'][d6()-1]
    nareas = {'small':1,'medium':2,'large':3}[size]
    if shape is None: shape = random.choice(['linear','branching','looping'])
    themes = random.sample(range(6), nareas)          # 2 = crypt, 5 = temple
    holder = []
    for a in range(nareas):
        r = d6(); holder.append((r >= 5) if a == 0 else (r >= 3))

    rooms = []; adj = collections.defaultdict(list)   # adj[u] = [(v, turns, oneway_from)]
    emeta = {}
    def link(u, v, turns, oneway=None, kind=None, secret=False):
        adj[u].append((v, turns, oneway)); adj[v].append((u, turns, oneway))
        emeta[(u, v)] = dict(kind=kind, secret=secret, oneway=oneway)

    stats = collections.Counter()
    key_found = False; heart = None
    area = 0; area_count = [0]*nareas; area_closed = [False]*nareas

    def new_room(from_room, via_wayon=False):
        nonlocal key_found, heart, area
        i = len(rooms)
        dng = 1
        r = Room(i, area, dng); rooms.append(r)
        area_count[area] += 1
        n = area_count[area]
        r.first_in_area = (n == 1 and area > 0)
        deepest = area == nareas-1
        # closing die (white)
        cd = d6()
        if (area > 0 or nareas == 1) and not key_found and cd == 1 and i > 0:
            key_found = True; stats['key_natural'] += 1; stats['key_room'] = i+1
        closes = cd + n >= 11
        if closes and deepest and not key_found:
            key_found = True; stats['key_forced'] += 1; stats['key_room'] = i+1; closes = False
        # room die (red): contents. Danger = closing total + the area's modifier, kept to 1-5
        rd = d6()
        if from_room is not None:
            dng = max(1, min(5, cd + n - 6 + area + (1 if deepest else 0)))
        r.danger = dng
        bonus = 1 if themes[area] in (2,5) else 0
        if i == 0:
            r.kind = 'entrance'; r.c = dict(mon=0,trap=0,tre=0,feat=int(d6()<=2),safe=0)
        elif closes and deepest:
            r.kind = 'heart'; r.danger = 6; heart = r
            r.c = dict(mon=1,trap=0,tre=1,feat=0,safe=0)
        elif closes and holder[area]:
            r.kind = 'lair'; r.c = dict(mon=1,trap=0,tre=1,feat=0,safe=0)
        elif r.first_in_area and holder[area]:
            r.kind = 'guard'; r.c = dict(mon=1,trap=0,tre=0,feat=0,safe=0)
        else:
            r.c = contents(rd + r.danger + bonus)
        r.closing = closes
        # exits
        if r.kind == 'heart': ex = 0
        elif r.kind == 'lair': ex = 0
        else: ex = random.choice(EXITS[shape]) + (1 if i == 0 else 0)
        ex = min(ex, 4 - (0 if i == 0 else 1))
        r.stubs = ex
        if closes:
            area_closed[area] = True
        return r

    # stubs bookkeeping: unexplored exits per room
    entrance = new_room(None)
    open_stubs = lambda a: sum(x.stubs for x in rooms if x.area == a)
    wayon = {}   # room id -> True if it holds an unused way on

    cur = 0; turns = 0; enc = 0; traps_hit = 0; traps_noticed = 0; dry = 0
    visited_order = [0]

    def wander_check(dng):
        return d6() <= (2 if dng >= 5 else 1)

    careful_now = [False]
    def spend(n, dng):
        nonlocal turns, enc
        for _ in range(n):
            turns += 1
            if turns % 2 == 0 and wander_check(dng):   # a check every second turn
                if careful_now[0] and d6() <= 2: stats['avoided'] += 1   # careful: slip away on 1-2
                else: enc += 1

    def trap_event(careful):
        nonlocal traps_hit, traps_noticed
        thr = 4 if careful else 2
        if d6() <= thr: traps_noticed += 1
        else: traps_hit += 1

    def path_to(target_pred):
        # BFS by turns (Dijkstra small) over known links from cur
        dist = {cur: 0}; prev = {}
        pq = [(0, cur)]
        import heapq
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]: continue
            if target_pred(u) and u != -1:
                path = []; x = u
                while x != cur: path.append(x); x = prev[x]
                return d, path[::-1]
            for v, t, ow in adj[u]:
                if ow is not None and ow != u: continue
                nd = d + t
                if v not in dist or nd < dist[v]:
                    dist[v] = nd; prev[v] = u; heapq.heappush(pq, (nd, v))
        return None, None

    safety = 0
    while heart is None and safety < 500:
        safety += 1
        a = area
        # stuck in an open area: search here for a secret exit (1-5 on d6 while stuck)
        def search_stuck():
            nonlocal dry
            dry += 1
            while True:
                stats['searches'] += 1
                spend(1, rooms[cur].danger)
                if d6() <= 5: break
            rooms[cur].stubs += 1; rooms[cur].secret += 1
            if d6() <= (2 if rooms[cur].danger >= 4 else 1):
                stats['secret_trapped'] += 1; trap_event(False)
        if open_stubs(a) == 0 and not area_closed[a]:
            search_stuck()
        # target: a room in the open area with a stub, or a way on if area closed
        if area_closed[a]:
            pred = lambda u: wayon.get(u, False)
        else:
            pred = lambda u: rooms[u].area == a and rooms[u].stubs > 0
        d, path = path_to(pred)
        if path is None:
            if area_closed[a]:
                raise RuntimeError('way on unreachable')
            stats['stranded'] += 1
            search_stuck()
            d, path = 0, []
        # walk there (known links)
        for v in path:
            for (w, t, ow) in adj[cur]:
                if w == v: tt = t; break
            spend(tt, rooms[cur].danger); cur = v
        careful = (policy == 'careful') or (policy == 'smart' and rooms[cur].danger >= 4)
        careful_now[0] = careful
        if area_closed[a]:
            # take the way on
            wayon[cur] = False
            area += 1
            frm = rooms[cur]
            r = new_room(frm, via_wayon=True)
            link(cur, r.id, 2, kind='wayon')
            spend(2 * (2 if careful else 1), frm.danger)
            cur = r.id; visited_order.append(cur)
            if r.c['trap']: trap_event(careful)
            if r.closing and r.kind != 'heart': wayon[r.id] = True
            continue
        # take an unexplored exit from cur
        here = rooms[cur]
        here.stubs -= 1
        was_secret = False
        if here.secret > 0:
            here.secret -= 1; was_secret = True
        c1, c2 = d6(), d6(); total = c1 + c2
        tlen = CONN_LEN[total]
        crowded = open_stubs(a) + 1 >= 3
        if open_stubs(a) == 0:
            res = 'N'
        else:
            roll = d6() + (2 if crowded else 0)
            res = LEADS[shape][min(roll, 7) - 1] if roll >= 4 else 'N'
        if res == 'B':
            stats['blocked'] += 1
            continue
        if res == 'L':
            stats['loops'] += 1
            cands = [x for x in rooms if x.area == a and x.id != cur and x.stubs > 0]
            if cands and open_stubs(a) >= 2:
                tgt = cands[-1]; tgt.stubs -= 1
            else:
                others = [x for x in rooms if x.area == a and x.id != cur and all(w != x.id for w,_,_ in adj[cur])]
                if not others:
                    res = 'N'
                else:
                    tgt = others[0]
            if res == 'L':
                ow = cur if d6() == 1 else None
                link(cur, tgt.id, tlen, ow, kind=total, secret=was_secret)
                spend(tlen * (2 if careful else 1), here.danger)
                cur = tgt.id
                continue
        r = new_room(here)
        link(cur, r.id, tlen, cur if total == 2 else None, kind=total, secret=was_secret)
        if was_secret and r.c is not None and not r.c['tre']: r.c['tre'] = 1
        spend(tlen * (2 if careful else 1), here.danger)
        cur = r.id; visited_order.append(cur)
        if r.c['trap']: trap_event(careful)
        if r.c['tre'] == 2: trap_event(True)   # trapped treasure: taken carefully (known)
        if r.closing and r.kind != 'heart': wayon[r.id] = True
    # walk back out
    d, path = path_to(lambda u: u == 0)
    back = d if d is not None else 0
    for v in path or []:
        for (w, t, ow) in adj[cur]:
            if w == v: tt = t; break
        spend(tt, rooms[cur].danger); cur = v

    res = dict(size=size, shape=shape, rooms=len(rooms), turns=turns, back=back, enc=enc,
               traps_hit=traps_hit, traps_noticed=traps_noticed,
               mon=sum(r.c['mon'] for r in rooms), trap=sum(r.c['trap'] or r.c['tre']==2 for r in rooms),
               tre_minor=sum(1 for r in rooms if r.c['tre'] and r.danger <= 3 and r.kind not in ('lair','heart')),
               tre_major=sum(1 for r in rooms if r.c['tre'] and (r.danger >= 4 or r.kind in ('lair','heart'))),
               safe=sum(r.c['safe'] for r in rooms), feat=sum(r.c['feat'] for r in rooms),
               loops=stats['loops'], blocked=stats['blocked'], dry=dry,
               key_forced=stats['key_forced'], stranded=stats['stranded'], searches=stats['searches'], avoided=stats['avoided'], secret_trapped=stats['secret_trapped'],
               dangers=[r.danger for r in rooms], kinds=[r.kind for r in rooms], quiet=[int(not r.c['mon'] and not r.c['trap'] and r.c['tre']!=2) for r in rooms],
               tre_any=sum(1 for r in rooms if r.c['tre']))
    if keep:
        res['rooms_obj'] = rooms; res['adj'] = adj; res['themes'] = themes; res['holder'] = holder
        res['emeta'] = emeta; res['key_room'] = stats['key_room']; res['nareas'] = nareas
    return res


# ---------------------------------------------------------------------------
# Quest clock and flight

QUEST_CLOCK = {'small':  {'linear': 2, 'branching': 3, 'looping': 3},
               'medium': {'linear': 4, 'branching': 5, 'looping': 6},
               'large':  {'linear': 6, 'branching': 7, 'looping': 9}}
CLIMB = 3   # turns to climb back up a chute or one-way drop


def beats_quest_clock(r):
    """True if the explorer reaches the heart before the last box is marked.
    One box per new torch (6 turns each); the first torch is lit at the start."""
    turns_in = r['turns'] - r['back']
    return (turns_in - 1) // 6 < QUEST_CLOCK[r['size']][r['shape']]


def _shortest(adj, blocked, s, t, climb=None):
    import heapq
    dist = {s: 0}; prev = {}; pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == t:
            path = []; x = t
            while x != s: path.append(x); x = prev[x]
            return d, path[::-1]
        if d > dist[u]: continue
        for v, w, ow in adj[u]:
            if (min(u, v), max(u, v)) in blocked: continue
            if ow is not None and ow != u:
                if climb is None: continue
                w = climb
            nd = d + w
            if v not in dist or nd < dist[v]:
                dist[v] = nd; prev[v] = u; heapq.heappush(pq, (nd, v))
    return None, None


def flee(r, rng=random):
    """Flight from the heart to the entrance (r must come from run(keep=True)).
    Collapse on 1-2 per connection (detour if one is no more than 2 turns longer,
    else dig through for 1 turn); pursuit: a wandering check on 1 every turn, and an
    encounter costs a turn. Returns (escape clock, turns taken)."""
    adj = r['adj']; heart = [x.id for x in r['rooms_obj'] if x.kind == 'heart'][0]
    route, _ = _shortest(adj, set(), heart, 0, climb=CLIMB)
    clock = route + route // 2 + 1
    cur = heart; turns = 0; blocked = set()
    while cur != 0:
        d, path = _shortest(adj, blocked, cur, 0, climb=CLIMB)
        if path is None:            # everything blocked: dig through the last block
            blocked.pop(); turns += 1; continue
        v = path[0]
        w = min((CLIMB if (ow is not None and ow != cur) else ww) for (vv, ww, ow) in adj[cur] if vv == v)
        if rng.randint(1, 6) <= 2:  # the way ahead has fallen in
            edge = (min(cur, v), max(cur, v))
            alt_d, alt = _shortest(adj, blocked | {edge}, cur, 0, climb=CLIMB)
            if alt is not None and alt_d <= d + 2:
                blocked.add(edge); continue
            turns += 1
        for _ in range(w):
            turns += 1
            if rng.randint(1, 6) == 1: turns += 1
        cur = v
    return clock, turns


# ---------------------------------------------------------------------------
# Command line

SIZES = ['small', 'medium', 'large']
SHAPES = ['linear', 'branching', 'looping']


def report_dungeons(n):
    print(f'{n} dungeons per size and shape: averages (min-max rooms)')
    print(f"{'':17} {'rooms':>13} {'turns in+out':>13} {'torches':>7} {'wander':>6} {'monst':>5} {'traps':>5} {'treasure':>8} {'safe':>4} {'quest clock':>11}")
    for size in SIZES:
        for shape in SHAPES:
            R = [run(size=size, shape=shape) for _ in range(n)]
            m = lambda k: st.mean(r[k] for r in R)
            rooms = [r['rooms'] for r in R]
            torches = st.mean(-(-r['turns'] // 6) for r in R)
            clock = 100 * sum(beats_quest_clock(r) for r in R) / n
            print(f"{size:6} {shape:10} {m('rooms'):5.1f} ({min(rooms)}-{max(rooms)}) {m('turns') - m('back'):6.1f}+{m('back'):5.1f}"
                  f" {torches:7.1f} {m('enc'):6.1f} {m('mon'):5.1f} {m('trap'):5.1f} {m('tre_minor'):4.1f}/{m('tre_major'):3.1f} {m('safe'):4.1f} {clock:10.0f}%")
    print('\ntreasure is minor/major; quest clock = how often a straight-for-the-heart delver beats it')


def report_danger(n):
    lv = collections.defaultdict(collections.Counter)
    for _ in range(n):
        r = run(keep=True)
        for x in r['rooms_obj']:
            if x.kind != 'room': continue
            c = x.c; lv[x.danger]['n'] += 1
            lv[x.danger]['mon'] += c['mon']
            lv[x.danger]['trap'] += int(bool(c['trap']) or c['tre'] == 2)
            lv[x.danger]['tre'] += int(bool(c['tre']))
            lv[x.danger]['quiet'] += int(not c['mon'] and not c['trap'] and c['tre'] != 2)
    tot = sum(lv[d]['n'] for d in lv)
    print(f'ordinary rooms by danger, {n} random dungeons')
    for d in sorted(lv):
        c = lv[d]; k = c['n']
        print(f"danger {d}: {100 * k / tot:4.1f}% of rooms | monsters {100 * c['mon'] / k:3.0f}%  traps {100 * c['trap'] / k:3.0f}%"
              f"  treasure {100 * c['tre'] / k:3.0f}%  quiet {100 * c['quiet'] / k:3.0f}%")


def report_careful(n):
    print(f'moving carefully, medium branching, {n} dungeons each')
    for pol in ['normal', 'smart', 'careful']:
        R = [run(size='medium', shape='branching', policy=pol) for _ in range(n)]
        m = lambda k: st.mean(r[k] for r in R)
        print(f"{pol:8} (smart = careful at danger 4+): turns {m('turns'):5.1f}  wandering {m('enc'):4.2f}"
              f"  traps sprung {m('traps_hit'):4.2f}  noticed {m('traps_noticed'):4.2f}")


def report_flight(n):
    print(f'flight from the heart, {n} dungeons per size and shape')
    for size in SIZES:
        for shape in SHAPES:
            res = [flee(run(size=size, shape=shape, keep=True)) for _ in range(n)]
            made = 100 * sum(t <= c for c, t in res) / n
            print(f"{size:6} {shape:10} escape clock {st.mean(c for c, _ in res):4.1f}  turns {st.mean(t for _, t in res):4.1f}  out in time {made:3.0f}%")


def report_one(seed):
    r = run(seed=seed, keep=True)
    print(f"seed {seed}: {r['size']} {r['shape']}, {r['rooms']} rooms, {r['turns']} turns ({r['back']} to walk out), key in room {r['key_room']}")
    for x in r['rooms_obj']:
        c = x.c
        what = [k for k in ('mon', 'trap', 'tre', 'feat', 'safe') if c[k]]
        links = sorted(v + 1 for v, _, _ in r['adj'][x.id])
        print(f"  room {x.id + 1:2}  area {x.area + 1}  danger {x.danger}  {x.kind:8} {','.join(what) or 'empty':18} -> {links}")


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description='Simulate Point-crawl Dungeons v0.63 (../player-aid.md).')
    ap.add_argument('--dungeons', type=int, metavar='N', help='size, turns, contents and quest clock per size and shape')
    ap.add_argument('--danger', type=int, metavar='N', help='what rooms hold at each danger level')
    ap.add_argument('--careful', type=int, metavar='N', help='normal vs careful movement')
    ap.add_argument('--flight', type=int, metavar='N', help='escape clock success per size and shape')
    ap.add_argument('--one', type=int, metavar='SEED', help='list the rooms of one dungeon')
    ap.add_argument('--seed', type=int, default=2026)
    a = ap.parse_args()
    if not any(v is not None for k, v in vars(a).items() if k != 'seed'):
        ap.print_help()
    random.seed(a.seed)
    if a.one is not None: report_one(a.one)
    if a.dungeons: report_dungeons(a.dungeons)
    if a.danger: report_danger(a.danger)
    if a.careful: report_careful(a.careful)
    if a.flight: report_flight(a.flight)
