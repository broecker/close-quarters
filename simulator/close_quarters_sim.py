#!/usr/bin/env python3
"""
Close Quarters combat simulator.

Runs thousands of fights under the Close Quarters rules (see ../rules.md) to check
balance. **Always pass `--v06` for the current rules** (the 2d6 core, v0.6). Without a
preset the simulator falls back to its oldest baseline (the original d20 roll-under rules), and
`--v04b --overflow` gives the d20 v0.4 rules; both are kept only for comparison.

Usage (current rules):
    python3 close_quarters_sim.py --v06 --log --enemy ogres --count 1 --party fighter --fights 1
    python3 close_quarters_sim.py --v06 --levels 1000 --fighter-only   # level-spread matrix
    python3 close_quarters_sim.py --v06 --bestiary 1000                # bestiary fight table
    python3 close_quarters_sim.py --v06 --budget 400                   # solo encounter budget
    python3 close_quarters_sim.py --v06 --bestiary 1000 --bestiary-host fad   # ... for a 4AD party (or kal)
    python3 close_quarters_sim.py --v06 --wager-study 2000             # Wager variants
    python3 close_quarters_sim.py --v06 --fad 2000 --fad-level 1       # Four Against Darkness connector
    python3 close_quarters_sim.py --v06 --kal 2000 --kal-hp max        # Kal-Arath connector
    python3 close_quarters_sim.py --v06 --levels 800 --cast light      # spell timing (any/light/heavy/late/none)

How rolls work: with --v06, every check goes through Fight.roll2d6 (2d6 + bonus against 7,
doubles critical). The d20 roll-under (classify_d20, and the d20 branches of Fight.check and
Fight.check2) only runs for the old presets. Variables named `tn` hold the d20 target number
in those presets and the 2d6 bonus under --v06.

Monsters (--enemy): wolves, orcs (+ captain), ogres, goblins, bandits, bear, grizzly, boars,
rats, bats, spiders, scorpions, skeletons, archers (skeleton archers), ghouls, wraith,
owlbear, harpies, guards (+ captain).

PC policies (--policy):
  random  Random acts, options, targets, Footing spending and coin flips.
  simple  Strikes every round, spends Footing greedily, Recovers at 0 Footing.
  smart   Uses terrain, flanks, picks targets, times Recover and Presses for kills.
  --smart-off terrain,target,footing,retreat,timing,coin  disables parts of 'smart'.
"""
import argparse
import random
import statistics
from dataclasses import dataclass, field

CF, FAIL, COST, SUCC, CRIT = range(5)
NAMES = ["crit-fail", "failure", "at a cost", "success", "CRITICAL"]
BX_MOD = {3: -3, 4: -2, 5: -2, 6: -1, 7: -1, 8: -1, 9: 0, 10: 0, 11: 0, 12: 0,
          13: 1, 14: 1, 15: 1, 16: 2, 17: 2, 18: 3}


def classify_d20(roll, tn):
    """The old d20 roll-under (v0.4 and earlier): exactly the TN is a critical, under it a
    success, up to 3 over it a success at a cost. Not used by --v06, which rolls 2d6
    (Fight.roll2d6)."""
    if roll == tn:
        return CRIT
    if roll < tn:
        return SUCC
    if roll <= tn + 3:
        return COST
    return FAIL


HALF_UP = [True]


def half(x):
    """Halve a d20-scale number for the 2d6 core (Armour, Threat, snags)."""
    return -(-x // 2) if HALF_UP[0] else x // 2


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


@dataclass
class Weapon:
    name: str
    die: int
    wclass: str
    dtype: str


@dataclass
class PC:
    name: str
    cls: str
    STR: int
    DEX: int
    CON: int
    hp: int
    weapon: Weapon
    armour: int
    armour_kind: str
    policy: str = "smart"
    spell: str = ""        # "sleep" / "mm" / ""
    spell_queue: list = field(default_factory=list)
    level: int = 1
    atk_bonus: int = 0     # Four Against Darkness connector: class bonus to attack TNs
    def_bonus: int = 0     # ... and to defense TNs
    fad_level: int = 0     # 4AD level (1-5); 0 = not a 4AD character
    fad_life: int = 0      # the host game's life/HP: Wounds = half of it, rounded up
    footing_base: int = 0  # connector override for max Footing before modifiers
    no_armour_footing: bool = False  # connector: skip the light/no-armour Footing bonus
    native: dict = field(default_factory=dict)  # 2d6 core: connector bonuses {atk, def, death, dex}
    max_hp: int = 0
    dice: int = 2
    footing: int = 0
    max_footing: int = 0
    debt: int = 0        # debt owed (0 = not In Debt; >1 only with --wager stack)
    forced: int = 0
    forced_skulls: int = 0
    max_debt: int = 0
    prone: bool = False
    bleeding: bool = False
    disarmed: bool = False
    resisted_since_dawn: bool = False
    death_snags: int = 0
    guts_timer: int = 0
    out: str = ""          # "", "dying", "dead", "escaped"
    position: str = ""
    flank_target: object = None
    focus: object = None   # simple policy: sticks to one enemy
    # per round
    struck: bool = False
    attacked: bool = False
    hurt: bool = False
    harmed: bool = False   # took any harm this round, even if Footing soaked it
    setup_pending: bool = False
    withdraw: bool = False
    cleave: int = 0
    guard_c: int = 0
    press_c: int = 0
    plan_press: int = 0
    plan_bind: bool = False
    # stats
    flips: int = 0
    injuries: list = field(default_factory=list)
    death_rolls: int = 0
    recovers: int = 0
    spells_lost: int = 0

    def setup(self, solo, light_bonus=True):
        self.max_hp = self.hp
        tier = 3 if self.level <= 3 else 4 if self.level <= 6 else 5 if self.level <= 9 else 6
        if self.fad_level:
            tier = 3 + (self.fad_level - 1) // 2
        if self.footing_base:
            tier = self.footing_base
        self.max_footing = tier + (1 if solo else 0)
        if self.armour_kind == "plate":
            self.max_footing -= 1
        if light_bonus and self.armour_kind in ("none", "light") and not self.no_armour_footing:
            self.max_footing += 1
        dex_adj = -1 if self.DEX <= 8 else 1 if self.DEX >= 13 else 0
        self.footing = max(0, self.max_footing + dex_adj)

    @property
    def standing(self):
        return not self.out


@dataclass
class Unit:
    name: str
    hp: int
    hd: int = 1
    max_hp: int = 0
    gpool: int = 0
    alive: bool = True
    bleeding: bool = False
    revived: bool = False

    def __post_init__(self):
        self.max_hp = self.hp


@dataclass
class Group:
    kind: str
    name: str
    units: list
    threat: int
    armour: int
    guard: int
    dmg: int
    dtype: str
    dice: int = 1
    fled: bool = False
    faded: bool = False
    prone: bool = False
    unaware: bool = False
    temp_guard: int = 0
    half_checked: bool = False
    hit: bool = False
    footwork: str = ""
    harm: int = 1
    exposed: bool = False
    larger: bool = False
    block: dict = field(default_factory=dict)   # generic monsters: act -> primitive tuple
    morale_score: int = 8
    smart_enemy: bool = False
    special: frozenset = frozenset()

    @property
    def alive_units(self):
        return [u for u in self.units if u.alive]

    @property
    def active(self):
        return bool(self.alive_units) and not self.fled


class Fight:
    def __init__(self, pcs, groups, rng, opts, log=False):
        self.pcs, self.groups, self.rng, self.o = pcs, groups, rng, opts
        self.solo = len(pcs) == 1
        self.log_on = log
        self.round = 0
        self.start_figures = sum(len(g.units) for g in groups)
        self.morale_checked = set()
        self.hold_the_line = False
        self.terrain = self.roll_terrain()
        if getattr(opts, "cast", "any") == "none":
            for pc in self.pcs:
                pc.spell, pc.spell_queue = "", []
        self.reinforcements = []                  # rounds at which called guards arrive
        self.calls_left = getattr(opts, "reinforce_calls", 2)
        self.aid_dice = []
        self.intent = None
        self._edice = None
        self._plans = None
        if getattr(opts, "gw", False):
            for g in groups:
                for u in g.units:
                    u.gpool = g.guard
                    w = (2 * u.hd - 1 if self.o.big_monsters else u.hd) + (1 if g.kind == "captain" else 0)
                    u.hp = u.max_hp = max(1, w + self.o.mon_wounds)
                    if getattr(u, "fixed_wounds", 0):
                        u.hp = u.max_hp = u.fixed_wounds
        self.cur_act = 0
        self.off = set(getattr(opts, "smart_off", "") .split(",")) if getattr(opts, "smart_off", "") else set()

    # ---------- helpers ----------
    def log(self, msg):
        if self.log_on:
            print(msg)

    def d(self, n):
        return self.rng.randint(1, n)

    def fmode(self, pc):
        if pc.policy == "random":
            return "random"
        if pc.policy == "simple":
            return "naive"
        for item in self.off:
            if item.startswith("fix_"):
                return item
        if "footingnone" in self.off:
            return "none"
        if "footing" in self.off:
            return "naive"
        return "smart"

    def smart(self, pc, feature):
        return pc.policy == "smart" and feature not in self.off

    def roll_terrain(self):
        t = self.o.terrain
        if t == "random":
            r = self.d(6)
            if r <= 2:
                return set()
            if r <= 4:
                return {self.rng.choice(["high", "wall"])}
            return {"high", "wall"}
        return {"none": set(), "wall": {"wall"}, "high": {"high"}, "both": {"high", "wall"}}[t]

    def roll2d6(self, tn, step):
        """The 2d6 core (the current rules, --v06): roll 2d6 + bonus.
        Double 6 = critical, double 1 = critical failure, 7+ success, exactly 6 at a cost
        (--d6-target and --d6-cost move these). Advantage: 3d6 keep the best two;
        disadvantage: keep the worst two. With --dice 2d6, `tn` is the bonus itself; the old
        --dice 2d6conv experiment converts a d20 TN instead.
        Returns (result, text, margin) with the margin scaled to the d20 code paths:
        a success's margin // 3 = +1 harm per point over 7 (--d6-margin);
        a failure's (margin - 4) // 3 = +1 harm per 2 points under 5."""
        step = clamp(step, -1, 1)
        if self.o.dice == "2d6":
            bonus = tn                       # the 2d6 core: the caller already worked out the bonus
        else:                                # "2d6conv": convert a d20 TN
            q, odd = divmod(tn - self.o.d6_base, 2)
            bonus = q + (1 if odd and self.rng.random() < 0.5 else 0)
        dice = [self.d(6) for _ in range(2 if step == 0 else 3)]
        keep = sorted(dice)[-2:] if step > 0 else sorted(dice)[:2]
        total = sum(keep) + bonus
        if keep == [6, 6]:
            res = CRIT
        elif keep == [1, 1]:
            res = CF
        elif total >= self.o.d6_target:
            res = SUCC
        elif total >= self.o.d6_target - self.o.d6_cost:
            res = COST
        else:
            res = FAIL
        if res in (CRIT, SUCC):
            margin = 3 * max(0, (total - self.o.d6_target) // self.o.d6_margin)
        elif res == COST:
            margin = 1
        else:
            margin = 4 + 3 * max(0, (self.o.d6_target - 2 - total) // 2)
        txt = f"2d6{'+' if step > 0 else '-' if step < 0 else ''}={','.join(map(str, dice))}{bonus:+d}"
        return res, txt, margin

    def check(self, tn, step):
        """Roll a check: 2d6 + bonus under --v06 (`tn` is then the bonus), else the old d20 roll-under."""
        if self.o.dice in ("2d6", "2d6conv"):
            res, txt, _ = self.roll2d6(tn, step)
            return res, txt
        step = clamp(step, -1, 1)
        if step == 0:
            r = self.d(20)
            return classify_d20(r, tn), f"d20={r}"
        a, b = self.d(20), self.d(20)
        ra, rb = classify_d20(a, tn), classify_d20(b, tn)
        return (max(ra, rb) if step > 0 else min(ra, rb)), f"{'adv' if step > 0 else 'dis'} {a},{b}"

    @property
    def native(self):
        return self.o.dice == "2d6"

    def nb(self, pc, key):
        """2d6 core: a PC's bonus for attack / defense / death / dex rolls."""
        if key in pc.native:
            return pc.native[key]
        score = {"atk": pc.STR, "def": max(pc.STR, pc.DEX), "death": pc.CON, "dex": pc.DEX}[key]
        if self.o.d6_mod == "bx":
            return BX_MOD[clamp(score, 3, 18)]
        return (score - 10) // 2

    def lvl2(self, pc):
        if not self.o.level_tn or pc.native:
            return 0
        step = {"fighter": self.o.d6_lvl, "cleric": self.o.d6_lvl + 1, "thief": self.o.d6_lvl + 1,
                "magic-user": self.o.d6_lvl + 2}[pc.cls]
        return (pc.level - 1) // step

    def lvl_tn(self, pc):
        if not self.o.level_tn:
            return 0
        step = {"fighter": 2, "cleric": 3, "thief": 3, "magic-user": 4}[pc.cls]
        return (pc.level - 1) // step

    @staticmethod
    def total_f(pc):
        return pc.footing + pc.guard_c + pc.press_c

    def lose_f(self, pc, n=1):
        """Lose Footing: held first, then committed Guard."""
        for _ in range(n):
            if pc.footing > 0:
                pc.footing -= 1
            elif pc.guard_c > 0:
                pc.guard_c -= 1
            elif pc.press_c > 0:
                pc.press_c -= 1

    def check2(self, tn, step):
        """Like check(), but also returns the margin (see roll2d6 for the 2d6 scale;
        on the old d20 core, TN-roll on a success and roll-TN on a miss)."""
        if self.o.dice in ("2d6", "2d6conv"):
            return self.roll2d6(tn, step)
        step = clamp(step, -1, 1)
        dice = [self.d(20)] if step == 0 else [self.d(20), self.d(20)]
        scored = [(classify_d20(r, tn), r) for r in dice]
        if step > 0:
            res, roll = max(scored, key=lambda x: (x[0], -x[1] if x[0] == SUCC else 0))
        elif step < 0:
            res, roll = min(scored, key=lambda x: (x[0], -x[1] if x[0] == SUCC else 0))
        else:
            res, roll = scored[0]
        txt = ("d20=" if step == 0 else ("adv " if step > 0 else "dis ")) + ",".join(map(str, dice))
        return res, txt, (tn - roll if roll <= tn else roll - tn)

    def coin(self, pc, res, voluntary):
        pc.flips += 1
        crest = self.rng.random() < 0.5
        new = clamp(res + (1 if crest else -1), CF, CRIT)
        self.log(f"      {pc.name} Wager ({'voluntary' if voluntary else 'DEBT COMES DUE'}): "
                 f"{'CREST' if crest else 'SKULL'} -> {NAMES[new]}")
        if voluntary:
            pc.debt = pc.debt + 1 if self.o.wager == "stack" else 1
            pc.max_debt = max(pc.max_debt, pc.debt)
        else:
            pc.forced += 1
            pc.forced_skulls += not crest
            pc.debt = max(0, pc.debt - 1)
        return new, crest and new == CRIT

    def may_flip(self, pc):
        """May this PC flip the Wager voluntarily right now?"""
        if self.o.wager == "lock":
            return not pc.debt
        if self.o.wager == "stack" and self.o.debt_cap and pc.policy != "random":
            return pc.debt < self.o.debt_cap
        return True

    def enemies(self):
        return [g for g in self.groups if g.active and not g.faded]

    def any_enemy(self):
        return any(g.active for g in self.groups)

    def standing_pcs(self):
        return [p for p in self.pcs if p.standing]

    def lose_position(self, pc, why):
        if pc.position:
            self.log(f"      {pc.name} loses position ({pc.position}): {why}")
            pc.position = ""

    def knock_prone(self, pc):
        pc.prone, pc.footing, pc.guard_c, pc.press_c = True, 0, 0, 0
        self.lose_position(pc, "knocked prone")

    # ---------- guard & wounds ----------
    WHARM = {"light": 1, "standard": 2, "heavy": 3}

    def harm_pc(self, pc, harm, why):
        """Footing soaks harm first; the rest becomes Wounds."""
        soak = min(self.total_f(pc), harm)
        if harm > 0:
            pc.harmed = True
        self.lose_f(pc, soak)
        rest = harm - soak
        self.log(f"      {pc.name} harm {harm} ({why}): Footing soaks {soak}, wounds {rest}")
        if rest:
            self.hurt_pc(pc, rest, why)
        return rest

    # ---------- PC damage & death ----------
    def hurt_pc(self, pc, dmg, why):
        was_zero = pc.hp == 0
        pc.hp = max(0, pc.hp - dmg)
        if dmg > 0:
            pc.hurt = True
        self.log(f"      {pc.name} takes {dmg} ({why}) -> HP {pc.hp}")
        if pc.hp == 0 and dmg > 0:
            if self.o.down_rule:
                self.go_down(pc)
            else:
                self.resist_death(pc, "hit at 0 HP" if was_zero else "dropped to 0 HP")

    def go_down(self, pc):
        """Out of Wounds: you're Down. The death roll decides how badly."""
        if pc.out:
            return
        pc.death_rolls += 1
        tn = self.nb(pc, "death") - half(pc.death_snags) if self.native else pc.CON - pc.death_snags
        res, txt = self.check(tn, -1 if pc.resisted_since_dawn else 0)
        if res == FAIL:
            if pc.debt:
                res, _ = self.coin(pc, res, False)
            elif self.may_flip(pc) and (pc.policy != "random" or self.rng.random() < 0.5):
                res, _ = self.coin(pc, res, True)
        pc.resisted_since_dawn = True
        if res == CRIT:
            pc.hp, pc.footing, pc.guard_c, pc.press_c = 1, 0, 0, 0
            pc.bleeding = False
            self.log(f"      {pc.name} is DOWN... and gets back up! (Heroic effort, 1 Wound)")
        elif res == SUCC:
            pc.out = "stable"
            self.log(f"      {pc.name} is DOWN: unconscious but stable")
        elif res == COST:
            pc.out = "dying"
            self.log(f"      {pc.name} is DOWN: dying (Wager at dawn)")
        else:
            pc.out = "dead"
            self.log(f"      {pc.name} is DOWN: DEAD")

    def resist_death(self, pc, why):
        if pc.out:
            return
        pc.death_rolls += 1
        tn = self.nb(pc, "death") - half(pc.death_snags) if self.native else pc.CON - pc.death_snags
        res, txt = self.check(tn, -1 if pc.resisted_since_dawn else 0)
        self.log(f"      {pc.name} RESIST DEATH ({why}): TN {tn}, {txt} -> {NAMES[res]}")
        if res == FAIL:
            if pc.debt:
                res, _ = self.coin(pc, res, False)
            elif self.may_flip(pc) and (pc.policy != "random" or self.rng.random() < 0.5):
                res, _ = self.coin(pc, res, True)
        pc.resisted_since_dawn = True
        if res == CRIT:
            pc.dice = min(2, pc.dice + 1)
        elif res in (SUCC, COST):
            if pc.dice == 2:
                pc.dice = 1
            if res == COST:
                pc.death_snags = 2
        elif res == FAIL:
            pc.out = "dying"
            self.log(f"      {pc.name} is DYING")
        else:
            pc.out = "dead"
            self.log(f"      {pc.name} is DEAD")

    def pc_injury(self, pc, die, dtype):
        row = self.d(die)
        pc.injuries.append((dtype, row))
        if dtype == "piercing":
            table = {1: (2, None), 2: (2, "stuck"), 3: (1, "death"), 4: (1 + self.d(6), "bleed"),
                     5: (2, "disarm"), 6: (1, "death")}
        elif dtype == "bludgeoning":
            table = {1: (1, "footing2"), 2: (2, None), 3: (1, "death"), 4: (1, "death"),
                     5: (1, "death"), 6: (1, "prone")}
        else:
            table = {1: (1, "bleed"), 2: (1, "death"), 3: (1, "death"), 4: (1, "guts"),
                     5: (1 + self.d(6), "limb"), 6: (1 + self.d(6), None)}
        dmg, eff = table[row]
        if self.o.gw:
            dmg = 0
        self.log(f"      {pc.name} INJURY d{die}={row} ({dtype}) +{dmg} {eff or ''}")
        if eff == "stuck":
            pc.footing = max(0, pc.footing - 2)
        if eff == "bleed":
            pc.bleeding = True
        if eff == "disarm":
            pc.disarmed = True
        if eff == "limb":
            pc.footing = 0
        if eff == "footing2":
            self.lose_f(pc, 2)
        if eff == "prone":
            self.knock_prone(pc)
        if dmg:
            self.hurt_pc(pc, dmg, "injury")
        if eff in ("death", "limb", "guts") and not pc.out:
            self.resist_death(pc, "injury")
            if eff == "guts" and not pc.out:
                pc.guts_timer = self.d(6)

    # ---------- enemy damage ----------
    def kill(self, u, why):
        u.alive = False
        self.log(f"      {u.name} is OUT ({why})")

    def mark_hit(self, u):
        for g in self.groups:
            if u in g.units:
                g.hit = True

    def hurt_unit(self, u, dmg, why):
        if dmg > 0 and not self.o.hits_disrupt:
            self.mark_hit(u)
        if self.o.gw and u.gpool:
            soak = min(u.gpool, dmg)
            u.gpool -= soak
            dmg -= soak
            if soak:
                self.log(f"      {u.name}'s Guard soaks {soak}")
        before = u.hp
        u.hp -= dmg
        self.log(f"      {u.name} takes {dmg} ({why}) -> HP {max(u.hp, 0)}")
        if u.hp <= 0 and u.alive:
            self.kill(u, "0 HP")
            left = dmg - max(0, before)
            if self.o.overflow and left > 0 and why != "overflow":
                g = next((x for x in self.groups if u in x.units), None)
                nxt = [x for x in g.alive_units] if g else []
                if nxt:
                    self.hurt_unit(nxt[0], left, "overflow")

    def enemy_injury(self, pc, g, u, die):
        dtype = pc.weapon.dtype
        row = self.d(die)
        out = False
        if dtype == "slashing":
            extra = [1, 1, 1, 1, 1 + self.d(6), 1 + self.d(6)][row - 1]
            u.bleeding = (u.bleeding or row == 1) and "undead" not in g.special
            out = row in (2, 3, 4, 5)
        elif dtype == "bludgeoning":
            extra = [1 + (2 if g.prone else 0), 2, 1, 1, 1, 1][row - 1]
            if row == 1:
                g.guard = max(0, g.guard - 2)
            if row == 2:
                g.armour //= 2
            if row == 6:
                g.prone, g.guard, g.armour = True, 0, 0
                extra += self.d(pc.weapon.die)
            out = row in (3, 4, 5)
        else:
            extra = [2, 2, 1, 1 + self.d(6), 2, 1][row - 1]
            if row == 2:
                g.guard = max(0, g.guard - 2)
            if row == 4:
                u.bleeding = True
            if row == 5:
                g.guard = 0
            out = row in (3, 6)
        if self.o.gw:
            extra = 0
            u.gpool = min(u.gpool, g.guard)
        self.log(f"      injury d{die}={row}: +{extra}{' -> out' if out else ''}")
        if extra:
            self.hurt_unit(u, extra, "injury")
        if out and u.alive:
            self.kill(u, "injury")

    # ---------- targeting ----------
    def all_targets(self):
        return [(g, u) for g in self.enemies() for u in g.alive_units]

    def choose_target(self, pc):
        targets = self.all_targets()
        if not targets:
            return None, None
        if pc.policy == "random":
            return self.rng.choice(targets)
        if pc.policy == "simple" or (pc.policy == "smart" and "target" in self.off):
            if pc.focus not in [u for _, u in targets]:
                pc.focus = self.rng.choice(targets)[1]
            return next(gu for gu in targets if gu[1] is pc.focus)
        # smart: captain first, else the enemy closest to dying
        caps = [gu for gu in targets if gu[0].kind == "captain"]
        if caps:
            return caps[0]
        return min(targets, key=lambda gu: gu[1].hp)

    # ---------- PC actions ----------
    FIXED = {"light": 2, "standard": 3, "heavy": 4}

    def damage_roll(self, pc, g, maximum=False, margin=0):
        die = pc.weapon.die
        backstab = pc.cls == "thief" and (pc.flank_target is g or g.unaware)
        rolls = 2 if backstab else 1
        if self.o.gw:
            base = self.WHARM[pc.weapon.wclass] * rolls * (2 if maximum else 1)
            return base + (0 if maximum else margin // 3), backstab
        if self.o.fixed_dmg:
            base = self.FIXED[pc.weapon.wclass]
            dmg = base * rolls * (2 if maximum else 1)
        else:
            dmg = sum(die if maximum else self.d(die) for _ in range(rolls))
        if self.o.margin and not maximum:
            dmg += margin // self.o.margin
        return dmg, backstab

    def pc_strike(self, pc, kind, opening=False, focus=False):
        if pc.struck or pc.disarmed or pc.out:
            return
        g, u = self.choose_target(pc)
        if focus and pc.focus is not None and pc.focus.alive:
            for gg in self.enemies():
                if pc.focus in gg.units:
                    g, u = gg, pc.focus
        if not g:
            return
        if kind == "heavy" and (self.total_f(pc) == 0 or pc.weapon.wclass == "light"):
            pc.setup_pending = True
            return
        if kind == "light" and pc.weapon.wclass == "heavy":
            return
        if kind == "heavy" and self.o.heavy_cost:
            pc.footing -= 1
        pc.struck = True
        edges = (1 if g.prone else 0) + (1 if pc.position == "high" else 0) + (1 if g.unaware else 0)
        if pc.flank_target is g:
            edges += 2
        press = self.press_amount(pc, g, u)
        if press:
            pc.footing -= press
            edges += press * self.o.press_edges
            self.log(f"    {pc.name} PRESSES: spends {press} Footing")
        exposed = self.o.punish and g.exposed
        if exposed:
            edges += 2
        if self.o.gw:
            if self.native:
                edges2 = edges - (1 if pc.flank_target is g else 0)      # flanking is +1 on 2d6
                tn = self.nb(pc, "atk") + clamp(edges2 - half(g.armour), -3, 3) + self.lvl2(pc)
            else:
                tn = pc.STR + clamp(edges - g.armour, -6, 6) + self.lvl_tn(pc) + pc.atk_bonus
            press = min(pc.plan_press, pc.footing)
            if press:
                pc.footing -= press
                tn += press * (1 if self.native else self.o.press_val)
                self.log(f"    {pc.name} PRESSES {press}")
        else:
            tn = pc.STR + clamp(edges - (g.armour + g.guard + g.temp_guard), -6, 6)
        if self.o.stance and pc.press_c:
            tn += pc.press_c * self.o.press_val
        res, txt, margin = self.check2(tn, {"light": -1, "standard": 0, "heavy": 1}[kind])
        self.log(f"    {pc.name} {kind} strike on {u.name}: TN {tn}, {txt} -> {NAMES[res]}")
        coin_crit = False
        if res == FAIL and pc.debt:
            res, coin_crit = self.coin(pc, res, False)
        elif (res == SUCC and self.may_flip(pc) and self.smart(pc, "coin") and "coin" not in self.off
              and self.o.bold and pc.hp > pc.max_hp // 2 and (g.kind == "captain" or u.hp > 6)):
            res, coin_crit = self.coin(pc, res, True)
        elif pc.policy == "random" and self.may_flip(pc) and res in (SUCC, COST, FAIL) and self.rng.random() < 0.2:
            res, coin_crit = self.coin(pc, res, True)
        if coin_crit and self.o.coin_nerf:
            coin_crit, res = False, CRIT
        if res >= SUCC or coin_crit:
            self.mark_hit(u)
        if coin_crit:
            if g.kind == "captain":
                dmg, _ = self.damage_roll(pc, g, maximum=True)
                self.hurt_unit(u, dmg, "coin critical")
                if u.alive:
                    self.enemy_injury(pc, g, u, 6)
            else:
                self.kill(u, "DEATHBLOW")
        elif res == CRIT:
            dmg, bs = self.damage_roll(pc, g, maximum=True)
            self.hurt_unit(u, dmg, "critical" + (" backstab" if bs else ""))
            if u.alive:
                self.enemy_injury(pc, g, u, 6 if kind == "heavy" else 3)
        elif res == SUCC:
            dmg, bs = self.damage_roll(pc, g, margin=margin)
            if exposed:
                dmg += 1
                saved, u.gpool = u.gpool, 0
                self.hurt_unit(u, dmg, "PUNISH")
                u.gpool = saved if u.alive else 0
            else:
                self.hurt_unit(u, dmg, "hit" + (" backstab" if bs else ""))
        elif res == COST:
            self.hurt_unit(u, 1, "graze")
            self.lose_f(pc)
        elif res == FAIL:
            if self.total_f(pc) > 1:
                self.lose_f(pc)
        else:
            if self.rng.random() < 0.5:
                pc.disarmed = True
            else:
                self.knock_prone(pc)
        if pc.flank_target is g:
            pc.flank_target = None
        if self.o.momentum and not u.alive:
            pc.footing += 1
            self.log(f"    {pc.name} MOMENTUM: +1 Footing")

    def cast(self, pc):
        if not pc.spell:
            return
        if self.o.cast == "heavy":
            # Cast like a Heavy Strike: costs 1 Footing, and any harm earlier in the round spoils it
            if self.total_f(pc) == 0:
                return
            pc.footing -= 1
        if pc.hurt or (self.o.cast in ("heavy", "late") and pc.harmed):
            self.log(f"    {pc.name}'s {pc.spell} is DISRUPTED")
            pc.spells_lost += 1
            pc.spell = pc.spell_queue.pop(0) if pc.spell_queue else ""
            return
        spell = pc.spell
        if not (spell == "mm" and self.o.mm_at_will):          # an at-will Magic Missile is never used up
            pc.spell = pc.spell_queue.pop(0) if pc.spell_queue else ""
        if spell == "sleep":
            pool = self.d(8) + self.d(8)
            victims = sorted(((g, u) for g in self.enemies() for u in g.alive_units), key=lambda gu: gu[1].hd)
            slept = []
            for g, u in victims:
                if u.hd <= pool:
                    pool -= u.hd
                    u.alive = False
                    slept.append(u.name)
            self.log(f"    {pc.name} casts SLEEP: {', '.join(slept) or 'nobody'} falls asleep")
        else:
            missiles = 1 + (pc.level - 1) // 5
            for _ in range(missiles):
                g, u = self.choose_target(pc)
                if u:
                    self.mark_hit(u)
                    harm = self.o.mm_harm if self.o.mm_at_will else 2
                    self.hurt_unit(u, harm if self.o.gw else self.d(6) + 1, f"{pc.name}'s magic missile")

    def pc_act(self, pc, action):
        if pc.out:
            return
        if pc.prone and action not in ("recover",):
            pc.prone = False
        if action == "draw":
            pc.disarmed = False
        elif action == "bind":
            pc.bleeding = False
        elif action == "aid":
            self.aid_dice.append(pc)
        elif action == "cast":
            self.cast(pc)
        elif action == "withdraw":
            pc.withdraw = True
        elif action == "recover":
            pc.prone = False
            pc.recovers += 1
            mode = self.o.recover_mode
            if mode == "plus":
                pc.footing += self.o.recover_gain
            elif mode == "both":
                pc.footing = max(pc.footing, pc.max_footing)
                if pc.hp < pc.max_hp:
                    pc.hp += 1
                pc.bleeding = False
            else:  # either: restore Footing, or bind a wound
                if pc.plan_bind and pc.hp < pc.max_hp:
                    pc.hp += 1
                    pc.bleeding = False
                    self.log(f"    {pc.name} RECOVERS: binds a wound -> {pc.hp} Wounds left")
                    return
                pc.footing = max(pc.footing, pc.max_footing)
            self.log(f"    {pc.name} RECOVERS -> Footing {pc.footing}")
        elif action == "reposition":
            if self.o.reposition_cost:
                if pc.footing < self.o.reposition_cost:
                    return
                pc.footing -= self.o.reposition_cost
            self.reposition(pc)
        elif action.endswith("@focus"):
            self.pc_strike(pc, action.split("_")[1].split("@")[0], focus=True)
        elif action == "strike_focus":
            self.pc_strike(pc, "standard" if pc.weapon.wclass != "heavy" else "heavy", focus=True)
        elif action.startswith("strike_"):
            self.pc_strike(pc, action.split("_")[1])
        # 'idle', 'dash', 'setup' and plain actions do nothing useful here

    def reposition(self, pc):
        many = sum(len(g.alive_units) for g in self.enemies()) > 1
        squads = any(len(g.alive_units) > 1 for g in self.enemies())
        if pc.policy == "random":
            choice = self.rng.choice(["high", "wall", "flank"])
            if choice != "flank" and choice not in self.terrain:
                choice = "flank"
        elif pc.position or (pc.policy == "smart" and "terrain" in self.off):
            choice = "flank"
        elif "wall" in self.terrain and (squads or many):
            choice = "wall"
        elif "high" in self.terrain:
            choice = "high"
        elif "wall" in self.terrain:
            choice = "wall"
        else:
            choice = "flank"
        if choice == "flank":
            pc.flank_target = self.choose_target(pc)[0]
        else:
            pc.position = choice
        self.log(f"    {pc.name} repositions: {choice}")

    # ---------- defence ----------
    def footing_spend(self, pc, base_step, step):
        m, f = self.fmode(pc), pc.footing
        cap = max(0, 1 - step)
        if m == "none":
            spend = 0
        elif m == "random":
            spend = self.rng.randint(0, min(2, f))
        elif m == "naive":
            spend = cap
        else:
            reserve = self.o.brace_cost if self.o.brace else 0
            if base_step <= -1:
                spend = 2 if f >= 3 + reserve else 1 if f >= 1 + reserve else 0
                if pc.hp <= 4 and f >= 1:
                    spend = max(spend, 1)
            elif base_step == 0:
                spend = 1 if f >= 3 + reserve else 0
            else:
                spend = 0
        return min(spend, cap, f)

    def post_roll(self, pc, tn, step, heavy, dmg_die, attackers, harry):
        """Roll, then decide how much Footing to spend; each point adds o.post to the TN."""
        step = clamp(step, -1, 1)
        dice = [self.d(20)] if step == 0 else [self.d(20), self.d(20)]

        def result(k):
            rs = [classify_d20(r, tn + k * self.o.post) for r in dice]
            return max(rs) if step > 0 else min(rs) if step < 0 else rs[0]

        base = result(0)
        f, m = pc.footing, self.fmode(pc)
        k = 0
        if m == "random":
            k = self.rng.randint(0, min(2, f))
        elif m == "naive":
            for want in (SUCC, COST):
                ks = [x for x in range(f + 1) if result(x) >= want]
                if ks:
                    k = ks[0]
                    break
        elif m == "smart" and base <= COST:
            worst = dmg_die + attackers - 1
            danger = heavy or worst >= pc.hp or pc.hp <= 4
            reserve = 0 if danger else 2
            if self.intent is not None and self.o.telegraph_heavy:
                coming = [x for x in self.intent if x[0] > self.cur_act and x[1].active]
                reserve = 0 if danger else (3 if coming else 0)
            budget = max(0, f - reserve)
            if harry:
                want = COST if base < COST else None
            elif base <= FAIL:
                want = SUCC if danger else COST
            else:  # at a cost: only worth paying if it is cheap or dangerous
                want = SUCC if (danger or budget >= 2) else None
            if want is not None:
                ks = [x for x in range(budget + 1) if result(x) >= want]
                if not ks and want == SUCC:
                    ks = [x for x in range(budget + 1) if result(x) >= COST and base < COST]
                k = ks[0] if ks else 0
        pc.footing -= k
        res = result(k)
        txt = f"{'d20=' if len(dice) == 1 else ('adv ' if step > 0 else 'dis ')}{','.join(map(str, dice))}" + \
              (f" +{k} Footing after the roll" if k else "")
        return res, txt, k

    @staticmethod
    def p_at_least(tn, step, want):
        """Probability that a d20 check at this TN/step reaches `want` (SUCC or COST)."""
        lim = tn if want == SUCC else tn + 3
        p = clamp(lim, 0, 20) / 20
        return 1 - (1 - p) ** 2 if step > 0 else p * p if step < 0 else p

    def pre_spend(self, pc, tn, step, heavy, dmg_die, attackers, harry):
        """Commit Footing BEFORE the defense roll; each point adds o.pre to the TN."""
        f, m = pc.footing, self.fmode(pc)
        step = clamp(step, -1, 1)
        if m == "none" or f == 0:
            return 0
        if m == "random":
            return self.rng.randint(0, min(2, f))
        if m == "naive":
            return min(f, 2 if heavy else 1)
        if m.startswith("fix_"):
            rule = m[4:]
            return {"never": 0, "one": min(f, 1), "two": min(f, 2),
                    "heavy1": min(f, 1) if heavy else 0, "heavy2": min(f, 2) if heavy else 0}[rule]
        if harry:
            return 0
        worst = dmg_die + attackers - 1
        danger = heavy or worst >= pc.hp or pc.hp <= 4
        reserve = 0 if danger else 2
        if self.intent is not None and self.o.telegraph_heavy and not danger:
            coming = [x for x in self.intent if x[0] > self.cur_act and x[1].active]
            reserve = 3 if coming else 0
        budget = max(0, f - reserve)
        target = 0.8 if danger else 0.65
        for k in range(budget + 1):
            if self.p_at_least(tn + k * self.o.pre, step, SUCC) >= target:
                return k
        return budget if danger else 0

    def want_brace(self, pc, heavy, dmg_die, attackers):
        m = self.fmode(pc)
        if not self.o.brace or pc.footing < self.o.brace_cost or m == "none" or m.startswith("fix_"):
            return False
        if m == "random":
            return self.rng.random() < 0.5
        if m == "naive":
            return True
        worst = dmg_die + attackers - 1
        return heavy or worst >= pc.hp or pc.footing >= self.o.brace_cost + 2

    def press_amount(self, pc, g, u):
        m, f = self.fmode(pc), pc.footing
        if not self.o.press or m == "none" or m.startswith("fix_") or f == 0:
            return 0
        if m == "random":
            return self.rng.randint(0, min(2, f))
        if m == "naive":
            return 1
        reserve = (self.o.brace_cost if self.o.brace else 0) + 1
        valuable = g.kind == "captain" or u.hp <= pc.weapon.die
        if f >= reserve + 2 and valuable:
            return 2
        if f >= reserve + 1 and valuable:
            return 1
        return 0

    def use_aid(self, pc, step, heavy):
        if step >= 1 or not (step <= -1 or heavy):
            return step
        helpers = [p for p in self.aid_dice if p is not pc and p.standing]
        if helpers:
            self.aid_dice.remove(helpers[0])
            return step + 1
        return step

    def defend(self, pc, g, base_step, label, dmg_die, heavy, extra_snags=0, attackers=1,
               harry=False, injury_die=None, on_fail=None):
        if g.footwork == "flank" and pc.position != "wall":
            extra_snags += 2
        if pc.position == "wall":
            attackers, extra_snags = 1, 0
        pile = min(4, 2 * (attackers - 1))
        step = base_step - (1 if self.total_f(pc) == 0 else 0)
        snags = g.threat + extra_snags + pile + (1 if pc.prone else 0)
        if g.kind in ("orc", "captain", "ogre", "gen"):
            snags += self.war_cry
            self.war_cry = 0
        edges = pc.armour + (1 if pc.position == "high" else 0)
        over = 0
        if self.o.gw and self.native:
            snags2 = half(g.threat) + half(extra_snags) + half(pile) + (1 if pc.prone else 0) + half(snags - g.threat - extra_snags - pile - (1 if pc.prone else 0))
            edges2 = half(pc.armour) + (1 if pc.position == "high" else 0)
            tn = self.nb(pc, "def") + clamp(edges2 - snags2, -3, 3) + self.lvl2(pc)
        if self.o.gw:
            if not self.native:
                tn = max(pc.STR, pc.DEX) + clamp(edges - snags, -6, 6) + self.lvl_tn(pc) + pc.def_bonus
            step = self.use_aid(pc, step, heavy)
            spend = 0
            if self.o.punish and heavy and not harry:
                m = self.fmode(pc)
                want = 0
                if m == "smart" or m.startswith("fix_tempo"):
                    rule = m[10:] if m.startswith("fix_tempo_") else "S"
                    if rule in ("T0", "T1"):
                        want = 0
                    elif pc.footing >= 2:
                        want = 1
                elif m == "random":
                    want = self.rng.randint(0, min(1, pc.footing))
                spend = min(want, pc.footing)
                pc.footing -= spend
                tn += 3 * spend
        elif self.o.stance:
            tn = max(pc.STR, pc.DEX) + clamp(edges - snags, -6, 6) + pc.guard_c * self.o.guard_val
            step = self.use_aid(pc, step, heavy)
            spend = 0
        elif self.o.pre:
            tn = max(pc.STR, pc.DEX) + clamp(edges - snags, -6, 6)
            step = self.use_aid(pc, step, heavy)
            spend = self.pre_spend(pc, tn, step, heavy, dmg_die, attackers, harry)
            pc.footing -= spend
            tn += spend * self.o.pre
        else:
            spend = 0 if self.o.post else self.footing_spend(pc, base_step, step)
            pc.footing -= spend
            step = self.use_aid(pc, step + spend, heavy)
            tn = max(pc.STR, pc.DEX) + clamp(edges - snags, -6, 6)
        if self.o.stance or self.o.gw:
            res, txt, over = self.check2(tn, step)
        elif self.o.pre:
            res, txt = self.check(tn, step)
        elif self.o.post:
            res, txt, spent = self.post_roll(pc, tn, step, heavy, dmg_die, attackers, harry)
            spend = spent
        else:
            res, txt = self.check(tn, step)
        self.log(f"    {g.name} {label}{f' x{attackers}' if attackers > 1 else ''} -> {pc.name}: "
                 f"TN {tn}, spent {spend}, {txt} -> {NAMES[res]}")
        off_balance = self.total_f(pc) == 0
        if res in (FAIL, CF) and not harry and self.want_brace(pc, heavy, dmg_die, attackers):
            pc.footing -= self.o.brace_cost
            self.log(f"      {pc.name} BRACES: spends {self.o.brace_cost} Footing, failure -> graze")
            res = COST
        if res == FAIL and pc.debt:
            res, _ = self.coin(pc, res, False)
        elif self.may_flip(pc) and res in (COST, FAIL) and not harry:
            if pc.policy == "random":
                flip = self.rng.random() < 0.3
            elif pc.policy == "simple":
                flip = True
            else:
                flip = heavy or pc.hp <= 4
            if flip:
                res, _ = self.coin(pc, res, True)
        pc.attacked = True
        if self.o.punish and heavy and res >= SUCC and not harry:
            g.exposed = True
            self.log(f"      {g.name} is EXPOSED")
        if self.o.drain and not harry:
            if res in (FAIL, CF) or (res == COST and base_step >= 1):
                self.lose_f(pc)
        if res == CRIT:
            if not pc.disarmed:
                self.mark_hit(g.alive_units[0])
                self.hurt_unit(g.alive_units[0], self.WHARM[pc.weapon.wclass] if self.o.gw
                               else self.d(pc.weapon.die), f"{pc.name}'s riposte")
            if self.o.momentum:
                pc.footing += 1
            return res
        if res == SUCC:
            return res
        if harry:
            if res == CF:
                self.knock_prone(pc)
            else:
                self.lose_f(pc)
            return res
        if self.o.gw:
            if res == COST:
                self.harm_pc(pc, 1, "graze")
                return res
            harm = g.harm + (1 if heavy else 0) + (attackers - 1) + max(0, over - 4) // 3
            if res == CF:
                harm = harm + 2 if self.o.fix_crit else harm * 2
            if self.o.harm_cap:
                harm = min(harm, self.o.harm_cap)
            if heavy and self.o.heavy_bypass:
                harm = g.harm + (attackers - 1) + (1 if res == CF else 0)
                self.log(f"      HEAVY BLOW bypasses Footing: {harm} wound(s)")
                self.hurt_pc(pc, harm, label)
                wounds = harm
            else:
                wounds = self.harm_pc(pc, harm, label)
            if on_fail and not pc.out:
                on_fail(pc)
            if pc.out or not wounds:
                return res
            if res == CF:
                self.pc_injury(pc, 6, g.dtype)
            elif injury_die:
                self.pc_injury(pc, injury_die, g.dtype)
            elif heavy:
                self.pc_injury(pc, 6 if g.larger else 3, g.dtype)
            return res
        if res == COST:
            self.lose_f(pc)
            self.hurt_pc(pc, 1, "graze")
            return res
        if self.o.fixed_dmg:
            base = {6: 3, 8: 4, 10: 5}.get(dmg_die, 3)
            dmg = base * 2 if res == CF else base + (max(0, over - 4) // 3 if self.o.margin else 0)
        else:
            dmg = dmg_die if res == CF else self.d(dmg_die)
        self.hurt_pc(pc, dmg + (attackers - 1), label)
        if on_fail and not pc.out:
            on_fail(pc)
        if pc.out:
            return res
        if res == CF:
            self.pc_injury(pc, 6, g.dtype)
        elif injury_die:
            self.pc_injury(pc, injury_die, g.dtype)
        elif heavy or (self.o.harsh and off_balance):
            self.pc_injury(pc, 3, g.dtype)
        return res

    def forced_check(self, pc, g, label, attackers=1):
        if pc.position == "wall":
            attackers = 1
        if self.native:
            tn = self.nb(pc, "atk") + clamp(-(half(g.threat) + min(2, attackers - 1)), -3, 3)
        else:
            tn = pc.STR + clamp(-(g.threat + min(4, 2 * (attackers - 1))), -6, 6)
        res, txt = self.check(tn, 0)
        self.log(f"    {g.name} {label} -> {pc.name}: STR TN {tn}, {txt} -> {NAMES[res]}")
        if res == FAIL and pc.debt:
            res, _ = self.coin(pc, res, False)
        return res

    # ---------- enemy behaviour ----------
    def pick_pc(self, g):
        standing = self.standing_pcs()
        if not standing:
            return None
        if g.kind == "captain":
            return min(standing, key=lambda p: p.hp)
        return self.rng.choice(standing)

    def finisher_target(self):
        vulnerable = [p for p in self.standing_pcs() if p.prone or self.total_f(p) == 0]
        if vulnerable:
            return self.rng.choice(vulnerable), False
        downed = [p for p in self.pcs if p.out in ("dying", "stable")]
        if downed:
            return self.rng.choice(downed), True
        return None, False

    def finish_off(self, g, pc):
        pc.out = "dead"
        self.log(f"    {g.name} finishes off the downed {pc.name}: DEAD")

    def wolf_act(self, g, act):
        if act == 6:
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc:
                return self.defend(pc, g, -1, "Go for the Throat", 6, True, injury_die=6,
                                   attackers=len(g.alive_units))
            act = 5
        pc = self.pick_pc(g)
        if not pc:
            return
        n = len(g.alive_units)
        if act == 1:
            g.guard = min(3, g.guard + 1)
            if self.o.gw:
                for u in g.alive_units:
                    u.gpool = min(3, u.gpool + 1)
            self.log(f"    {g.name} circles: Guard {g.guard}")
            self.lose_position(pc, "wolf circles")
        elif act == 2:
            self.defend(pc, g, 1, "Harry", 6, False, harry=True, attackers=n)
        elif act == 3:
            self.defend(pc, g, 1, "Snap", 6, False, attackers=n)
        elif act == 4:
            self.defend(pc, g, 0, "Bite", 6, False, attackers=n)
        elif act == 5:
            self.defend(pc, g, -1, "Drag Down", 6, True, extra_snags=2 if pc.attacked else 0,
                        attackers=n, on_fail=self.knock_prone)

    def squads_of(self, g):
        """The squads a leader commands: orc squads for an orc captain, guard squads for a guard captain."""
        if "warden" in g.special:
            return [x for x in self.groups if x.kind == "gen" and "guard" in x.special and x.active]
        return [x for x in self.groups if x.kind == "orc" and x.active]

    def warden_act(self, g, act):
        """Guard Captain: Shields Up, Hem In, three attacks, and Call for Reinforcements at Act 6."""
        squads = self.squads_of(g)
        if act == 1:
            for x in squads + [g]:
                for u in x.alive_units:
                    u.gpool = min(3, u.gpool + 1)
            self.log(f"    {g.name}: SHIELDS UP")
            return
        if act == 6:
            if self.calls_left > 0:
                self.calls_left -= 1
                self.reinforcements.append(self.round + self.o.reinforce_delay)
                self.log(f"    {g.name}: CALLS FOR REINFORCEMENTS (arrive in round {self.round + self.o.reinforce_delay})")
            else:
                self.hold_the_line = True
                self.log(f"    {g.name}: HOLD THE LINE")
            return
        pc = self.pick_pc(g)
        if not pc:
            return
        if act == 2:
            for x in squads:
                x.footwork = "flank"
            self.lose_position(pc, f"{g.name} has them hem you in")
        elif act == 3:
            self.defend(pc, g, 1, "Pommel", 8, False)
        elif act == 4:
            self.defend(pc, g, 0, "Cut", 8, False)
        elif act == 5:
            self.defend(pc, g, -1, "Lunge", 8, True)

    def arrive_reinforcements(self):
        due = [r for r in self.reinforcements if r <= self.round]
        if not due or not any(x.kind == "captain" and x.active and "warden" in x.special for x in self.groups):
            self.reinforcements = [r for r in self.reinforcements if r > self.round] if due else self.reinforcements
            return
        self.reinforcements = [r for r in self.reinforcements if r > self.round]
        t, ar, gd, whd, harm, dice, larger, dtype, ml, smart, special, block = MONSTERS["guards"]
        for _ in due:
            k = len([x for x in self.groups if "guard" in x.special]) + 1
            units = [Unit(f"Guard{k}{c}", 1, hd=whd) for c in "ab"[:self.o.reinforce_size]]
            for u in units:
                w = 2 * u.hd - 1 if self.o.big_monsters else u.hd
                u.hp = u.max_hp = max(1, w + self.o.mon_wounds)
                u.gpool = gd
            self.groups.append(Group("gen", f"Reinforcements{k}", units, threat=t, armour=ar, guard=gd, dmg=6,
                                     dtype=dtype, harm=harm, dice=dice, block=block, morale_score=ml,
                                     smart_enemy=smart, special=frozenset(special)))
            self.start_figures += len(units)
            self.log(f"  REINFORCEMENTS: {len(units)} guards arrive")

    def has_leader(self):
        return any(x.kind == "captain" and x.active for x in self.groups)

    def orc_act(self, g, act):
        n = len(g.alive_units)
        if act == 6:
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc and pc.prone:
                return self.defend(pc, g, -1, "Stomp the Fallen", 6, True, attackers=n)
            if not self.has_leader():
                self.log(f"    {g.name} squabble over loot")
                return
            act = 5
        pc = self.pick_pc(g)
        if not pc:
            return
        if act == 1:
            self.war_cry = 2
            self.log(f"    {g.name} WAR CRY")
        elif act == 2:
            res = self.forced_check(pc, g, "Shove", attackers=n)
            if res <= FAIL:
                if pc.footing == 0:
                    self.knock_prone(pc)
                else:
                    pc.footing -= 1
                self.lose_position(pc, "shoved")
            elif res == COST:
                pc.footing = max(0, pc.footing - 1)
        elif act == 3:
            self.defend(pc, g, 1, "Hack", 6, False, attackers=n)
        elif act == 4:
            self.defend(pc, g, 0, "Chop", 6, False, attackers=n, extra_snags=pc.cleave)
            pc.cleave = 0
        elif act == 5:
            self.defend(pc, g, -1, "Overhead Smash", 6, True, attackers=n, extra_snags=pc.cleave)
            pc.cleave = 0

    def captain_act(self, g, act):
        if "warden" in g.special:
            return self.warden_act(g, act)
        squad = next((x for x in self.groups if x.kind == "orc" and x.active), None)
        if act == 1:
            for x in self.groups:
                if x.kind == "orc":
                    x.temp_guard = 1
                    if self.o.gw:
                        for u in x.alive_units:
                            u.gpool = min(3, u.gpool + 1)
            self.log(f"    {g.name}: CLOSE RANKS")
        elif act == 2:
            if squad:
                self.orc_act(squad, 2)
        elif act == 6:
            self.hold_the_line = True
            self.log(f"    {g.name}: HOLD THE LINE")
        else:
            pc = self.pick_pc(g)
            if not pc:
                return
            if act == 3:
                self.defend(pc, g, 1, "Backhand", 8, False)
            elif act == 4:
                if self.defend(pc, g, 0, "Cleave", 8, False) in (COST, FAIL, CF):
                    pc.cleave = 2
            elif act == 5:
                self.defend(pc, g, -1, "Executioner's Blow", 8, True)

    def ogre_act(self, g, act):
        if act == 6:
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc and pc.prone:
                return self.defend(pc, g, -1, "Stomp", 10, True)
            act = 5
        pc = self.pick_pc(g)
        if not pc:
            return
        if act == 1:
            self.war_cry = 2
            self.log(f"    {g.name} ROARS")
        elif act == 2:
            res = self.forced_check(pc, g, "Grab")
            if res <= FAIL:
                self.knock_prone(pc)
                self.log(f"      {pc.name} is slammed to the ground")
            elif res == COST:
                self.lose_f(pc)
        elif act == 3:
            self.defend(pc, g, 1, "Backhand", 10, False)
        elif act == 4:
            self.defend(pc, g, 0, "Club", 10, False)
        elif act == 5:
            self.defend(pc, g, -1, "Smash", 10, True)

    def gen_effect(self, pc, g, eff):
        if pc.out:
            return
        if eff == "prone" or eff == "held":
            self.knock_prone(pc)
            self.log(f"      {pc.name} is {'held' if eff == 'held' else 'knocked down'}")
        elif eff in ("poison", "paralyse"):
            res, _ = self.check(self.nb(pc, 'death') - half(g.threat) // 2 if self.native else pc.CON - g.threat // 2, 0)
            if res <= FAIL:
                if eff == "poison":
                    pc.dice = max(1, pc.dice - 1)
                    self.log(f"      {pc.name} is POISONED: loses an action die")
                else:
                    self.knock_prone(pc)
                    self.log(f"      {pc.name} is PARALYSED")
        elif eff == "bleed":
            pc.bleeding = True
            self.log(f"      {pc.name} is BLEEDING")
        elif eff.startswith("drain"):
            n = int(eff[5:] or 1)
            pc.max_footing = max(1, pc.max_footing - n)
            pc.footing = min(pc.footing, pc.max_footing)
            self.log(f"      {pc.name}'s max Footing drained to {pc.max_footing}")

    def gen_act(self, g, act):
        prim = g.block.get(act, ("std",))
        op, arg = prim[0], (prim[1] if len(prim) > 1 else None)
        n = len(g.alive_units)
        if op == "finisher":
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc:
                return self.defend(pc, g, -1, "finisher", 6, True, attackers=n,
                                   on_fail=(lambda p: self.gen_effect(p, g, arg)) if arg else None)
            op, arg = g.block[5][0], (g.block[5][1] if len(g.block[5]) > 1 else None)
        if op == "flee_if_hurt":
            if any(u.hp < u.max_hp for u in g.alive_units) or len(g.alive_units) < len(g.units):
                g.fled = True
                self.log(f"    {g.name} cuts and runs")
                return
            op, arg = "light", None
        if op == "standfast":
            op = "guard" if self.has_leader() else "flee_if_hurt"
            if op == "flee_if_hurt":
                if any(u.hp < u.max_hp for u in g.alive_units) or len(g.alive_units) < len(g.units):
                    g.fled = True
                    self.log(f"    {g.name} runs for help")
                    return
                op = "light"
        if op == "reassemble":
            dead = [] if any(u.revived for u in g.units) else [u for u in g.units if not u.alive]
            if dead:
                u = dead[0]
                u.alive, u.revived, u.hp = True, True, 1
                self.log(f"    {u.name} REASSEMBLES (1 Wound)")
                return
            op = "guard"
        pc = self.pick_pc(g)
        if not pc:
            return
        on_fail = (lambda p: self.gen_effect(p, g, arg)) if arg else None
        if op == "guard":
            for u in g.alive_units:
                u.gpool = min(3, u.gpool + 1)
            if arg == "pos":
                self.lose_position(pc, f"{g.name} moves around")
            self.log(f"    {g.name} gains Guard")
        elif op == "cry":
            self.war_cry = 2
            self.log(f"    {g.name} ROARS")
        elif op == "flank":
            for x in self.groups:
                if x.kind == "gen" and x.active:
                    x.footwork = "flank"
            self.lose_position(pc, f"{g.name} flanks")
        elif op in ("shove", "slam"):
            res = self.forced_check(pc, g, op, attackers=n)
            if res <= FAIL:
                if op == "slam" or pc.footing == 0:
                    self.knock_prone(pc)
                else:
                    pc.footing -= 1
                self.lose_position(pc, op)
            elif res == COST:
                self.lose_f(pc)
        elif op in ("web", "song", "dread"):
            res = self.forced_check(pc, g, op, attackers=1)
            if res <= FAIL:
                self.lose_position(pc, op)
                self.lose_f(pc, 2)
            elif res == COST:
                self.lose_f(pc)
        elif op == "harry":
            self.defend(pc, g, 1, "harry", 6, False, harry=True, attackers=n)
        elif op == "light":
            self.defend(pc, g, 1, "light", 6, False, attackers=n, on_fail=on_fail)
        elif op == "std":
            self.defend(pc, g, 0, "standard", 6, False, attackers=n, on_fail=on_fail)
        elif op == "heavy":
            self.defend(pc, g, -1, "heavy", 6, True, attackers=n, on_fail=on_fail)
        elif op == "pack":
            if pc.attacked or n > 1:
                self.defend(pc, g, -1, "gang up", 6, True, attackers=n, on_fail=on_fail)
            else:
                self.defend(pc, g, 0, "standard", 6, False, attackers=n)
        elif op == "prey":
            if pc.prone or self.total_f(pc) == 0:
                self.defend(pc, g, -1, "feast", 6, True, attackers=n, on_fail=on_fail)
            else:
                self.defend(pc, g, 0, "standard", 6, False, attackers=n, on_fail=on_fail)

    def enemy_act(self, g, act, command=False):
        if not g.active or g.faded or not self.standing_pcs():
            return
        g.unaware = False
        if command:
            squads = self.squads_of(g)
            if squads:
                sq = max(squads, key=lambda x: len(x.alive_units))
                self.log(f"    {g.name} COMMANDS {sq.name} (act {act})")
                (self.gen_act if sq.kind == "gen" else self.orc_act)(sq, act)
            return
        g.prone = False
        if g.footwork == "crowd":
            g.footwork = ""
            g.guard = min(3, g.guard + 1)
            if self.o.gw and g.alive_units:
                g.alive_units[0].gpool = min(3, g.alive_units[0].gpool + 1)
            for pc in self.standing_pcs():
                self.lose_position(pc, f"{g.name} crowds in")
            self.log(f"    {g.name} crowds in: Guard {g.guard}")
        if self.o.disrupt_full and g.hit and act >= 5:
            self.log(f"    {g.name} is DISRUPTED: heavy attack lost")
            return
        if self.o.disrupt and g.hit and act >= 5:
            self.log(f"    {g.name} is DISRUPTED: heavy attack becomes a light one")
            act = 3
        {"wolf": self.wolf_act, "orc": self.orc_act, "captain": self.captain_act,
         "ogre": self.ogre_act, "gen": self.gen_act}[g.kind](g, act)

    def enemy_dice(self):
        pref = [6, 2, 1, 3, 4, 5]
        out = []
        for g in self.groups:
            g.footwork = ""
            if self.o.footwork and g.active:
                r = self.d(6)
                g.footwork = "flank" if r == 5 else "crowd" if r == 6 else ""
        for g in self.groups:
            if not g.active:
                continue
            if g.kind == "captain" and "warden" in g.special and self.calls_left > 0:
                r = (self.d(6), self.d(6))                 # a guard captain calls for help as soon as he can
                out.append((6 if 6 in r else max(r, key=pref.index), g, False))
                out.append((max(self.d(6), self.d(6), key=pref.index), g, bool(self.squads_of(g))))
            elif g.kind == "captain":
                out.append((max(self.d(6), self.d(6), key=pref.index), g, False))
                squads = bool(self.squads_of(g))
                out.append((max(self.d(6), self.d(6), key=pref.index), g, squads))
            else:
                for _ in range(g.dice):
                    if g.smart_enemy:
                        out.append((max(self.d(6), self.d(6), key=[1, 3, 6, 2, 4, 5].index), g, False))
                    else:
                        out.append((self.d(6), g, False))
        return out

    # ---------- stance ----------
    def lookahead_stance(self, pc, plan, options):
        """Try each stance, play the rest of the fight out K times with re-rolled hidden dice."""
        import copy
        best, best_score = options[0], -1
        k = self.o.rollouts
        for opt in options:
            score = 0.0
            for i in range(k):
                clone = copy.deepcopy(self)
                clone.rng = random.Random(self.rng.random())
                clone.log_on = False
                clone.off = set(clone.off) | {"nolook"}
                cpc = next(p for p in clone.pcs if p.name == pc.name)
                # hidden enemy dice are unknown: re-roll them (telegraphed heavies stay)
                new = []
                for a, g, c in clone._edice:
                    visible = clone.o.telegraph_heavy and a >= 5
                    if not visible:
                        a = clone.d(4) if clone.o.telegraph_heavy else clone.d(6)
                    new.append((a, g, c))
                clone._edice = new
                g_, p_ = opt
                cpc.footing -= g_ + p_
                cpc.guard_c, cpc.press_c = g_, p_
                outcome, deaths = clone.loop(resume=(clone._plans, clone._edice))
                score += (1.0 if outcome == "win" else 0.0) + 0.001 * cpc.hp
            if score > best_score:
                best, best_score = opt, score
        return best

    def set_stance(self, pc, plan):
        f, m = pc.footing, self.fmode(pc)
        if m == "smart" and self.o.rollouts and "nolook" not in self.off and pc.policy == "smart":
            pc.guard_c = pc.press_c = 0
            if pc.out or f == 0:
                return
            striking = any(x.startswith("strike") for _, x in plan)
            options = [(gg, pp) for gg in range(0, min(f, 3) + 1)
                       for pp in range(0, (min(f - gg, 1) if striking else 0) + 1)]
            g, p = self.lookahead_stance(pc, plan, options)
            pc.footing -= g + p
            pc.guard_c, pc.press_c = g, p
            self.log(f"    {pc.name} LOOK-AHEAD STANCE: Guard {g}, Press {p}, held {pc.footing}")
            return
        pc.guard_c = pc.press_c = 0
        if pc.out or f == 0:
            return
        striking = any(x.startswith("strike") for _, x in plan)
        enemy_dice = [x for x in (self._edice or []) if x[1].active]
        visible_heavy = sum(1 for a, g, c in (self.intent or []) if a >= 5 and g.active)
        if m == "random":
            g = self.rng.randint(0, f)
            p = self.rng.randint(0, f - g) if striking else 0
        elif m.startswith("fix_"):
            rule = m[4:]
            g, p = {"none": (0, 0), "g1": (1, 0), "g2": (2, 0), "gall": (f, 0), "g1p1": (1, 1),
                    "pall": (0, f), "heavyg": (2 if visible_heavy else 0, 0),
                    "half": ((f + 1) // 2, 0)}[rule]
            if not striking:
                p = 0
        elif m == "naive":
            g, p = f, 0
        elif m == "none":
            g, p = 0, 0
        else:  # smart: read the round
            exp_attacks = sum(5 / 6 for _ in enemy_dice)
            danger = pc.hp <= 4
            g = 2 if visible_heavy else (1 if exp_attacks >= 1.5 else 0)
            if danger and exp_attacks > 0:
                g += 1
            keep = 1 if (f >= 3 and not danger) else 0
            g = max(0, min(g, f - keep))
            p = 0
            if striking and f - g - keep >= 1:
                tg, tu = self.choose_target(pc)
                if tu is not None:
                    base = self.FIXED[pc.weapon.wclass] if self.o.fixed_dmg else pc.weapon.die / 2 + 0.5
                    close = tu.hp <= base + 2 or tg.kind == "captain"
                    if close:
                        p = 1 if f - g - keep < 2 else 2 if tg.kind == "captain" else 1
        g, p = max(0, min(g, f)), max(0, min(p, f - min(g, f)))
        pc.footing -= g + p
        pc.guard_c, pc.press_c = g, p
        if g or p:
            self.log(f"    {pc.name} STANCE: Guard {g}, Press {p}, held {pc.footing}")

    # ---------- PC planning ----------
    BLOCK = {1: ["aid", "draw"], 2: ["reposition", "hasty"], 3: ["strike_light", "recover"],
             4: ["strike_standard", "standard"], 5: ["strike_heavy", "setup"], 6: ["focused", "withdraw"]}

    def plan_random(self, pc):
        plan = []
        for _ in range(pc.dice):
            act = self.d(6)
            action = self.rng.choice(self.BLOCK[act])
            if action in ("hasty", "standard", "focused") and pc.spell and self.rng.random() < 0.5:
                action = "cast"
            plan.append((act, action))
        if any(a == "recover" for _, a in plan):  # Recover takes the whole round
            plan = [(3, "recover")] + [(1, "draw") for a, x in plan if x == "draw"]
        return plan

    def losing(self, pc):
        threat = sum(u.hp for g in self.enemies() for u in g.alive_units)
        if self.o.gw:
            return pc.hp <= 1 and self.total_f(pc) == 0 and threat >= 3
        return pc.hp <= 3 and threat >= 6

    def gw_option_plan(self, pc, kind, press, bind=False):
        pc.plan_press = press
        pc.plan_bind = bind
        if kind == "recover":
            plan = [(3, "recover")]
            if pc.disarmed:
                plan.insert(0, (1, "draw"))
            return plan
        plan = [(1, "draw")] if pc.disarmed else []
        plan.append((5, "strike_heavy") if kind == "heavy" else (3, "strike_light") if kind == "light"
                    else (4, "strike_standard"))
        if len(plan) < pc.dice:
            plan.append((2, "reposition") if pc.policy == "smart" else (2, "dash"))
        return plan[:pc.dice]

    def gw_options(self, pc):
        f = pc.footing
        opts = [("recover", 0)]
        if pc.weapon.wclass != "light" and f >= 1:
            opts += [("heavy", p) for p in range(0, min(2, f - 1) + 1)]
        if pc.weapon.wclass != "heavy" or f == 0:
            opts += [("standard", p) for p in range(0, min(2, f) + 1)]
        return opts

    def gw_plan(self, pc):
        f, m = pc.footing, self.fmode(pc)
        heavy_ok = pc.weapon.wclass != "light"
        at_will_rest = self.o.mm_at_will and pc.spell == "mm" and (pc.footing == 0 or pc.prone)
        if pc.spell and not (self.o.cast == "heavy" and self.total_f(pc) == 0) and not at_will_rest:
            pc.plan_press = 0
            act = {"any": 2, "light": 3, "heavy": 5, "late": 5}[self.o.cast]
            return [(act, "cast"), (4, "strike_standard")][:pc.dice]
        if m.startswith("fix_tempo_"):
            m = "smart"
        if m.startswith("fix_gw_"):
            rule = m[7:]
            if f <= int(rule[3]) or pc.prone:
                return self.gw_option_plan(pc, "recover", 0)
            if rule[0] == "L" and pc.weapon.wclass != "heavy":
                return self.gw_option_plan(pc, "light", max(0, min(int(rule[1]), f)))
            heavy = rule[0] == "H" and heavy_ok and f >= 1
            press = max(0, min(int(rule[1]), f - (1 if heavy else 0)))
            return self.gw_option_plan(pc, "heavy" if heavy else "standard", press)
        if m == "naive" or pc.policy == "simple":
            if f == 0 or pc.prone:
                return self.gw_option_plan(pc, "recover", 0)
            return self.gw_option_plan(pc, "heavy" if heavy_ok else "standard", 0)
        # smart heuristic
        visible_heavy = any(a >= 5 and g.active for a, g, c in (self.intent or []))
        if self.o.recover_mode == "either" and pc.hp <= 1 and pc.max_hp > 1 and f >= 2 and not pc.prone:
            return self.gw_option_plan(pc, "recover", 0, bind=True)
        if f == 0 or pc.prone or (f <= 1 and visible_heavy):
            return self.gw_option_plan(pc, "recover", 0)
        tg, tu = self.choose_target(pc)
        heavy = heavy_ok and f >= 2
        cost = 1 if heavy else 0
        press = 0
        if tu is not None:
            remaining = tu.gpool + tu.hp
            expected = self.WHARM[pc.weapon.wclass] + 1
            if remaining <= expected + 1 and f - cost >= 2:
                press = 1
            elif tg.kind == "captain" and f - cost >= 3:
                press = 1
        if not heavy_ok or (pc.weapon.wclass != "heavy" and not heavy):
            return self.gw_option_plan(pc, "standard", press)
        return self.gw_option_plan(pc, "heavy" if heavy else "standard", press)

    def lookahead_plan(self, pc):
        import copy
        options = self.gw_options(pc)
        seeds = [self.rng.random() for _ in range(self.o.rollouts)]
        best, best_score = options[0], -1.0
        for kind, press in options:
            score = 0.0
            for sd in seeds:
                clone = copy.deepcopy(self)
                clone.rng = random.Random(sd)
                clone.log_on = False
                clone.off = set(clone.off) | {"nolook"}
                cpc = next(p for p in clone.pcs if p.name == pc.name)
                clone._plans[pc.name] = clone.gw_option_plan(cpc, kind, press)
                new = []
                for a, g, c in clone._edice:
                    if not (clone.o.telegraph_heavy and a >= 5):
                        a = clone.d(4) if clone.o.telegraph_heavy else clone.d(6)
                    new.append((a, g, c))
                clone._edice = new
                outcome, deaths = clone.loop(resume=(clone._plans, clone._edice))
                score += (1.0 if outcome == "win" else 0.0) + 0.01 * cpc.hp + 0.001 * clone.total_f(cpc)
            if score > best_score:
                best, best_score = (kind, press), score
        return best

    # ---------- footwork tempo ----------
    def strike_entry(self, plan):
        for i, (a, x) in enumerate(plan):
            if x.startswith("strike"):
                return i, a, x
        return None, None, None

    def tempo_options(self, pc, plan):
        i, s, x = self.strike_entry(plan)
        if i is None:
            return [(None, None, 0)]
        heavy_cost = 1 if ("heavy" in x and self.o.heavy_cost) else 0
        budget = max(0, pc.footing - heavy_cost)
        heavies = [(a, g) for a, g, c in self._edice if a >= 5 and g.active and not c]
        opts = [(s, None, 0)]
        for t in range(s + 1, 7):
            cost = t - s
            if cost <= budget:
                for a, g in heavies:
                    if t > a or (t == a and self.o.monsters_first):
                        opts.append((t, g.alive_units[0].name, cost))
        for t in range(s - 1, max(0, s - 3), -1):
            cost = s - t
            if cost > budget:
                break
            opts.append((t, None, cost))
            for a, g in heavies:
                if t < a:
                    opts.append((t, g.alive_units[0].name, cost))
        for a, g in heavies:  # retarget without moving, if it already lands first
            if s < a or (s == a and not self.o.monsters_first):
                opts.append((s, g.alive_units[0].name, 0))
        return opts

    def tempo_punish(self, pc, plan):
        i, s, x = self.strike_entry(plan)
        if i is None:
            return (None, None, 0)
        heavy_cost = 1 if ("heavy" in x and self.o.heavy_cost) else 0
        heavies = sorted(((a, g) for a, g, c in self._edice if a >= 5 and g.active and not c), key=lambda x: x[0])
        if not heavies:
            return (s, None, 0)
        a, g = heavies[0]
        after = s > a or (s == a and self.o.monsters_first)
        if after:
            return (s, g.alive_units[0].name, 0)
        t = a if self.o.monsters_first else a + 1
        if t > 6:
            return (s, None, 0)
        cost = t - s
        if cost <= pc.footing - heavy_cost - 2:  # keep 1 to dodge with
            return (t, g.alive_units[0].name, cost)
        return (s, None, 0)

    def tempo_mixed(self, pc, plan):
        """Punish if I can afford a dodge, otherwise disrupt, otherwise stand still."""
        if pc.footing >= 3:
            return self.tempo_punish(pc, plan)
        return self.tempo_rule(pc, plan, 1)

    def tempo_rule(self, pc, plan, reserve):
        i, s, x = self.strike_entry(plan)
        if i is None:
            return (None, None, 0)
        heavy_cost = 1 if ("heavy" in x and self.o.heavy_cost) else 0
        heavies = sorted(((a, g) for a, g, c in self._edice if a >= 5 and g.active and not c), key=lambda x: x[0])
        if not heavies:
            return (s, None, 0)
        a, g = heavies[0]
        lands_first = s < a or (s == a and not self.o.monsters_first)
        if lands_first:
            return (s, g.alive_units[0].name, 0)
        t = a - 1
        cost = s - t
        if cost <= pc.footing - heavy_cost - reserve:
            return (t, g.alive_units[0].name, cost)
        return (s, None, 0)

    def apply_tempo(self, pc, plans, option):
        t, target, cost = option
        if t is None:
            return
        plan = list(plans[pc.name])
        i, s, x = self.strike_entry(plan)
        kind = x.split("_")[1].split("@")[0]
        pc.footing -= cost
        if target:
            pc.focus = next((u for g in self.groups for u in g.units if u.name == target), None)
            plan[i] = (t, f"strike_{kind}@focus")
        else:
            plan[i] = (t, x)
        plans[pc.name] = plan
        if cost or target:
            self.log(f"    {pc.name} FOOTWORK: strike moves {s}->{t} (cost {cost}){' at ' + target if target else ''}")

    def lookahead_tempo(self, pc, plans):
        import copy
        options = self.tempo_options(pc, plans[pc.name])
        if len(options) == 1:
            return options[0]
        seeds = [self.rng.random() for _ in range(self.o.rollouts)]
        best, best_score = options[0], -1.0
        for opt in options:
            score = 0.0
            for sd in seeds:
                clone = copy.deepcopy(self)
                clone.rng = random.Random(sd)
                clone.log_on = False
                clone.off = set(clone.off) | {"nolook"}
                cpc = next(p for p in clone.pcs if p.name == pc.name)
                clone.apply_tempo(cpc, clone._plans, opt)
                outcome, deaths = clone.loop(resume=(clone._plans, clone._edice))
                score += (1.0 if outcome == "win" else 0.0) + 0.01 * cpc.hp + 0.001 * clone.total_f(cpc)
            if score > best_score:
                best, best_score = opt, score
        return best

    def plan_pc(self, pc):
        if pc.out:
            return []
        if self.o.gw and pc.policy == "random":
            plan = self.plan_random(pc)
            pc.plan_press = self.rng.randint(0, min(2, pc.footing))
            return plan
        if self.o.gw:
            return self.gw_plan(pc)
        if pc.policy == "random":
            return self.plan_random(pc)
        if self.smart(pc, "retreat") and self.losing(pc):
            return [(6, "withdraw"), (2, "reposition")]
        if pc.footing == 0 or pc.prone:
            if pc.policy == "smart" and pc.spell and "timing" not in self.off:
                return [(2, "cast"), (2, "reposition")]
            plan = [(3, "recover")]
            if pc.disarmed:
                plan.insert(0, (1, "draw"))
            return plan
        plan = []
        if pc.spell:
            plan.append((2 if self.smart(pc, "timing") else 4, "cast"))
        if pc.disarmed:
            plan.append((1, "draw"))
        if pc.bleeding and pc.hp <= 5 and pc.dice - len(plan) >= 2:
            plan.append((2, "bind"))
        if (self.o.post and self.intent is not None and self.o.telegraph_heavy and self.fmode(pc) == "smart"
                and pc.footing <= 1 and any(x[1].active for x in self.intent) and not plan):
            return [(3, "recover")]
        if len(plan) < pc.dice and self.intent and self.smart(pc, "react"):
            heavy = [(a, g) for a, g, c in self.intent if a >= 5 and g.active and g.kind != "captain" or
                     (a >= 5 and g.kind == "captain" and not c and g.active)]
            attacks = [a for a, g, c in self.intent if a >= 2]
            if pc.footing <= 1 and not attacks and len(plan) == 0:
                return [(3, "recover")]
            if heavy and (self.o.disrupt or self.o.disrupt_full):
                a, g = min(heavy, key=lambda x: x[0])
                pc.focus = g.alive_units[0]
                if self.o.monsters_first:
                    act_ = a - 1  # must land before its act
                    kind = {3: "strike_light", 4: "strike_standard", 5: "strike_heavy"}.get(act_, "strike_standard")
                    if kind == "strike_light" and pc.weapon.wclass == "heavy":
                        kind = "strike_standard"
                    plan.append((act_ if kind != "strike_standard" else min(act_, 4), kind + "@focus"))
                else:
                    plan.append((4 if pc.weapon.wclass != "heavy" else 5, "strike_focus"))
        if len(plan) < pc.dice:
            g, u = self.choose_target(pc)
            if any(x.startswith("strike") for _, x in plan):
                pass
            elif pc.policy == "smart" and "timing" not in self.off and u is not None and u.hp <= 3:
                plan.append((4, "strike_standard"))  # finish it before it acts
            elif pc.weapon.wclass != "light" and not (self.o.heavy_cost and pc.policy == "smart" and pc.footing < 2):
                plan.append((5, "strike_heavy"))
            else:
                plan.append((4, "strike_standard"))
        if len(plan) < pc.dice:
            if pc.policy != "smart":
                plan.append((2, "dash"))
            elif not self.o.reposition_cost or self.fmode(pc) != "smart":
                plan.append((2, "reposition"))
            else:
                # smart pays for a position only when it is worth it
                groups = any(len(g.alive_units) > 1 for g in self.enemies()) or len(self.enemies()) > 1
                want_pos = not pc.position and (("wall" in self.terrain and groups) or "high" in self.terrain)
                flank_val = pc.cls == "thief"
                if pc.footing >= self.o.reposition_cost + 2 and (want_pos or flank_val):
                    plan.append((2, "reposition"))
                else:
                    plan.append((2, "dash"))
        return plan

    # ---------- morale & retreat ----------
    def morale(self):
        alive_groups = [g for g in self.groups if g.active]
        if not alive_groups:
            return
        if self.groups[0].kind == "wolf":
            figures = sum(len(g.alive_units) for g in alive_groups)
            check = False
            if figures < self.start_figures and "first" not in self.morale_checked:
                self.morale_checked.add("first")
                check = True
            if figures <= self.start_figures / 2 and "half" not in self.morale_checked:
                self.morale_checked.add("half")
                check = True
            if figures == 1:
                u = alive_groups[0].alive_units[0]
                if u.hp <= u.max_hp / 2 and not alive_groups[0].half_checked:
                    alive_groups[0].half_checked = True
                    check = True
            if check:
                ml = 6 if figures == 1 else 8
                r = self.d(6) + self.d(6)
                self.log(f"  wolf morale: {r} vs {ml} -> {'FLEE' if r > ml else 'hold'}")
                if r > ml:
                    for g in alive_groups:
                        g.fled = True
            return
        figures = sum(len(g.alive_units) for g in alive_groups)
        if "fad" in alive_groups[0].special:
            # Four Against Darkness morale: once, when more than half are lost
            # (or a lone monster has lost more than half its Wounds): d6, 1-3 they flee.
            lone = len(self.groups) == 1 and len(self.groups[0].units) == 1
            u = alive_groups[0].alive_units[0]
            lost = (u.hp < u.max_hp / 2) if lone else (figures < self.start_figures / 2)
            if lost and "fad" not in self.morale_checked and "nomorale" not in alive_groups[0].special:
                self.morale_checked.add("fad")
                r = self.d(6)
                self.log(f"  4AD morale: d6={r} -> {'FLEE' if r <= 3 else 'fight on'}")
                if r <= 3:
                    for g in alive_groups:
                        g.fled = True
            return
        had_captain = any(g.kind == "captain" for g in self.groups)
        cap_down = had_captain and not any(g.kind == "captain" and g.active for g in self.groups)
        triggers = []
        leader = next((g for g in alive_groups if g.kind == "captain"), None)
        base_ml = (leader.morale_score if leader else
                   alive_groups[0].morale_score if alive_groups[0].kind == "gen" else 8)
        if figures < self.start_figures and "first" not in self.morale_checked:
            triggers.append(("first", base_ml))
        if figures <= self.start_figures / 2 and "half" not in self.morale_checked:
            triggers.append(("half", base_ml))
        if alive_groups[0].kind == "gen" and figures == 1 and "lone" not in self.morale_checked:
            u = alive_groups[0].alive_units[0]
            if u.hp <= u.max_hp / 2:
                triggers.append(("lone", base_ml))
        if cap_down and "captain" not in self.morale_checked:
            triggers.append(("captain", 6))
        for key, ml in triggers:
            self.morale_checked.add(key)
            if ml >= 12:
                continue
            if self.hold_the_line:
                self.hold_the_line = False
                continue
            r = self.d(6) + self.d(6)
            self.log(f"  orc morale ({key}): {r} vs {ml} -> {'ROUT' if r > ml else 'hold'}")
            if r > ml:
                for g in alive_groups:
                    g.fled = True
                return

    def pc_retreat(self):
        if not self.any_enemy():
            return
        for pc in self.standing_pcs():
            if pc.policy == "random":
                want = pc.withdraw and self.rng.random() < 0.5
            else:
                want = pc.withdraw and self.losing(pc)
            if not want:
                continue
            res, txt = self.check(self.nb(pc, 'dex') if self.native else pc.DEX, 1)
            self.log(f"  {pc.name} retreats: DEX {pc.DEX}, {txt} -> {NAMES[res]}")
            if res >= COST:
                if res == COST:
                    self.hurt_pc(pc, 1, "parting graze")
                if not pc.out:
                    pc.out = "escaped"

    # ---------- surprise ----------
    def surprise(self):
        pc_surprised = self.d(6) <= 2
        foe_surprised = self.d(6) <= 2
        if pc_surprised:
            for pc in self.pcs:
                pc.footing = 0
            self.log("  The PCs are SURPRISED: Footing 0")
        elif foe_surprised:
            self.log("  The enemies are SURPRISED: free opening action")
            for g in self.groups:
                g.unaware = True
            for pc in self.pcs:
                if pc.policy == "smart" and pc.spell and "timing" not in self.off:
                    self.cast(pc)
                elif pc.policy == "random":
                    self.pc_act(pc, self.rng.choice(["strike_heavy", "strike_standard", "reposition", "dash"]))
                else:
                    self.pc_strike(pc, "standard" if pc.weapon.wclass == "light" else "heavy", opening=True)
                pc.struck = False
            for g in self.groups:
                g.unaware = False

    # ---------- main loop ----------
    def run(self, max_rounds=40):
        for pc in self.pcs:
            pc.setup(self.solo, light_bonus=True)
            self.log(f"{pc.name} ({pc.cls}, {pc.policy}) STR {pc.STR} DEX {pc.DEX} CON {pc.CON} HP {pc.hp} "
                     f"Armour {pc.armour} {pc.weapon.name} Footing {pc.footing}/{pc.max_footing}"
                     f"{' spell ' + pc.spell if pc.spell else ''}")
        self.log("vs " + "; ".join(f"{g.name}: " + ", ".join(f"{u.name} {u.hp}hp" for u in g.units)
                                   for g in self.groups) + f" | terrain {sorted(self.terrain) or 'open'}")
        if self.o.gw:
            for pc in self.pcs:
                w = {"fighter": 3, "cleric": 3, "thief": 2, "magic-user": 2}[pc.cls]
                w += (1 if pc.CON >= 13 else -1 if pc.CON <= 8 else 0) + self.o.pc_wounds + (pc.level - 1) // 3
                pc.hp = pc.max_hp = max(1, w)
                if pc.fad_life:
                    pc.hp = pc.max_hp = (pc.fad_life + 1) // 2
        if not self.o.no_surprise:
            self.surprise()
        return self.loop(max_rounds)

    # ---------- round structure (split so the look-ahead player can resume mid-round) ----------
    def begin_round(self):
        self.round += 1
        self.arrive_reinforcements()
        self.war_cry = 0
        self.aid_dice = []
        for pc in self.pcs:
            pc.struck = pc.attacked = pc.setup_pending = pc.hurt = pc.withdraw = pc.harmed = False
            pc.flank_target, pc.cleave = None, 0
        for g in self.groups:
            g.temp_guard = 0
            g.hit = False
            g.exposed = False
        edice = self.enemy_dice()
        self.intent = ([x for x in edice if x[0] >= 5] if self.o.telegraph_heavy else edice) \
            if (self.o.telegraph or self.o.telegraph_heavy) else None
        self._edice = edice
        plans = {pc.name: self.plan_pc(pc) for pc in self.pcs}
        self._plans = plans
        if self.o.gw and self.o.rollouts and "nolook" not in self.off and not self.o.tempo:
            for pc in self.pcs:
                if pc.policy == "smart" and not pc.out and self.fmode(pc) == "smart" and not pc.spell:
                    kind, press = self.lookahead_plan(pc)
                    plans[pc.name] = self.gw_option_plan(pc, kind, press)
                    self.log(f"    {pc.name} LOOK-AHEAD: {kind}, press {press}")
        if self.o.tempo:
            for pc in self.pcs:
                if pc.out or pc.policy != "smart":
                    continue
                m = self.fmode(pc)
                if m == "fix_tempo_T0":
                    continue
                if m == "fix_tempo_T2":
                    opt = self.tempo_rule(pc, plans[pc.name], 0)
                elif m == "fix_tempo_T3":
                    opt = self.tempo_punish(pc, plans[pc.name])
                elif m == "smart" and self.o.punish and not (self.o.rollouts and "nolook" not in self.off):
                    opt = self.tempo_mixed(pc, plans[pc.name])
                elif m == "smart" and self.o.rollouts and "nolook" not in self.off:
                    opt = self.lookahead_tempo(pc, plans)
                else:
                    opt = self.tempo_rule(pc, plans[pc.name], 1)
                self.apply_tempo(pc, plans, opt)
        if self.o.stance:
            for pc in self.pcs:
                self.set_stance(pc, plans[pc.name])
        self.log(f"\n-- Round {self.round}: " + "; ".join(
            f"{p.name} HP {p.hp} F {p.footing}{' ' + p.out if p.out else ''} {plans[p.name]}" for p in self.pcs)
            + " | enemies " + ", ".join(f"{g.name}{'(cmd)' if c else ''}:{a}" for a, g, c in edice))
        return plans, edice

    def play_round(self, plans, edice):
        """Resolve acts 1-6 and the end of the round. Returns False when the fight is over."""
        for act in range(1, 7):
            self.cur_act = act
            if not self.o.monsters_first:
                for pc in self.pcs:
                    for a, action in plans[pc.name]:
                        if a == act:
                            self.pc_act(pc, action)
            for a, g, cmd in edice:
                if a == act:
                    self.enemy_act(g, act, cmd)
                    for pc in self.standing_pcs():
                        if pc.setup_pending and self.any_enemy():
                            pc.setup_pending = False
                            self.pc_strike(pc, "standard")
            if self.o.monsters_first:
                for pc in self.pcs:
                    for a, action in plans[pc.name]:
                        if a == act:
                            self.pc_act(pc, action)
            if not self.standing_pcs() or not self.any_enemy():
                return False
        self.morale()
        self.pc_retreat()
        for g in self.groups:
            for u in g.alive_units:
                if u.bleeding and g.active:
                    self.hurt_unit(u, 1, "bleeding")
        for pc in self.standing_pcs():
            if pc.bleeding:
                if self.o.gw:
                    self.harm_pc(pc, 1, "bleeding")
                else:
                    self.hurt_pc(pc, 1, "bleeding")
            if pc.guts_timer:
                pc.guts_timer -= 1
                if pc.guts_timer == 0 and not pc.out:
                    pc.out = "dead"
            pc.footing = min(pc.footing, pc.max_footing)
            pc.guard_c = pc.press_c = 0
        return bool(self.standing_pcs()) and self.any_enemy()

    def loop(self, max_rounds=40, resume=None):
        if resume is not None:
            if not self.play_round(*resume):
                return self.finish()
        while self.round < max_rounds and self.standing_pcs() and self.any_enemy():
            plans, edice = self.begin_round()
            if not self.play_round(plans, edice):
                break
        return self.finish()

    def finish(self):
        alive_enemies = self.any_enemy()
        fighting = [p for p in self.pcs if not p.out]
        deaths = 0
        for pc in self.pcs:
            if pc.out == "dead" or pc.guts_timer:
                deaths += 1
            elif pc.out == "dying":
                deaths += 0.5 if (fighting and not alive_enemies) else 1
            elif pc.out == "stable":
                deaths += 0 if (fighting and not alive_enemies) else 0.5
        if fighting and not alive_enemies:
            outcome = "win"
        elif any(p.out == "escaped" for p in self.pcs) and deaths < len(self.pcs):
            outcome = "escaped"
        elif not fighting:
            outcome = "loss"
        else:
            outcome = "stalemate"
        self.log(f"\n== OUTCOME: {outcome} after {self.round} rounds; expected deaths {deaths}")
        return outcome, deaths

# ---------------- builds & enemies ----------------
WEAPONS = {
    "sword": Weapon("sword", 8, "standard", "slashing"),
    "mace": Weapon("mace", 8, "standard", "bludgeoning"),
    "greatsword": Weapon("greatsword", 10, "heavy", "slashing"),
    "short sword": Weapon("short sword", 6, "light", "slashing"),
    "dagger": Weapon("dagger", 6, "light", "piercing"),
}
BUILDS = {
    "fighter-leather": ("Fighter, leather+shield", "fighter", 8, "STR", "sword", 3, "light"),
    "fighter": ("Fighter, chain+shield", "fighter", 8, "STR", "sword", 5, "medium"),
    "fighter-plate": ("Fighter, plate+shield", "fighter", 8, "STR", "sword", 7, "plate"),
    "greatsword": ("Fighter, greatsword, chain", "fighter", 8, "STR", "greatsword", 4, "medium"),
    "cleric": ("Cleric, mace, chain+shield", "cleric", 6, None, "mace", 5, "medium"),
    "thief": ("Thief, short sword, leather", "thief", 4, "DEX", "short sword", 2, "light"),
    "mu": ("Magic-user, dagger (Sleep)", "magic-user", 4, None, "dagger", 0, "none"),
}


def roll3d6(rng):
    return sum(rng.randint(1, 6) for _ in range(3))


def make_pc(rng, key, policy, name="PC", hp_mode="max", spell=None, level=1):
    _, cls, hd, prime, weapon, armour, kind = BUILDS[key]
    s = {"STR": roll3d6(rng), "DEX": roll3d6(rng), "CON": roll3d6(rng)}
    if prime:
        s[prime] = max(s[prime], 13)
    hp = max(1, (hd if hp_mode == "max" else rng.randint(1, hd)) + BX_MOD[s["CON"]])
    pc = PC(name, cls, s["STR"], s["DEX"], s["CON"], hp, WEAPONS[weapon], armour, kind, policy=policy, level=level)
    if cls == "magic-user":
        if spell is None:
            spell = "sleep" if policy != "random" else rng.choice(["sleep", "mm"])
        pc.spell = spell
        pc.spell_queue = ["mm"] * (0 if level < 4 else 1 if level < 7 else 2)
    return pc


OGRE_HARM = [2]
OGRE_DICE = [1]


# name: (threat, armour, guard, wound_hd, harm, dice, larger, dtype, morale, smart, special, block)
MONSTERS = {
    "goblins": (0, 3, 1, 1, 1, 1, False, "slashing", 7, False, (),
                {1: ("guard",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "bandits": (1, 3, 1, 1, 1, 1, False, "slashing", 8, True, (),
                {1: ("guard",), 2: ("flank",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("flee_if_hurt",)}),
    "bear": (4, 3, 0, 4, 2, 2, True, "slashing", 7, False, (),
             {1: ("cry",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "spiders": (2, 2, 1, 2, 2, 1, False, "piercing", 7, False, (),
                {1: ("guard",), 2: ("web",), 3: ("light",), 4: ("std",), 5: ("heavy", "poison"), 6: ("finisher",)}),
    "skeletons": (1, 2, 1, 1, 1, 1, False, "slashing", 12, False, ("undead",),
                  {1: ("guard",), 2: ("reassemble",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("finisher",)}),
    "ghouls": (2, 3, 1, 2, 2, 1, False, "slashing", 9, False, ("undead",),
               {1: ("guard", "pos"), 2: ("harry",), 3: ("light", "paralyse"), 4: ("std", "paralyse"),
                5: ("prey",), 6: ("finisher",)}),
    "wraith": (4, 6, 2, 4, 1, 1, False, "slashing", 12, True, ("undead",),
               {1: ("guard", "pos"), 2: ("dread",), 3: ("light", "drain1"), 4: ("std", "drain1"),
                5: ("heavy", "drain2"), 6: ("finisher",)}),
    "owlbear": (5, 4, 0, 5, 3, 2, True, "slashing", 9, False, (),
                {1: ("cry",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "rats": (0, 2, 1, 1, 1, 1, False, "piercing", 8, False, (),
             {1: ("guard", "pos"), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "bats": (2, 3, 2, 2, 1, 1, False, "piercing", 8, False, (),
             {1: ("guard", "pos"), 2: ("harry",), 3: ("light",), 4: ("std",), 5: ("heavy", "bleed"), 6: ("flee_if_hurt",)}),
    "archers": (1, 2, 1, 1, 1, 1, False, "piercing", 12, False, ("undead",),
                {1: ("guard",), 2: ("web",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "boars": (3, 2, 0, 3, 2, 1, False, "piercing", 9, False, (),
              {1: ("cry",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "bleed"), 6: ("finisher",)}),
    "scorpions": (4, 6, 1, 4, 3, 2, True, "piercing", 11, False, (),
                  {1: ("cry",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "poison"), 6: ("finisher",)}),
    "grizzly": (5, 3, 0, 5, 3, 2, True, "slashing", 8, False, (),
                {1: ("cry",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "guards": (1, 4, 1, 1, 1, 1, False, "piercing", 8, True, ("guard",),
               {1: ("guard",), 2: ("flank",), 3: ("light",), 4: ("std",), 5: ("pack", "held"), 6: ("standfast",)}),
    "harpies": (3, 2, 2, 3, 2, 1, False, "slashing", 7, True, (),
                {1: ("guard",), 2: ("song",), 3: ("light",), 4: ("std",), 5: ("heavy", "prone"), 6: ("flee_if_hurt",)}),
}


def make_generic(rng, enemy, n):
    t, ar, gd, whd, harm, dice, larger, dtype, ml, smart, special, block = MONSTERS[enemy]
    base = enemy.rstrip("s").capitalize()
    units = [Unit(f"{base}{i + 1}", 1, hd=whd) for i in range(n)]
    size = 1 if n <= 3 else 2
    groups = []
    for i in range(0, n, size):
        us = units[i:i + size]
        groups.append(Group("gen", "+".join(u.name for u in us), us, threat=t, armour=ar, guard=gd, dmg=6,
                            dtype=dtype, harm=harm, dice=dice, larger=larger, block=block, morale_score=ml,
                            smart_enemy=smart, special=frozenset(special)))
    return groups


WARDEN_ARMOUR = [4]


def make_enemies(rng, enemy, n):
    if enemy == "guards":
        groups = []
        for i in range(0, n, 3):
            groups += make_generic(rng, "guards", min(3, n - i))
        for j, g in enumerate(groups):
            g.name = f"Guards{j + 1}"
        groups.append(Group("captain", "Guard Captain", [Unit("Guard Captain", 1, hd=3)], threat=3, armour=WARDEN_ARMOUR[0], guard=2,
                            dmg=8, dtype="slashing", dice=2, harm=2, morale_score=9, smart_enemy=True,
                            special=frozenset({"warden"})))
        return groups
    if enemy in MONSTERS:
        return make_generic(rng, enemy, n)
    if enemy == "ogres":
        return [Group("ogre", f"Ogre{i + 1}", [Unit(f"Ogre{i + 1}", sum(rng.randint(1, 8) for _ in range(4)) + 1, hd=4)],
                      threat=4, armour=4, guard=1, dmg=10, dtype="bludgeoning", harm=OGRE_HARM[0], larger=True,
                      dice=OGRE_DICE[0])
                for i in range(n)]
    if enemy == "wolves":
        size = 1 if n <= 3 else 2
        groups, i = [], 0
        while i < n:
            k = min(size, n - i)
            units = [Unit(f"Wolf{j + 1}", rng.randint(1, 8) + rng.randint(1, 8) + 2, hd=3) for j in range(i, i + k)]
            groups.append(Group("wolf", "+".join(u.name for u in units), units,
                                threat=2, armour=2, guard=2, dmg=6, dtype="piercing"))
            i += k
        return groups
    groups, i = [], 0
    while i < n:
        k = min(3, n - i)
        groups.append(Group("orc", f"Squad{len(groups) + 1}",
                            [Unit(f"Orc{j + 1}", rng.randint(1, 8), hd=1) for j in range(i, i + k)],
                            threat=1, armour=3, guard=0, dmg=6, dtype="slashing"))
        i += k
    groups.append(Group("captain", "Captain", [Unit("Captain", rng.randint(1, 8) + rng.randint(1, 8), hd=2)],
                        threat=2, armour=3, guard=1, dmg=8, dtype="slashing", dice=2, harm=2))
    return groups


def run_fight(rng, keys, policy, a, enemy, count, spell=None, level=1):
    pcs = [make_pc(rng, k, policy, f"{k}{i + 1}", a.hp, spell, level) for i, k in enumerate(keys)]
    f = Fight(pcs, make_enemies(rng, enemy, count), rng, a)
    outcome, deaths = f.run()
    return {"outcome": outcome, "deaths": deaths, "rounds": f.round}


def host_pcs(a, level, rng, policy="smart"):
    """The PCs a bestiary study fights with: a BX solo fighter, a 4AD party of four, or a Kal-Arath warrior."""
    if a.bestiary_host == "fad":
        return fad_party(level, policy, a)
    if a.bestiary_host == "kal":
        return kal_party(a, level)
    return [make_pc(rng, "fighter", policy, "fighter1", a.hp, None, level)]


def host_fight(rng, a, enemy, count, level):
    groups = make_enemies(rng, enemy, count)
    if a.bestiary_host == "fad" and enemy in LONE_MONSTERS:
        # A monster that fights alone, against a party: Wounds x M, +D action dice (the 4AD bestiary rule)
        m, d = a.party_boss.split(":")
        mult, plus = (len(FAD_PARTY) if m == "n" else int(m)), int(d)
        for g in groups:
            g.dice += plus
            for u in g.units:
                base = (2 * u.hd - 1 if a.big_monsters else u.hd) + (1 if g.kind == "captain" else 0)
                u.fixed_wounds = max(1, base + a.mon_wounds) * mult
    f = Fight(host_pcs(a, level, rng), groups, rng, a)
    outcome, deaths = f.run()
    return {"outcome": outcome, "deaths": deaths, "rounds": f.round}


LONE_MONSTERS = {"ogres", "bear", "owlbear", "wraith", "scorpions", "grizzly"}
HOST_LEVELS = {"bx": (1, 4, 7), "fad": (1, 3, 5), "kal": (1, 3, 5)}
HOST_ENCOUNTERS = {
    "bx": [("goblins", 4), ("bandits", 3), ("orcs", 3), ("ogres", 1), ("wolves", 2), ("bear", 1),
           ("spiders", 2), ("skeletons", 4), ("ghouls", 2), ("wraith", 1), ("owlbear", 1), ("harpies", 2),
           ("guards", 2), ("rats", 6), ("bats", 2), ("archers", 3), ("boars", 1), ("scorpions", 1), ("grizzly", 1)],
    "fad": [("goblins", 8), ("bandits", 6), ("orcs", 5), ("ogres", 1), ("wolves", 4), ("bear", 1),
            ("spiders", 3), ("skeletons", 6), ("ghouls", 4), ("wraith", 1), ("owlbear", 1), ("harpies", 3),
            ("guards", 4), ("rats", 10), ("bats", 5), ("archers", 5), ("boars", 3), ("scorpions", 1), ("grizzly", 1)],
}
HOST_ENCOUNTERS["kal"] = HOST_ENCOUNTERS["bx"]


def rates(res):
    n = len(res)
    return (sum(r["outcome"] == "win" for r in res) / n,
            sum(r["outcome"] == "escaped" for r in res) / n,
            sum(r["deaths"] for r in res) / n)


# ---------------- Four Against Darkness connector ----------------
# 4AD party: (key, CQ class, weapon, Armour, armour kind, life base, attack bonus(L), defense bonus(L))
FAD_CLASSES = {
    "warrior": ("fighter", "sword", 3, "light", 6, lambda L: L, lambda L: 0),
    "cleric": ("cleric", "mace", 3, "light", 4, lambda L: L // 2, lambda L: 0),
    "rogue": ("thief", "short sword", 2, "light", 3, lambda L: 0, lambda L: L),
    "wizard": ("magic-user", "dagger", 0, "none", 2, lambda L: 0, lambda L: 0),
}
FAD_PARTY = list(FAD_CLASSES)      # who's in the party: --fad-party
FAD_TEMPLATES = {
    "vermin": {1: ("guard",), 2: ("harry",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)},
    "minion": {1: ("guard",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)},
    "monster": {1: ("guard", "pos"), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("finisher",)},
    "big": {1: ("cry",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)},
}
# Encounters a level-1 party meets: (label, kind, L, count or life, attacks, larger, extra harm)
FAD_ENCOUNTERS = [
    ("6 L1 vermin", "vermin", 1, 6, 1, False, 0),
    ("4 L2 vermin", "vermin", 2, 4, 1, False, 0),
    ("5 L3 minions", "minion", 3, 5, 1, False, 0),
    ("4 L4 minions", "minion", 4, 4, 1, False, 0),
    ("6 L4 minions", "minion", 4, 6, 1, False, 0),
    ("L4 weird, 4 life", "weird", 4, 4, 1, False, 0),
    ("L5 weird, 4 life, 2 att", "weird", 5, 4, 2, False, 0),
    ("L5 boss, 6 life, big", "boss", 5, 6, 1, True, 1),
    ("L5 boss, 6 life, 3 att", "boss", 5, 6, 3, False, 0),
    ("L6 boss, 5 life, 2 att", "boss", 6, 5, 2, False, 0),
]


def fad_party(level, policy="smart", o=None):
    pcs = []
    for key, (cls, wpn, armour, kind, base, atk, dfn) in ((k, FAD_CLASSES[k]) for k in FAD_PARTY):
        pc = PC(key.capitalize(), cls, 12, 12, 12, 1, WEAPONS[wpn], armour, kind, policy=policy, level=1)
        pc.fad_level, pc.fad_life = level, base + level
        pc.atk_bonus, pc.def_bonus = atk(level), dfn(level)
        if o is not None and o.dice == "2d6":
            conv = (lambda b: -(-b // 2)) if o.d6_fad == "half" else (lambda b: b)
            b = o.d6_fad_base
            pc.native = {"atk": b + conv(atk(level)), "def": b + conv(dfn(level)), "death": b, "dex": b}
        pcs.append(pc)
    return pcs


def fad_convert(o, kind, L, n, attacks, larger, extra):
    """4AD stat line -> Close Quarters groups, using the connector's formulas."""
    minor = kind in ("vermin", "minion")
    threat = max(0, L + (o.fad_minor_threat if minor else o.fad_major_threat))
    armour = max(0, L + o.fad_armour)
    guard = 0 if kind == "vermin" else 1 if minor else o.fad_major_guard
    harm = min(3, (1 if minor else o.fad_major_harm) + (1 if larger else 0) + extra)
    block = FAD_TEMPLATES["big" if larger else "monster" if not minor else kind]
    special = frozenset({"fad"})
    if minor:
        units = [Unit(f"{kind}{i + 1}", 1, hd=1) for i in range(n)]
        size = 1 if n <= 3 else 2
        return [Group("gen", "+".join(u.name for u in units[i:i + size]), units[i:i + size], threat=threat,
                      armour=armour, guard=guard, dmg=6, dtype="slashing", harm=harm, dice=1, block=block,
                      special=special) for i in range(0, n, size)]
    wounds = max(1, round(n * o.fad_life_mult))
    u = Unit(kind.capitalize(), wounds, hd=1)
    u.fixed_wounds = wounds
    return [Group("gen", kind.capitalize(), [u], threat=threat, armour=armour, guard=guard, dmg=6,
                  dtype="bludgeoning" if larger else "slashing", harm=harm, dice=attacks * o.fad_dice_mult + o.fad_dice_plus + (o.fad_big_dice if larger else 0),
                  larger=larger,
                  block=block, special=special)]


def fad_native(rng, level, kind, L, n, attacks, larger, extra):
    """The same encounter under plain Four Against Darkness combat (no spells, no items)."""
    def d6x():
        r = t = rng.randint(1, 6)
        while r == 6:
            r = rng.randint(1, 6)
            t += r
        return t
    party = []
    for key, (cls, wpn, armour, akind, base, atk, dfn) in ((k, FAD_CLASSES[k]) for k in FAD_PARTY):
        light_wpn = wpn in ("dagger", "short sword")
        dbonus = {"warrior": 2, "cleric": 2, "rogue": 1, "wizard": 0}[key] + dfn(level)
        party.append({"key": key, "life": base + level, "atk": atk(level) - (1 if light_wpn else 0), "def": dbonus})
    minor = kind in ("vermin", "minion")
    foes, life, lvl = (n, 0, L) if minor else (1, n, L)
    start = foes if minor else life
    morale_done, rounds = False, 0
    while rounds < 40:
        rounds += 1
        for pc in [p for p in party if p["life"] > 0]:
            if (minor and foes <= 0) or (not minor and life <= 0):
                break
            roll = rng.randint(1, 6)
            if roll == 1:
                continue
            if roll == 6:
                roll += d6x()
            bonus = pc["atk"] + (level if pc["key"] == "rogue" and minor and foes > len(party) else 0)
            total = roll + bonus
            if minor:
                foes -= total // lvl
            elif total >= lvl:
                life -= 1
                if life <= start / 2 and lvl == L:
                    lvl = L - 1
        if (minor and foes <= 0) or (not minor and life <= 0):
            return "win", sum(p["life"] <= 0 for p in party), rounds
        if not morale_done and ((minor and foes < start / 2) or (not minor and life <= start / 2)):
            morale_done = True
            if rng.randint(1, 6) <= 3:
                return "win", sum(p["life"] <= 0 for p in party), rounds
        for _ in range(foes if minor else attacks):
            alive = [p for p in party if p["life"] > 0]
            if not alive:
                break
            pc = rng.choice(alive)
            r = rng.randint(1, 6)
            if r != 6 and (r == 1 or r + pc["def"] <= lvl):
                pc["life"] -= 1 + (0 if minor else extra)
        if all(p["life"] <= 0 for p in party):
            return "loss", 4, rounds
    return "draw", sum(p["life"] <= 0 for p in party), rounds


# ---------------- Kal-Arath connector ----------------
# Test enemies, shaped like Kal-Arath stat lines (not copied from the book):
# (label, count, HP dice, armour, damage "d"/"n"/"a" (light/normal/heavy), attacks per round, morale)
KAL_ENCOUNTERS = [
    ("3 d6-HP beasts", 3, 1, 0, "n", 1, 6),
    ("2 thugs, 2d6, armour 1", 2, 2, 1, "n", 1, 8),
    ("2 wolves, 2d6, 2 attacks", 2, 2, 0, "n", 2, 8),
    ("duelist, 3d6, armour 2, 2 att", 1, 3, 2, "n", 2, 8),
    ("big beast, 4d6, armour 1", 1, 4, 1, "n", 1, 6),
    ("champion, 5d6, armour 2, heavy x2", 1, 5, 2, "a", 2, 10),
]
# A starting Kal-Arath warrior: STR +2, TOU +1, AGI +1; medium armour (2), sword.
KAL_PC = {"STR": 2, "TOU": 1, "AGI": 1, "armour": 2, "weapon": "n"}


def kal_dmg(rng, kind):
    def d():
        r = rng.randint(1, 6)
        return r + (rng.randint(1, 6) if r == 6 else 0)    # explodes once
    if kind == "d":
        return min(d(), d())
    if kind == "a":
        return max(d(), d())
    return d()


def kal_native(rng, level, n, hd, armour, dmg, attacks, morale, hp_rule="roll"):
    """Plain Kal-Arath combat for one PC (no skills, fate points or level modifiers)."""
    pc = KAL_PC
    hp = (6 if hp_rule == "max" else rng.randint(1, 6)) + pc["TOU"] + sum(rng.randint(1, 6) for _ in range(level - 1))
    foes = [sum(rng.randint(1, 6) for _ in range(hd)) for _ in range(n)]
    maxhp = foes[:]
    checked, rounds = False, 0
    while rounds < 30:
        rounds += 1
        alive = [i for i, f in enumerate(foes) if f > 0]
        t = min(alive, key=lambda i: foes[i])
        if rng.randint(1, 6) + rng.randint(1, 6) + pc["STR"] >= 8:
            dealt = max(0, kal_dmg(rng, pc["weapon"]) - armour)
            foes[t] -= dealt
            if foes[t] > 0 and dealt >= maxhp[t] / 2 and rng.randint(1, 6) + rng.randint(1, 6) > morale:
                return "win", 0, rounds
        alive = [i for i, f in enumerate(foes) if f > 0]
        if not alive:
            return "win", 0, rounds
        if not checked and len(alive) <= n / 2 and n > 1:
            checked = True
            if rng.randint(1, 6) + rng.randint(1, 6) > morale:
                return "win", 0, rounds
        for _ in alive:
            for _ in range(attacks):
                if rng.randint(1, 6) + rng.randint(1, 6) + pc["AGI"] < 8:
                    hp -= max(0, kal_dmg(rng, dmg) - pc["armour"])
        if hp <= 0:
            return "loss", 1, rounds
    return "draw", 0, rounds


def kal_party(o, level):
    pcd = KAL_PC
    tn = lambda stat: 10 + o.kal_stat_mult * stat
    pc = PC("Warrior", "fighter", tn(pcd["AGI"]), tn(pcd["AGI"]), tn(pcd["TOU"]), 1, WEAPONS["sword"],
            0, "medium", policy="smart", level=1)
    pc.atk_bonus = tn(pcd["STR"]) - tn(pcd["AGI"]) + o.kal_level_tn * (level - 1)
    pc.def_bonus = o.kal_level_tn * (level - 1)
    hp = 3.5 + pcd["TOU"] + 3.5 * (level - 1)        # average Kal-Arath HP
    if o.kal_hp == "max":
        hp = 6 + pcd["TOU"] + 3.5 * (level - 1)
    pc.fad_life = round(hp)
    pc.footing_base = 3 + (level - 1) // 3 + (pcd["armour"] if o.kal_armour_footing else 0)
    if o.dice == "2d6":
        sh = o.d6_kal_shift
        pc.native = {"atk": pcd["STR"] + sh, "def": pcd["AGI"] + sh, "death": pcd["TOU"] + sh, "dex": pcd["AGI"] + sh}
    pc.no_armour_footing = True
    if not o.kal_armour_footing:
        pc.armour = pcd["armour"]
    return [pc]


def kal_convert(o, n, hd, armour, dmg, attacks, morale):
    harm = {"d": o.kal_harm - 1, "n": o.kal_harm, "a": o.kal_harm + 1}[dmg]
    units = [Unit(f"Foe{i + 1}", 1, hd=hd) for i in range(n)]
    for u in units:
        u.fixed_wounds = max(1, o.kal_wounds_mult * hd - 1 + o.kal_wounds_armour * armour)
    size = 1 if n <= 3 else 2
    threat = hd
    if o.dice == "2d6" and o.d6_kal_threat == "down":
        threat = 2 * (hd // 2)          # so that half() gives n // 2
    return [Group("gen", "+".join(u.name for u in units[i:i + size]), units[i:i + size], threat=threat,
                  armour=(2 * (armour // 2) if o.dice == "2d6" and o.d6_kal_armour == "half"
                          else o.kal_armour_base + armour * o.kal_armour_mult), guard=armour if o.kal_guard else 0, dmg=6,
                  dtype="slashing", harm=max(1, harm), dice=attacks + o.kal_dice_plus + (o.kal_big_dice if hd >= 4 else 0), block=FAD_TEMPLATES["monster"],
                  morale_score=morale) for i in range(0, n, size)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--build", default="fighter-leather")
    ap.add_argument("--policy", choices=["random", "simple", "smart"], default="smart")
    ap.add_argument("--d6-base", type=int, default=9, help="2d6: bonus = (TN - this) / 2")
    ap.add_argument("--d6-margin", type=int, default=1, help="2d6: +1 harm per this many points over the target")
    ap.add_argument("--d6-mod", choices=["bx", "half"], default="half", help="2d6: ability bonus = BX table or (score-10)/2")
    ap.add_argument("--d6-round", choices=["up", "down"], default="up", help="2d6: halving Armour/Threat/snags rounds up or down")
    ap.add_argument("--d6-lvl", type=int, default=4, help="2d6: fighters +1 per this many levels (others slower)")
    ap.add_argument("--d6-fad", choices=["half", "full"], default="half", help="2d6: 4AD class bonus halved or 1:1")
    ap.add_argument("--d6-fad-base", type=int, default=1, help="2d6: 4AD base bonus")
    ap.add_argument("--d6-kal-threat", choices=["up", "down"], default="down", help="2d6: Kal-Arath Threat = HP dice / 2, rounded up or down")
    ap.add_argument("--d6-kal-armour", choices=["same", "half"], default="half", help="2d6: Kal-Arath Armour = armour or armour / 2")
    ap.add_argument("--d6-kal-shift", type=int, default=-1, help="2d6: Kal-Arath bonus = stat + this")
    ap.add_argument("--d6-target", type=int, default=7, help="2d6: total for a success")
    ap.add_argument("--d6-cost", type=int, default=1, help="2d6: how many totals below the target are 'at a cost'")
    ap.add_argument("--dice", choices=["d20", "2d6", "2d6conv"], default="d20", help="core resolution: 2d6 is the current core (--v06 sets it); d20 is the old one")
    ap.add_argument("--smart-off", default="", help="comma list: terrain,target,footing,retreat,timing,coin")
    ap.add_argument("--bold", action="store_true", help="smart flips the coin for Deathblows")
    ap.add_argument("--compare", type=int, default=0)
    ap.add_argument("--ablate", type=int, default=0)
    ap.add_argument("--enemy", choices=["wolves", "orcs", "ogres"] + list(MONSTERS), default="wolves")
    ap.add_argument("--overflow", action="store_true", help="harm left over after a kill carries to the next squad member")
    ap.add_argument("--budget", type=int, default=0, help="largest group a solo fighter beats 80%% of the time")
    ap.add_argument("--fad", type=int, default=0, help="Four Against Darkness connector study, N fights per cell")
    ap.add_argument("--fad-level", type=int, default=1)
    ap.add_argument("--fad-show", type=int, default=-1, help="narrate one connector fight: index into FAD_ENCOUNTERS")
    ap.add_argument("--fad-minor-threat", type=int, default=-3, help="vermin/minion Threat = L + this")
    ap.add_argument("--fad-major-threat", type=int, default=0, help="weird/boss Threat = L + this")
    ap.add_argument("--fad-armour", type=int, default=0, help="Armour = L + this")
    ap.add_argument("--fad-dice-mult", type=int, default=1)
    ap.add_argument("--fad-dice-plus", type=int, default=1)
    ap.add_argument("--fad-big-dice", type=int, default=1)
    ap.add_argument("--fad-major-guard", type=int, default=2)
    ap.add_argument("--fad-major-harm", type=int, default=2)
    ap.add_argument("--fad-life-mult", type=float, default=4.0, help="weird/boss Wounds = life x this")
    ap.add_argument("--bestiary-host", choices=["bx", "fad", "kal"], default="bx",
                    help="--bestiary / --budget: fight with a BX fighter, a 4AD party or a Kal-Arath warrior")
    ap.add_argument("--warden-armour", type=int, default=4, help="guard captain's Armour (d20 scale; halved on 2d6)")
    ap.add_argument("--cast", choices=["any", "light", "heavy", "late", "none"], default="any",
                    help="spell timing: any act (Act 2), like a Light Strike (Act 3), or like a Heavy Strike "
                         "(Act 5, 1 Footing, spoiled by any harm earlier in the round)")
    ap.add_argument("--mm-at-will", action="store_true", help="Magic Missile can be cast every round")
    ap.add_argument("--mm-harm", type=int, default=1, help="harm per at-will missile")
    ap.add_argument("--mu-spell", choices=["sleep", "mm"], default=None,
                    help="--levels: the magic-user's first spell (default Sleep)")
    ap.add_argument("--reinforce-calls", type=int, default=2, help="guard captain: calls for reinforcements per fight")
    ap.add_argument("--reinforce-delay", type=int, default=2, help="guard captain: reinforcements arrive this many rounds later")
    ap.add_argument("--reinforce-size", type=int, default=2, help="guard captain: guards per call")
    ap.add_argument("--fad-party", default="warrior,cleric,rogue,wizard", help="4AD party: comma-separated classes")
    ap.add_argument("--party-boss", default="n:2", help="4AD bestiary: a lone monster gets Wounds x M and +D action dice (M:D; M=n is the party size)")
    ap.add_argument("--kal", type=int, default=0, help="Kal-Arath connector study, N fights per cell")
    ap.add_argument("--kal-level", type=int, default=1)
    ap.add_argument("--kal-hp", choices=["roll", "max"], default="roll")
    ap.add_argument("--kal-stat-mult", type=int, default=2, help="TN = 10 + this x stat")
    ap.add_argument("--kal-level-tn", type=int, default=2, help="TN + this per level above 1")
    ap.add_argument("--kal-armour-footing", type=int, default=1, help="PC armour adds to max Footing (else to Armour)")
    ap.add_argument("--kal-armour-base", type=int, default=0)
    ap.add_argument("--kal-armour-mult", type=int, default=2)
    ap.add_argument("--kal-guard", type=int, default=1, help="monster armour becomes Guard too")
    ap.add_argument("--kal-dice-plus", type=int, default=1)
    ap.add_argument("--kal-big-dice", type=int, default=1, help="extra die for enemies with 4+ HP dice")
    ap.add_argument("--kal-wounds-mult", type=int, default=3)
    ap.add_argument("--kal-wounds-armour", type=int, default=1, help="monster Wounds + this x armour")
    ap.add_argument("--kal-harm", type=int, default=1, help="Harm for a normal d6 attack")
    ap.add_argument("--bestiary", type=int, default=0, help="bestiary difficulty table, N fights per cell")
    ap.add_argument("--count", type=int, default=None)
    ap.add_argument("--terrain", choices=["random", "none", "wall", "high", "both"], default="random")
    ap.add_argument("--no-surprise", action="store_true")
    ap.add_argument("--telegraph", action="store_true", help="enemy dice are visible before PCs commit")
    ap.add_argument("--disrupt", action="store_true", help="hurt monsters lose their heavy attack this round")
    ap.add_argument("--variants", type=int, default=0, help="skill gap under rule variants")
    ap.add_argument("--heavy-cost", action="store_true", help="Heavy Strike costs 1 Footing")
    ap.add_argument("--disrupt-full", action="store_true", help="hurt monsters lose their heavy attack")
    ap.add_argument("--telegraph-heavy", action="store_true", help="only heavy enemy dice are visible")
    ap.add_argument("--coin-nerf", action="store_true", help="crest on a hit = critical, not Deathblow")
    ap.add_argument("--package", type=int, default=0, help="compare v0.3 with the proposed package")
    ap.add_argument("--monsters-first", action="store_true", help="within an act, monsters act before PCs")
    ap.add_argument("--package2", type=int, default=0)
    ap.add_argument("--press", action="store_true", help="spend Footing before an attack: +press_edges each")
    ap.add_argument("--press-edges", type=int, default=2)
    ap.add_argument("--brace", action="store_true", help="after a failed defense, spend Footing: failure -> graze")
    ap.add_argument("--brace-cost", type=int, default=2)
    ap.add_argument("--momentum", action="store_true", help="+1 Footing on a kill or a riposte")
    ap.add_argument("--harsh", action="store_true", help="off balance: any failed defense also rolls an injury")
    ap.add_argument("--footing-study", type=int, default=0)
    ap.add_argument("--regret", type=int, default=0, help="fixed Footing rules vs smart")
    ap.add_argument("--stance", action="store_true", help="commit Footing to Guard/Press when setting dice")
    ap.add_argument("--guard-val", type=int, default=2)
    ap.add_argument("--press-val", type=int, default=2)
    ap.add_argument("--margin", type=int, default=0, help="+1 damage per N points of margin")
    ap.add_argument("--fixed-dmg", action="store_true", help="fixed weapon damage: light 2 / standard 3 / heavy 4")
    ap.add_argument("--stance-study", type=int, default=0)
    ap.add_argument("--footwork", action="store_true", help="monsters reposition on a d6 roll of 5-6")
    ap.add_argument("--rollouts", type=int, default=0, help="look-ahead player: K playouts per stance option")
    ap.add_argument("--look-study", type=int, default=0)
    ap.add_argument("--gw", action="store_true", help="guard & wounds: Footing soaks harm, then Wounds")
    ap.add_argument("--pc-wounds", type=int, default=0)
    ap.add_argument("--mon-wounds", type=int, default=0)
    ap.add_argument("--gw-study", type=int, default=0)
    ap.add_argument("--look-fights", type=int, default=150)
    ap.add_argument("--tempo", action="store_true", help="footwork: pay Footing to shift a die after enemy dice are revealed")
    ap.add_argument("--tempo-study", type=int, default=0)
    ap.add_argument("--heavy-bypass", action="store_true", help="heavy attacks go straight to Wounds")
    ap.add_argument("--punish", action="store_true", help="dodging a heavy exposes the monster")
    ap.add_argument("--hard", action="store_true", help="harder encounters in the studies")
    ap.add_argument("--v04", action="store_true", help="preset: guard & wounds, heavy cost, monsters first, disruption, monster footwork")
    ap.add_argument("--level", type=int, default=1)
    ap.add_argument("--wager", choices=["lock", "free", "stack"], default="lock",
                    help="lock: no voluntary flips while In Debt; free: flips allowed, In Debt doesn't stack; stack: each flip owes one forced flip")
    ap.add_argument("--debt-cap", type=int, default=0, help="stack: smart players stop flipping at this much debt")
    ap.add_argument("--wager-study", type=int, default=0)
    ap.add_argument("--levels", type=int, default=0, help="level-spread matrix, N fights per cell")
    ap.add_argument("--level-tn", action="store_true", help="+1 TN per 2/3/4 levels by class")
    ap.add_argument("--big-monsters", action="store_true", help="monster Wounds = 2*HD-1; ogres harm 3")
    ap.add_argument("--fighter-only", action="store_true")
    ap.add_argument("--big-dice", action="store_true", help="big monsters get 1 action die per 3 HD")
    ap.add_argument("--fix-crit", action="store_true", help="critical failure: +2 harm instead of x2")
    ap.add_argument("--harm-cap", type=int, default=0)
    ap.add_argument("--down-rule", action="store_true", help="out of Wounds = Down; death roll decides")
    ap.add_argument("--recover-mode", choices=["plus", "either", "both"], default=None)
    ap.add_argument("--v04b", action="store_true", help="v0.4 + level bonus, big monsters, fixes 1-3")
    ap.add_argument("--v06", "--v05", dest="v05", action="store_true",
                    help="the current rules (v0.6; same mechanics as v0.5): v0.4 with Cut through and the 2d6 core")
    ap.add_argument("--hits-disrupt", action="store_true", help="only hits (not grazes) disrupt heavy attacks")
    ap.add_argument("--pre", type=int, default=0, help="Footing committed BEFORE the defense roll, +N TN per point")
    ap.add_argument("--recover-gain", type=int, default=2)
    ap.add_argument("--reposition-cost", type=int, default=0)
    ap.add_argument("--drain", action="store_true", help="failed defenses (and costly light hits) cost 1 Footing")
    ap.add_argument("--post", type=int, default=0, help="Footing spent AFTER the defense roll, +N TN per point")
    ap.add_argument("--study-variants", default="", help="semicolon list of name=flag,flag (flags: press,brace,momentum,harsh,post2,post3,post4)")
    ap.add_argument("--hp", choices=["max", "rolled"], default="max")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--party", default="", help="comma-separated builds for a party run")
    ap.add_argument("--fights", type=int, default=0)
    a = ap.parse_args()
    HALF_UP[0] = a.d6_round == "up"
    FAD_PARTY[:] = a.fad_party.split(",")
    WARDEN_ARMOUR[0] = a.warden_armour
    if a.v05:
        a.v04b = a.overflow = True
        a.dice = "2d6"
    if a.v04b:
        a.v04 = a.level_tn = a.big_monsters = a.big_dice = a.fix_crit = a.down_rule = True
        a.harm_cap = a.harm_cap or 4
        if a.recover_mode is None:
            a.recover_mode = "either"
    if a.recover_mode is None:
        a.recover_mode = "plus"
    if a.v04:
        a.gw = a.heavy_cost = a.monsters_first = a.disrupt_full = a.footwork = True
    OGRE_HARM[0] = 3 if a.big_monsters else 2
    OGRE_DICE[0] = 2 if a.big_dice else 1
    rng = random.Random(a.seed)
    count = a.count if a.count is not None else (2 if a.enemy == "wolves" else 3)

    if a.log:
        pc = make_pc(rng, a.build, a.policy, "Hero", a.hp, level=a.level)
        Fight([pc], make_enemies(rng, a.enemy, count), rng, a, log=True).run()

    if a.levels:
        encounters = [("wolves", 2), ("orcs", 3), ("ogres", 1), ("ogres", 2)]
        print(f"\nLevel spread (v0.4 preset), {a.levels} fights per cell. Cells: win% / deaths per fight / rounds")
        print(f"{'PC':26s} {'lvl':>3s} " + " ".join(f"{(str(n) + ' ' + e + (' +capt' if e == 'orcs' else '')):>19s}" for e, n in encounters))
        for key in (("fighter",) if a.fighter_only else ("fighter", "mu")):
            for lvl in (1, 4, 7):
                for pol, off in ((("smart", "retreat"),) if a.fighter_only else (("smart", "retreat"), ("simple", ""))):
                    a.smart_off = off
                    cells = []
                    for enemy, n in encounters:
                        res = [run_fight(rng, [key], pol, a, enemy, n, level=lvl,
                                         spell=a.mu_spell if key == "mu" else None) for _ in range(a.levels)]
                        w, e, dth = rates(res)
                        rd = statistics.mean(r["rounds"] for r in res)
                        cells.append(f"{w:4.0%} /{dth:5.2f} /{rd:4.1f}")
                    a.smart_off = ""
                    label = f"{BUILDS[key][0][:18]} ({pol})"
                    print(f"{label:26s} {lvl:3d} " + " ".join(f"{c:>19s}" for c in cells))
            print()

    if a.budget:
        party = a.bestiary_host == "fad"
        levels = HOST_LEVELS[a.bestiary_host]
        top = 12 if party else 8
        rule = "with at most 0.1 PC deaths per fight" if party else "at least 80% of the time"
        print(f"\nEncounter budget ({a.bestiary_host}): most monsters the PCs beat {rule} ({a.budget} fights per test)")
        a.smart_off = "retreat"
        for enemy in ["goblins", "bandits", "orcs", "wolves", "spiders", "skeletons", "ghouls", "harpies",
                      "bear", "ogres", "owlbear", "wraith", "guards", "rats", "bats", "archers", "boars",
                      "scorpions", "grizzly"]:
            row = []
            for lvl in levels:
                best = 0
                for n in range(1, top + 1):
                    res = [host_fight(rng, a, enemy, n, lvl) for _ in range(a.budget)]
                    w, _, dth = rates(res)
                    if (dth <= 0.1 and w >= 0.95) if party else w >= 0.8:
                        best = n
                    else:
                        break
                row.append(f"{best}{'+' if best == top else ''}")
            print(f"{enemy:12s} " + "  ".join(f"L{l} {r:>3s}" for l, r in zip(levels, row)))
        a.smart_off = ""

    if a.fad_show >= 0:
        label, kind, L, n, att, big, extra = FAD_ENCOUNTERS[a.fad_show]
        print(f"== {label}")
        f = Fight(fad_party(a.fad_level, o=a), fad_convert(a, kind, L, n, att, big, extra), rng, a, log=True)
        print(f.run())

    if a.fad:
        a.smart_off = "retreat"
        print(f"\n4AD connector: party of 4 (warrior, cleric, rogue, wizard) at 4AD level {a.fad_level}, "
              f"{a.fad} fights per cell. Cells: win% / PC deaths per fight / rounds")
        print(f"{'encounter':26s} {'plain 4AD':>22s} {'Close Quarters':>22s}")
        for label, kind, L, n, att, big, extra in FAD_ENCOUNTERS:
            nat = [fad_native(rng, a.fad_level, kind, L, n, att, big, extra) for _ in range(a.fad)]
            cq = []
            for _ in range(a.fad):
                f = Fight(fad_party(a.fad_level, o=a), fad_convert(a, kind, L, n, att, big, extra), rng, a)
                out, d = f.run()
                cq.append((out, d, f.round))
            cell = lambda r: (f"{sum(x[0] == 'win' for x in r) / len(r):4.0%} /{statistics.mean(x[1] for x in r):5.2f} /"
                              f"{statistics.mean(x[2] for x in r):4.1f}")
            print(f"{label:26s} {cell(nat):>22s} {cell(cq):>22s}")
        a.smart_off = ""

    if a.kal:
        a.smart_off = "retreat"
        print(f"\nKal-Arath connector: solo warrior (STR+2 TOU+1 AGI+1, medium armour, sword), level {a.kal_level}, "
              f"HP {a.kal_hp}, {a.kal} fights per cell. Cells: win% / PC down per fight / rounds")
        print(f"{'encounter':34s} {'plain Kal-Arath':>22s} {'Close Quarters':>22s}")
        for label, n, hd, arm, dmg, att, ml in KAL_ENCOUNTERS:
            nat = [kal_native(rng, a.kal_level, n, hd, arm, dmg, att, ml, a.kal_hp) for _ in range(a.kal)]
            cq = []
            for _ in range(a.kal):
                f = Fight(kal_party(a, a.kal_level), kal_convert(a, n, hd, arm, dmg, att, ml), rng, a)
                out, d = f.run()
                cq.append((out, d, f.round))
            cell = lambda r: (f"{sum(x[0] == 'win' for x in r) / len(r):4.0%} /{statistics.mean(x[1] for x in r):5.2f} /"
                              f"{statistics.mean(x[2] for x in r):4.1f}")
            print(f"{label:34s} {cell(nat):>22s} {cell(cq):>22s}")
        a.smart_off = ""

    if a.bestiary:
        encounters = HOST_ENCOUNTERS[a.bestiary_host]
        levels = HOST_LEVELS[a.bestiary_host]
        who = {"bx": "smart solo BX fighter", "fad": "4AD party of four", "kal": "Kal-Arath solo warrior"}[a.bestiary_host]
        print(f"\nBestiary check: {who}, {a.bestiary} fights per cell. win% / deaths / rounds")
        print(f"{'encounter':22s} " + " ".join(f"{'L' + str(l):>18s}" for l in levels))
        a.smart_off = "retreat"
        for enemy, n in encounters:
            cells = []
            for lvl in levels:
                res = [host_fight(rng, a, enemy, n, lvl) for _ in range(a.bestiary)]
                w, e, dth = rates(res)
                rd = statistics.mean(r["rounds"] for r in res)
                cells.append(f"{w:4.0%} /{dth:5.2f} /{rd:4.1f}")
            print(f"{(str(n) + ' ' + enemy + (' + capt' if enemy in ('orcs', 'guards') else '')):22s} " + " ".join(f"{c:>18s}" for c in cells))
        a.smart_off = ""

    if a.wager_study:
        encounters = [("wolves", 2), ("orcs", 3), ("ogres", 1), ("ogres", 2)]
        modes = [("lock", 0, False), ("free", 0, False), ("stack", 0, False), ("stack", 2, False),
                 ("lock", 0, True), ("stack", 0, True)]
        for pol in ("smart", "random"):
            print(f"\nWager modes, L1 fighter ({pol}), {a.wager_study} fights per cell, debt carried between fights")
            print("cells: win% / deaths per fight / voluntary flips / forced flips / debt owed at end")
            print(f"{'mode':16s} " + " ".join(f"{(str(n) + ' ' + e + (' +capt' if e == 'orcs' else '')):>30s}" for e, n in encounters))
            for mode, cap, bold in modes:
                if pol == "random" and (cap or bold):
                    continue
                a.wager, a.debt_cap, a.bold = mode, cap, bold
                a.smart_off = "retreat"
                cells = []
                for enemy, n in encounters:
                    wins = deaths = vol = forced = owed = 0
                    carry = 0
                    for i in range(a.wager_study):
                        pc = make_pc(rng, "fighter", pol, "fighter1", a.hp, None, 1)
                        pc.debt = carry
                        f = Fight([pc], make_enemies(rng, enemy, n), rng, a)
                        outcome, d = f.run()
                        wins += outcome == "win"
                        deaths += d
                        vol += pc.flips - pc.forced
                        forced += pc.forced
                        owed += pc.debt
                        # a new character after a death starts clean; survivors keep their debt
                        carry = 0 if pc.out == "dead" else pc.debt
                    N = a.wager_study
                    cells.append(f"{wins/N:4.0%} /{deaths/N:5.2f} /{vol/N:4.1f} /{forced/N:4.1f} /{owed/N:4.2f}")
                label = mode + (f" cap{cap}" if cap else "") + (" bold" if bold else "")
                print(f"{label:16s} " + " ".join(f"{c:>30s}" for c in cells))
        a.wager, a.debt_cap, a.bold, a.smart_off = "lock", 0, False, ""

    if a.party and a.fights:
        keys = a.party.split(",")
        w, e, dth = rates([run_fight(rng, keys, a.policy, a, a.enemy, count, spell=a.mu_spell)
                           for _ in range(a.fights)])
        print(f"{' + '.join(keys)} ({a.policy}) vs {count} {a.enemy}: win {w:.0%}, escaped {e:.0%}, "
              f"deaths/fight {dth:.2f}")

    if a.compare:
        encounters = [("wolves", 2), ("wolves", 3), ("orcs", 3)]
        print(f"\nSolo, {a.compare} fights per cell. Cells: win% / escaped% / deaths per fight")
        print(f"{'build':28s} {'encounter':18s} {'random':>17s} {'simple':>17s} {'smart':>17s}")
        for enemy, n in encounters:
            for key, spec in BUILDS.items():
                row = []
                for pol in ("random", "simple", "smart"):
                    w, e, dth = rates([run_fight(rng, [key], pol, a, enemy, n) for _ in range(a.compare)])
                    row.append(f"{w:4.0%}/{e:3.0%}/{dth:4.2f}")
                vs = f"{n} {enemy}{' + capt' if enemy == 'orcs' else ''}"
                print(f"{spec[0]:28s} {vs:18s} " + " ".join(f"{c:>17s}" for c in row))
            print()

    if a.variants:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("thief", "wolves", 2),
                 ("cleric", "wolves", 2)]
        variants = [("v0.3", False, False), ("telegraph", True, False), ("disrupt", False, True),
                    ("both", True, True)]
        print(f"\nSkill gap under rule variants, {a.variants} fights each. Cells: win% / deaths per fight")
        print(f"{'case':36s} {'variant':10s} {'random':>11s} {'simple':>11s} {'smart':>11s} {'smart-noretreat':>15s}")
        for key, enemy, n in cases:
            for name, tel, dis in variants:
                a.telegraph, a.disrupt = tel, dis
                cells = []
                for pol, off in (("random", ""), ("simple", ""), ("smart", ""), ("smart", "retreat")):
                    a.smart_off = off
                    w, e, dth = rates([run_fight(rng, [key], pol, a, enemy, n) for _ in range(a.variants)])
                    cells.append(f"{w:4.0%}/{dth:4.2f}")
                a.smart_off = ""
                label = f"{BUILDS[key][0]} vs {n} {enemy}"
                print(f"{label:36s} {name:10s} " + " ".join(f"{c:>11s}" for c in cells[:3]) + f" {cells[3]:>15s}")
            print()
        a.telegraph = a.disrupt = False

    if a.package:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("greatsword", "wolves", 3),
                 ("cleric", "wolves", 2), ("thief", "wolves", 2)]
        pols = [("random", "", False), ("simple", "", False), ("smart", "retreat", False),
                ("smart", "retreat", True), ("smart", "", False)]
        hdr = ["random", "simple", "smart*", "smart*+bold", "smart+retreat"]
        print(f"\nv0.3 vs proposed package, {a.package} fights each. Cells: win% / deaths per fight")
        print("(smart* = smart without retreating, so wins are comparable)")
        print(f"{'case':36s} {'rules':8s} " + " ".join(f"{h:>13s}" for h in hdr))
        for key, enemy, n in cases:
            for name, on in (("v0.3", False), ("package", True)):
                a.heavy_cost = a.disrupt_full = a.telegraph_heavy = a.coin_nerf = on
                cells = []
                for pol, off, bold in pols:
                    a.smart_off, a.bold = off, bold
                    w, e, dth = rates([run_fight(rng, [key], pol, a, enemy, n) for _ in range(a.package)])
                    cells.append(f"{w:4.0%}/{dth:4.2f}")
                a.smart_off, a.bold = "", False
                label = f"{BUILDS[key][0]} vs {n} {enemy}"
                print(f"{label:36s} {name:8s} " + " ".join(f"{c:>13s}" for c in cells))
            print()
        a.heavy_cost = a.disrupt_full = a.telegraph_heavy = a.coin_nerf = False

    if a.package2:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("greatsword", "wolves", 3),
                 ("cleric", "wolves", 2), ("thief", "wolves", 2)]
        pols = [("random", "", False), ("simple", "", False), ("smart", "retreat,react", False),
                ("smart", "retreat", False)]
        hdr = ["random", "simple", "smart*-blind", "smart*-reacts"]
        print(f"\nMonsters act first in a tie + telegraphed heavies + full disruption, {a.package2} fights each")
        print(f"{'case':36s} {'rules':14s} " + " ".join(f"{h:>13s}" for h in hdr))
        for key, enemy, n in cases:
            for name, on in (("v0.3", False), ("monsters-first", True)):
                a.monsters_first = a.disrupt_full = a.telegraph_heavy = on
                cells = []
                for pol, off, bold in pols:
                    a.smart_off, a.bold = off, bold
                    w, e, dth = rates([run_fight(rng, [key], pol, a, enemy, n) for _ in range(a.package2)])
                    cells.append(f"{w:4.0%}/{dth:4.2f}")
                a.smart_off = ""
                label = f"{BUILDS[key][0]} vs {n} {enemy}"
                print(f"{label:36s} {name:14s} " + " ".join(f"{c:>13s}" for c in cells))
            print()
        a.monsters_first = a.disrupt_full = a.telegraph_heavy = False

    if a.tempo_study:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("cleric", "wolves", 2),
                 ("thief", "wolves", 2)]
        if a.hard:
            cases = [("fighter-leather", "wolves", 5), ("fighter", "orcs", 6), ("cleric", "wolves", 4),
                     ("thief", "wolves", 3)]
        print(f"\nFootwork tempo study: {a.tempo_study} fights per cell ({a.look_fights} for look-ahead, "
              f"{a.rollouts} playouts per option). Columns: win%")
        print(f"{'case':30s} {'variant':20s} {'rand':>4s} {'simp':>4s} {'T0':>4s} {'T1':>4s} {'T2':>4s} {'T3':>4s} "
              f"{'smart':>5s} {'smart-best':>10s} {'rds':>5s}")
        for chunk in a.study_variants.split(";"):
            name, _, fl = chunk.partition("=")
            fl = [f for f in fl.split(",") if f]
            a.gw = a.heavy_cost = a.tempo = True
            a.stance = a.post = a.pre = 0
            a.press = a.brace = a.momentum = a.drain = a.telegraph_heavy = False
            a.monsters_first = "mfirst" in fl
            a.disrupt_full = "dfull" in fl
            a.footwork = "footwork" in fl
            a.heavy_bypass = "bypass" in fl
            a.punish = "punish" in fl
            a.pc_wounds = next((int(f[2:]) for f in fl if f.startswith("pw")), 0)
            a.mon_wounds = next((int(f[2:]) for f in fl if f.startswith("mw")), 0)
            a.recover_gain = 3 if "rec3" in fl else 1 if "rec1" in fl else 2
            saved = a.rollouts
            for key, enemy, n in cases:
                w = {}
                a.rollouts, a.smart_off = 0, ""
                w["rand"] = rates([run_fight(rng, [key], "random", a, enemy, n) for _ in range(a.tempo_study)])[0]
                w["simp"] = rates([run_fight(rng, [key], "simple", a, enemy, n) for _ in range(a.tempo_study)])[0]
                for label in ("T0", "T1", "T2", "T3"):
                    a.smart_off = "retreat" + ("" if label == "T1" else ",fix_tempo_" + label)
                    w[label] = rates([run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.tempo_study)])[0]
                a.rollouts, a.smart_off = saved, "retreat"
                res = [run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.look_fights)]
                w["look"] = rates(res)[0]
                rd = statistics.mean(r["rounds"] for r in res)
                a.smart_off = ""
                best = max(w["T0"], w["T1"], w["T2"], w["T3"])
                label = f"{BUILDS[key][0][:18]} vs {n} {enemy}"
                print(f"{label:30s} {name:20s} {w['rand']:4.0%} {w['simp']:4.0%} {w['T0']:4.0%} {w['T1']:4.0%} "
                      f"{w['T2']:4.0%} {w['T3']:4.0%} {w['look']:5.0%} {w['look'] - best:10.0%} {rd:5.1f}")
            a.rollouts = saved
            print()

    if a.gw_study:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("cleric", "wolves", 2),
                 ("thief", "wolves", 2)]
        fixed = ["H0R0", "H0R1", "H1R0", "H1R1", "H2R1", "S0R0", "S1R0", "S1R1"]
        print(f"\nGuard & wounds study: {a.gw_study} fights per cell ({a.look_fights} for look-ahead, "
              f"{a.rollouts} playouts per option). Columns: win%")
        print(f"{'case':30s} {'variant':16s} {'rand':>4s} {'simp':>4s} {'heur':>4s} {'look':>4s} " +
              " ".join(f"{x:>4s}" for x in fixed) + f" {'best':>5s} {'look-best':>9s} {'rds(look)':>9s} {'rds(simp)':>9s}")
        for chunk in a.study_variants.split(";"):
            name, _, fl = chunk.partition("=")
            fl = [f for f in fl.split(",") if f]
            a.gw, a.heavy_cost = True, True
            a.stance = a.post = a.pre = 0
            a.press = a.brace = a.momentum = a.drain = False
            a.press_val = next((int(f[2:]) for f in fl if f.startswith("pv")), 2)
            a.pc_wounds = next((int(f[2:]) for f in fl if f.startswith("pw")), 0)
            a.mon_wounds = next((int(f[2:]) for f in fl if f.startswith("mw")), 0)
            a.telegraph_heavy = "tel" in fl
            a.footwork = "footwork" in fl
            a.monsters_first = "mfirst" in fl
            a.recover_gain = 3 if "rec3" in fl else 1 if "rec1" in fl else 2
            saved = a.rollouts
            for key, enemy, n in cases:
                w, rd = {}, {}
                a.rollouts = 0
                a.smart_off = ""
                w["rand"] = rates([run_fight(rng, [key], "random", a, enemy, n) for _ in range(a.gw_study)])[0]
                res = [run_fight(rng, [key], "simple", a, enemy, n) for _ in range(a.gw_study)]
                w["simp"], rd["simp"] = rates(res)[0], statistics.mean(r["rounds"] for r in res)
                for label, off in [("heur", "retreat")] + [(x, "retreat,fix_gw_" + x) for x in fixed]:
                    a.smart_off = off
                    w[label] = rates([run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.gw_study)])[0]
                a.rollouts, a.smart_off = saved, "retreat"
                if saved:
                    res = [run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.look_fights)]
                    w["look"], rd["look"] = rates(res)[0], statistics.mean(r["rounds"] for r in res)
                else:
                    w["look"], rd["look"] = float("nan"), float("nan")
                a.smart_off = ""
                best = max(fixed, key=lambda x: w[x])
                label = f"{BUILDS[key][0][:18]} vs {n} {enemy}"
                print(f"{label:30s} {name:16s} {w['rand']:4.0%} {w['simp']:4.0%} {w['heur']:4.0%} {w['look']:4.0%} " +
                      " ".join(f"{w[x]:4.0%}" for x in fixed) +
                      f" {best:>5s} {w['look'] - w[best]:9.0%} {rd['look']:9.1f} {rd['simp']:9.1f}")
            a.rollouts = saved
            print()

    if a.look_study:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3)]
        fixed = ["none", "g1", "g2", "half", "g1p1", "heavyg"]
        print(f"\nLook-ahead study, {a.look_study} fights per cell, {a.rollouts} playouts per option")
        print(f"{'case':30s} {'variant':18s} {'rand':>4s} {'look':>5s} {'heur':>5s} " +
              " ".join(f"{x:>5s}" for x in fixed) + f" {'best':>6s} {'regret':>6s} {'res%':>5s} {'rds':>4s}")
        for chunk in a.study_variants.split(";"):
            name, _, fl = chunk.partition("=")
            fl = [f for f in fl.split(",") if f]
            a.stance = True
            a.guard_val = next((int(f[1:]) for f in fl if f[0] == "g" and f[1:].isdigit()), 2)
            a.press_val = next((int(f[1:]) for f in fl if f[0] == "p" and f[1:].isdigit()), 2)
            a.margin = next((int(f[1:]) for f in fl if f[0] == "m" and f[1:].isdigit()), 0)
            a.fixed_dmg = "fixed" in fl
            a.telegraph_heavy = "tel" in fl
            a.harsh = "harsh" in fl
            a.footwork = "footwork" in fl
            a.recover_gain = 3 if "rec3" in fl else 1 if "rec1" in fl else 2
            for key, enemy, n in cases:
                w, rd = {}, {}
                saved = a.rollouts
                a.rollouts = 0
                a.smart_off = ""
                w["random"] = rates([run_fight(rng, [key], "random", a, enemy, n) for _ in range(a.look_study * 3)])[0]
                for label, off in [("heur", "retreat")] + [(x, "retreat,fix_" + x) for x in fixed]:
                    a.smart_off = off
                    res = [run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.look_study * 3)]
                    w[label] = rates(res)[0]
                    rd[label] = statistics.mean(r["rounds"] for r in res)
                a.rollouts, a.smart_off = saved, "retreat"
                res = [run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.look_study)]
                w["look"] = rates(res)[0]
                rd["look"] = statistics.mean(r["rounds"] for r in res)
                a.smart_off = ""
                best = max(fixed, key=lambda x: w[x])
                gap = max(1e-9, w["look"] - w["random"])
                label = f"{BUILDS[key][0][:18]} vs {n} {enemy}"
                print(f"{label:30s} {name:18s} {w['random']:4.0%} {w['look']:5.0%} {w['heur']:5.0%} " +
                      " ".join(f"{w[x]:5.0%}" for x in fixed) +
                      f" {best:>6s} {w['look'] - w[best]:6.0%} {(w['look'] - w['none']) / gap:5.0%} {rd['look']:4.1f}")
            print()

    if a.stance_study:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("cleric", "wolves", 2),
                 ("thief", "wolves", 2)]
        fixed = ["none", "g1", "g2", "gall", "half", "g1p1", "pall", "heavyg"]
        variants = a.study_variants.split(";")
        print(f"\nStance study, {a.stance_study} fights per cell (no retreat). regret = smart - best fixed rule")
        print(f"{'case':30s} {'variant':22s} {'rand':>4s} {'smart':>5s} " + " ".join(f"{x:>5s}" for x in fixed)
              + f" {'best':>6s} {'regret':>6s} {'res%':>5s} {'rds':>4s}")
        for chunk in variants:
            name, _, fl = chunk.partition("=")
            fl = [f for f in fl.split(",") if f]
            a.stance = "stance" in fl
            a.guard_val = next((int(f[1:]) for f in fl if f[0] == "g" and f[1:].isdigit()), 2)
            a.press_val = next((int(f[1:]) for f in fl if f[0] == "p" and f[1:].isdigit()), 2)
            a.margin = next((int(f[1:]) for f in fl if f[0] == "m" and f[1:].isdigit()), 0)
            a.fixed_dmg = "fixed" in fl
            a.telegraph_heavy = "tel" in fl
            a.harsh = "harsh" in fl
            a.drain = "drain" in fl
            a.reposition_cost = 1 if "repocost" in fl else 0
            a.monsters_first = "mfirst" in fl
            a.footwork = "footwork" in fl
            a.recover_gain = 3 if "rec3" in fl else 1 if "rec1" in fl else 2
            a.pre = a.post = 0
            a.press = a.heavy_cost = a.brace = a.momentum = False
            regs, ress, rds, bests = [], [], [], []
            for key, enemy, n in cases:
                w, rd = {}, {}
                a.smart_off = ""
                w["random"] = rates([run_fight(rng, [key], "random", a, enemy, n) for _ in range(a.stance_study)])[0]
                for label, off in [("smart", "retreat")] + [(x, "retreat,fix_" + x) for x in fixed]:
                    a.smart_off = off
                    res = [run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.stance_study)]
                    w[label] = rates(res)[0]
                    rd[label] = statistics.mean(r["rounds"] for r in res)
                a.smart_off = ""
                best = max(fixed, key=lambda x: w[x])
                gap = max(1e-9, w["smart"] - w["random"])
                reg, resh = w["smart"] - w[best], (w["smart"] - w["none"]) / gap
                regs.append(reg); ress.append(resh); rds.append(rd["smart"]); bests.append(best)
                label = f"{BUILDS[key][0][:18]} vs {n} {enemy}"
                print(f"{label:30s} {name:22s} {w['random']:4.0%} {w['smart']:5.0%} " +
                      " ".join(f"{w[x]:5.0%}" for x in fixed) + f" {best:>6s} {reg:6.0%} {resh:5.0%} {rd['smart']:4.1f}")
            print(f"{'':30s} {name:22s} mean regret {statistics.mean(regs):.0%}, resource share "
                  f"{statistics.mean(ress):.0%}, rounds {statistics.mean(rds):.1f}, best fixed rules {sorted(set(bests))}\n")

    if a.regret:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("cleric", "wolves", 2),
                 ("thief", "wolves", 2)]
        fixed = ["never", "one", "two", "heavy1", "heavy2"]
        variants = a.study_variants.split(";") if a.study_variants else ["pre3=pre3"]
        print(f"\nFixed Footing rules vs smart, {a.regret} fights per cell (no retreat). "
              "regret = smart - best fixed rule; shares are of the random->smart gap")
        print(f"{'case':34s} {'variant':16s} {'random':>6s} {'smart':>6s} " +
              " ".join(f"{x:>6s}" for x in fixed) + f" {'best fixed':>10s} {'regret':>6s} {'dec%':>5s} {'res%':>5s}")
        for chunk in variants:
            name, _, fl = chunk.partition("=")
            flags = set(f for f in fl.split(",") if f)
            for k in ["press", "brace", "momentum", "harsh", "heavy_cost", "telegraph_heavy"]:
                setattr(a, k, k.replace("_", "") in {f.replace("telegraph", "telegraphheavy") for f in flags}
                        or k in flags)
            a.heavy_cost = "heavycost" in flags
            a.telegraph_heavy = "telegraph" in flags
            a.press = "press" in flags
            a.post = 0
            a.pre = next((int(f[3:]) for f in flags if f.startswith("pre") and f[3:].isdigit()), 0)
            a.recover_gain = 1 if "recover1" in flags else 2
            a.reposition_cost = 1 if "repocost" in flags else 0
            a.drain = "drain" in flags
            regs, decs, ress = [], [], []
            for key, enemy, n in cases:
                w = {}
                a.smart_off = ""
                w["random"] = rates([run_fight(rng, [key], "random", a, enemy, n) for _ in range(a.regret)])[0]
                a.smart_off = "retreat"
                w["smart"] = rates([run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.regret)])[0]
                for x in fixed:
                    a.smart_off = "retreat,fix_" + x
                    w[x] = rates([run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.regret)])[0]
                a.smart_off = ""
                best = max(fixed, key=lambda x: w[x])
                gap = max(1e-9, w["smart"] - w["random"])
                reg = w["smart"] - w[best]
                dec = reg / gap
                res = (w["smart"] - w["never"]) / gap
                regs.append(reg); decs.append(dec); ress.append(res)
                label = f"{BUILDS[key][0]} vs {n} {enemy}"
                print(f"{label:34s} {name:16s} {w['random']:6.0%} {w['smart']:6.0%} " +
                      " ".join(f"{w[x]:6.0%}" for x in fixed) + f" {best:>10s} {reg:6.0%} {dec:5.0%} {res:5.0%}")
            print(f"{'':34s} {name:16s} mean regret {statistics.mean(regs):.0%}, decision share "
                  f"{statistics.mean(decs):.0%}, resource share {statistics.mean(ress):.0%}\n")

    if a.footing_study:
        cases = [("fighter-leather", "wolves", 3), ("fighter", "orcs", 3), ("cleric", "wolves", 2),
                 ("thief", "wolves", 2)]
        variants = [
            ("v0.3", {}),
            ("+press", {"press": True}),
            ("+brace", {"brace": True}),
            ("+momentum", {"momentum": True}),
            ("+harsh", {"harsh": True}),
            ("press+brace", {"press": True, "brace": True}),
            ("all four", {"press": True, "brace": True, "momentum": True, "harsh": True}),
        ]
        keys = ["press", "brace", "momentum", "harsh", "heavy_cost", "telegraph_heavy"]
        a.post = a.pre = 0
        if a.study_variants:
            variants = []
            for chunk in a.study_variants.split(";"):
                name, _, fl = chunk.partition("=")
                variants.append((name, {f.replace("heavycost", "heavy_cost").replace("telegraph", "telegraph_heavy"): True for f in fl.split(",") if f}))
        print(f"\nFooting study, {a.footing_study} fights per cell, smart without retreat. "
              "Footing share = (smart - smart w/ naive Footing) / (smart - random)")
        print(f"{'case':34s} {'variant':12s} {'random':>7s} {'simple':>7s} {'smart':>7s} "
              f"{'naiveF':>7s} {'noF':>7s} {'decision':>8s} {'resource':>8s}")
        shares = {}
        for name, flags in variants:
            for k in keys:
                setattr(a, k, flags.get(k, False))
            a.post = next((int(f[4:]) for f in flags if f.startswith("post")), 0)
            a.pre = next((int(f[3:]) for f in flags if f.startswith("pre") and f[3:].isdigit()), 0)
            a.recover_gain = 1 if "recover1" in flags else 2
            a.reposition_cost = 1 if "repocost" in flags else 0
            a.drain = "drain" in flags
            for key, enemy, n in cases:
                cells = {}
                for label, pol, off in (("random", "random", ""), ("simple", "simple", ""),
                                        ("smart", "smart", "retreat"), ("naiveF", "smart", "retreat,footing"),
                                        ("noF", "smart", "retreat,footingnone")):
                    a.smart_off = off
                    cells[label] = rates([run_fight(rng, [key], pol, a, enemy, n)
                                          for _ in range(a.footing_study)])[0]
                a.smart_off = ""
                gap = cells["smart"] - cells["random"]
                share = (cells["smart"] - cells["naiveF"]) / gap if gap > 0 else 0
                rshare = (cells["smart"] - cells["noF"]) / gap if gap > 0 else 0
                shares.setdefault(name + "/r", []).append(rshare)
                shares.setdefault(name, []).append(share)
                label = f"{BUILDS[key][0]} vs {n} {enemy}"
                print(f"{label:34s} {name:12s} " + " ".join(f"{cells[c]:7.0%}" for c in
                      ("random", "simple", "smart", "naiveF", "noF")) + f" {share:8.0%} {rshare:8.0%}")
            print(f"{'':34s} {name:12s} mean decision share {statistics.mean(shares[name]):.0%}, "
                  f"resource share {statistics.mean(shares[name + '/r']):.0%}\n")
        for k in keys:
            setattr(a, k, False)

    if a.ablate:
        print(f"\nAblation: smart policy with one feature switched off, {a.ablate} fights each "
              "(win% / deaths per fight)")
        cases = [("fighter-leather", "wolves", 3), ("fighter-leather", "orcs", 3),
                 ("thief", "wolves", 2), ("mu", "orcs", 3)]
        variants = ["", "terrain", "target", "footing", "retreat", "timing", "coin:bold"]
        print(f"{'case':38s} " + " ".join(f"{(v or 'full smart'):>13s}" for v in variants))
        for key, enemy, n in cases:
            cells = []
            for v in variants:
                a.smart_off = "" if v in ("", "coin:bold") else v
                a.bold = v == "coin:bold"
                w, e, dth = rates([run_fight(rng, [key], "smart", a, enemy, n) for _ in range(a.ablate)])
                cells.append(f"{w:4.0%}/{dth:4.2f}")
            a.smart_off, a.bold = "", False
            label = f"{BUILDS[key][0]} vs {n} {enemy}"
            print(f"{label:38s} " + " ".join(f"{c:>13s}" for c in cells))


if __name__ == "__main__":
    main()
