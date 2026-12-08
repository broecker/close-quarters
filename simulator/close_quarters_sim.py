#!/usr/bin/env python3
"""
Close Quarters combat simulator (rules v0.63).

Runs thousands of fights under the Close Quarters rules, as the play aid states them
(../play-aid/play-aid.md; ../rules.md walks through it), to check
balance, for the core rules with BX characters, for the bestiary, and for the Four
Against Darkness and Kal-Arath connectors. simulation-notes.md has what it found.

    python3 close_quarters_sim.py --log --enemy ogres --count 1          # one narrated fight
    python3 close_quarters_sim.py --levels 1000 --fighter-only          # BX fighter, levels 1/4/7
    python3 close_quarters_sim.py --bestiary 1000                       # bestiary fight table
    python3 close_quarters_sim.py --budget 400                          # encounter budgets
    python3 close_quarters_sim.py --bestiary 1000 --bestiary-host fad   # ... for a 4AD party (or kal)
    python3 close_quarters_sim.py --fad 2000 --fad-level 1              # 4AD connector vs plain 4AD
    python3 close_quarters_sim.py --kal 2000 --kal-hp max               # Kal-Arath connector vs plain Kal-Arath
    python3 close_quarters_sim.py --levels 800 --cast light             # spell timing (any/light/heavy/late/none)
    python3 close_quarters_sim.py --party fighter,mu --enemy orcs --count 6 --fights 1000

Monsters (--enemy): wolves, orcs (+ captain), ogres, goblins, bandits, bear, grizzly, boars,
rats, bats, spiders, scorpions, skeletons, archers (skeleton archers), ghouls, wraith,
owlbear, harpies, guards (+ captain), ratswarm, batswarm, insectswarm (--count 2 = a large swarm),
zombies, mummy, fishmen, cultists (+ priest), python, troll, jelly (ochre jelly), gargoyles;
bosses: dragon, vampire, hydra (--count = heads).
Mixed groups: --study "mix:skeletons*2+archers*2" (with --bestiary); --weapon torch fights with fire.

PC policies (--policy):
  random  Random acts, options, targets, Press and Wager flips.
  simple  Strikes every round (Heavy if it can), takes the Wager on any graze or failure,
          Recovers at 0 Footing.
  smart   Uses terrain, flanks, picks targets, Recovers at 1 Footing or less, Prepares against big
          monsters with 3+ dice, and Presses for kills.
"""
import argparse
import random
import statistics
from dataclasses import dataclass, field

CF, FAIL, COST, SUCC, CRIT = range(5)
NAMES = ["crit-fail", "failure", "at a cost", "success", "CRITICAL"]


def monster_wounds(g, u):
    """BX conversion: 2 x HD - 1 Wounds, or 3 x HD - 1 for a larger monster; leaders +1."""
    return max(1, (3 if g.larger else 2) * u.hd - 1 + (1 if g.kind == "captain" else 0))


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


@dataclass
class Weapon:
    name: str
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
    fad_level: int = 0     # 4AD level (1-5); 0 = not a 4AD character
    fad_life: int = 0      # the host game's life/HP: Wounds = half of it, rounded up
    footing_base: int = 0  # connector override for max Footing before modifiers
    no_armour_footing: bool = False  # connector: skip the light/no-armour Footing bonus
    native: dict = field(default_factory=dict)  # connector bonuses {atk, def, death, dex}
    max_hp: int = 0
    dice: int = 2
    footing: int = 0
    max_footing: int = 0
    debt: int = 0          # 1 = In Debt
    prone: bool = False
    bleeding: bool = False
    disarmed: bool = False
    resisted_since_dawn: bool = False
    death_snags: int = 0
    guts_timer: int = 0
    taken: bool = False    # carried off by a captor
    out: str = ""          # "", "stable", "dying", "dead", "escaped"
    position: str = ""
    cursed: frozenset = frozenset()   # mummy's Ancient Curse: 1 snag on rolls against these groups
    held_by: object = None           # a constrictor's coils: break free before anything else
    setup_mode: str = ""             # 'aloft': a Set Up waiting for a flying boss to swoop
    flank_target: object = None
    focus: object = None   # simple policy: sticks to one enemy
    # per round
    struck: bool = False
    attacked: bool = False
    hurt: bool = False     # lost a Wound this round
    harmed: bool = False   # took any harm this round, even if Footing soaked it
    setup_ready: bool = False   # Set Up: live from the start of the round, fires before its trigger
    withdraw: bool = False
    cleave: int = 0
    plan_press: int = 0

    def setup(self, solo):
        self.max_hp = self.hp
        tier = 3 if self.level <= 3 else 4 if self.level <= 6 else 5 if self.level <= 9 else 6
        if self.fad_level:
            tier = 3 + (self.fad_level - 1) // 2
        if self.footing_base:
            tier = self.footing_base
        self.max_footing = tier + (1 if solo else 0)
        if self.armour_kind == "plate":
            self.max_footing -= 1
        if self.armour_kind in ("none", "light") and not self.no_armour_footing:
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
    fixed_wounds: int = 0  # connector or party-boss Wounds instead of 2 x HD - 1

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
    dtype: str
    dice: int = 1
    fled: bool = False
    prone: bool = False
    unaware: bool = False
    half_checked: bool = False
    hit: bool = False
    footwork: str = ""
    harm: int = 1
    larger: bool = False
    block: dict = field(default_factory=dict)   # generic monsters: act -> primitive tuple
    morale_score: int = 8
    smart_enemy: bool = False
    special: frozenset = frozenset()
    burned: bool = False  # hurt by fire this round (stops a troll's regeneration)
    phase2: dict = None   # bosses: what changes once it has taken half its Wounds
    phased: bool = False
    windup: str = ""      # bosses: a signature move announced in Act 1, landing at the end of Act 6
    aloft: bool = False   # flying out of reach: melee only hits it in the act it attacks
    reachable: bool = False
    captor: str = ""      # takes captives (optional rule): "people" bind their prisoners' wounds, "beast"s don't

    @property
    def alive_units(self):
        return [u for u in self.units if u.alive]

    @property
    def active(self):
        return bool(self.alive_units) and not self.fled


class Fight:
    WHARM = {"light": 1, "standard": 2, "heavy": 3}
    ATTACK_OPS = {"light", "std", "heavy", "pack", "prey", "finisher"}
    BLOCK = {1: ["aid", "draw"], 2: ["reposition", "hasty"], 3: ["strike_light", "recover"],
             4: ["strike_standard", "standard"], 5: ["strike_heavy", "setup"], 6: ["focused", "withdraw"]}

    def __init__(self, pcs, groups, rng, opts, log=False):
        self.pcs, self.groups, self.rng, self.o = pcs, groups, rng, opts
        self.solo = len(pcs) == 1
        self.log_on = log
        self.round = 0
        self.start_figures = sum(len(g.units) for g in groups)
        self.morale_checked = set()
        self.hold_the_line = False
        self.war_cry = 0
        self.terrain = self.roll_terrain()
        if opts.cast == "none":
            for pc in self.pcs:
                pc.spell, pc.spell_queue = "", []
        self.reinforcements = []                  # rounds at which called guards arrive
        self.calls_left = opts.reinforce_calls
        self.raised = False                       # cult priest: Raise the Faithful, once a fight
        self.striking = None                      # the weapon of the strike being resolved (jelly, troll)
        self.aid_dice = []
        for g in groups:
            for u in g.units:
                u.gpool = g.guard
                u.hp = u.max_hp = u.fixed_wounds or monster_wounds(g, u)

    # ---------- helpers ----------
    def log(self, msg):
        if self.log_on:
            print(msg)

    def d(self, n):
        return self.rng.randint(1, n)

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

    def roll(self, bonus, step):
        """Roll 2d6 + bonus. Double 6 = critical, double 1 = critical failure, 7+ success,
        exactly 6 at a cost (--d6-target and --d6-cost move these). Advantage: 3d6 keep the
        best two; disadvantage: keep the worst two. A step past advantage is +1 edge.
        Returns (result, text, margin): a success's margin // 3 = +1 harm per point over 7;
        a failure's (margin - 4) // 3 = +1 harm per 2 points under 5."""
        if step > 1:                              # past advantage: each extra step is 1 edge
            bonus += step - 1
        step = clamp(step, -1, 1)
        dice = [self.d(6) for _ in range(2 if step == 0 else 3)]
        keep = sorted(dice)[-2:] if step > 0 else sorted(dice)[:2]
        total = sum(keep) + bonus
        target = self.o.d6_target
        if keep == [6, 6]:
            res = CRIT
        elif keep == [1, 1]:
            res = CF
        elif total >= target:
            res = SUCC
        elif total >= target - self.o.d6_cost:
            res = COST
        else:
            res = FAIL
        if res in (CRIT, SUCC):
            margin = 3 * max(0, (total - target) // self.o.d6_margin)
        elif res == COST:
            margin = 1
        else:
            margin = 4 + 3 * max(0, (target - 2 - total) // 2)
        txt = f"2d6{'+' if step > 0 else '-' if step < 0 else ''}={','.join(map(str, dice))}{bonus:+d}"
        return res, txt, margin

    def check(self, bonus, step):
        res, txt, _ = self.roll(bonus, step)
        return res, txt

    def nb(self, pc, key):
        """A PC's bonus for attack / defense / death / dex rolls."""
        if key in pc.native:
            return pc.native[key]
        score = {"atk": pc.STR, "def": max(pc.STR, pc.DEX), "death": pc.CON, "dex": pc.DEX}[key]
        return (score - 10) // 2

    def blocks(self, pc):
        """Defending, a PC either dodges (DEX) or blocks (STR), whichever is better (a tie blocks).
        Only a block can riposte. 4AD characters count as blocking; Kal-Arath heroes block with STR − 2."""
        if pc.native:
            return pc.native.get("block", True)
        return (pc.STR - 10) // 2 >= (pc.DEX - 10) // 2

    def level_bonus(self, pc):
        """BX level bonus: +1 per 4 levels above 1st for fighters, 5 for clerics and thieves, 6 for magic-users."""
        if pc.native:
            return 0
        step = {"fighter": 4, "cleric": 5, "thief": 5, "magic-user": 6}[pc.cls]
        return (pc.level - 1) // step

    def lose_f(self, pc, n=1):
        pc.footing = max(0, pc.footing - n)

    def coin(self, pc, res, voluntary):
        """The Wager: heads one step up, tails one step down."""
        crest = self.rng.random() < 0.5
        new = clamp(res + (1 if crest else -1), CF, CRIT)
        self.log(f"      {pc.name} Wager ({'voluntary' if voluntary else 'DEBT COMES DUE'}): "
                 f"{'HEADS' if crest else 'TAILS'} -> {NAMES[new]}")
        if voluntary:
            pc.debt = 1
        else:
            pc.debt = 0
        return new, crest and new == CRIT

    def enemies(self):
        return [g for g in self.groups if g.active]

    def any_enemy(self):
        return any(g.active for g in self.groups)

    def standing_pcs(self):
        return [p for p in self.pcs if p.standing]

    def lose_position(self, pc, why):
        if pc.position:
            self.log(f"      {pc.name} loses position ({pc.position}): {why}")
            pc.position = ""

    def knock_prone(self, pc):
        pc.prone, pc.footing = True, 0
        self.lose_position(pc, "knocked prone")

    # ---------- PC harm, Wounds and death ----------
    def harm_pc(self, pc, harm, why):
        """Footing soaks harm first; the rest becomes Wounds."""
        soak = min(pc.footing, harm)
        if harm > 0:
            pc.harmed = True
        self.lose_f(pc, soak)
        rest = harm - soak
        self.log(f"      {pc.name} harm {harm} ({why}): Footing soaks {soak}, wounds {rest}")
        if rest:
            self.hurt_pc(pc, rest, why)
        return rest

    def hurt_pc(self, pc, dmg, why):
        pc.hp = max(0, pc.hp - dmg)
        if dmg > 0:
            pc.hurt = True
        self.log(f"      {pc.name} takes {dmg} Wound(s) ({why}) -> {pc.max_hp - pc.hp} of {pc.max_hp} taken")
        if pc.hp == 0 and dmg > 0:
            self.go_down(pc)

    def go_down(self, pc):
        """Out of Wounds: you're Down. The death roll decides how badly."""
        if pc.out:
            return
        res, txt = self.check(self.nb(pc, "death") - pc.death_snags, -1 if pc.resisted_since_dawn else 0)
        if res == FAIL:
            if pc.debt:
                res, _ = self.coin(pc, res, False)
            elif not pc.debt and (pc.policy != "random" or self.rng.random() < 0.5):
                res, _ = self.coin(pc, res, True)
        pc.resisted_since_dawn = True
        if res == CRIT:
            pc.hp, pc.footing = 1, 0
            pc.bleeding = False
            self.log(f"      {pc.name} is DOWN... and gets back up! (Second wind, 1 Wound)")
        elif res == SUCC:
            pc.out = "stable"
            self.log(f"      {pc.name} is DOWN: unconscious but stable")
        elif res == COST:
            pc.out = "dying"
            self.log(f"      {pc.name} is DOWN: dying (Wager at dawn)")
        elif res == FAIL and self.captors():
            pc.out = "dying"
            self.log(f"      {pc.name} is DOWN: dying (a captor pulled the blow)")
        else:
            pc.out = "dead"
            self.log(f"      {pc.name} is DOWN: DEAD")

    def captors(self):
        """Monsters still in the fight that take captives (with --captives)."""
        return [g for g in self.groups if g.active and g.captor] if self.o.captives else []

    def resist_death(self, pc, why):
        if pc.out:
            return
        bonus = self.nb(pc, "death") - pc.death_snags
        res, txt = self.check(bonus, -1 if pc.resisted_since_dawn else 0)
        self.log(f"      {pc.name} RESIST DEATH ({why}): bonus {bonus:+d}, {txt} -> {NAMES[res]}")
        if res == FAIL:
            if pc.debt:
                res, _ = self.coin(pc, res, False)
            elif not pc.debt and (pc.policy != "random" or self.rng.random() < 0.5):
                res, _ = self.coin(pc, res, True)
        pc.resisted_since_dawn = True
        if res == CRIT:
            pc.dice = min(2, pc.dice + 1)
        elif res in (SUCC, COST):
            if pc.dice == 2:
                pc.dice = 1
            if res == COST:
                pc.death_snags = 1
        elif res == FAIL:
            pc.out = "dying"
            self.log(f"      {pc.name} is DYING")
        else:
            pc.out = "dead"
            self.log(f"      {pc.name} is DEAD")

    def pc_injury(self, pc, die, dtype):
        row = self.d(die)
        if dtype == "piercing":
            table = {1: None, 2: "stuck", 3: "death", 4: "bleed", 5: "disarm", 6: "death"}
        elif dtype == "bludgeoning":
            table = {1: "footing2", 2: None, 3: "death", 4: "death", 5: "death", 6: "prone"}
        else:
            table = {1: "bleed", 2: "death", 3: "death", 4: "guts", 5: "limb", 6: None}
        eff = table[row]
        self.log(f"      {pc.name} INJURY d{die}={row} ({dtype}) {eff or ''}")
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
        if eff in ("death", "limb", "guts") and not pc.out:
            self.resist_death(pc, "injury")
            if eff == "guts" and not pc.out:
                pc.guts_timer = self.d(6)

    # ---------- harm to monsters ----------
    def kill(self, u, why):
        u.alive = False
        self.log(f"      {u.name} is OUT ({why})")

    def mark_hit(self, u):
        for g in self.groups:
            if u in g.units:
                g.hit = True

    def hurt_unit(self, u, dmg, why):
        """Guard soaks first; then Wounds. Cut through: harm left over goes to the next squad member."""
        if dmg > 0:
            self.mark_hit(u)
        if u.gpool:
            soak = min(u.gpool, dmg)
            u.gpool -= soak
            dmg -= soak
            if soak:
                self.log(f"      {u.name}'s Guard soaks {soak}")
        g0 = next((x for x in self.groups if u in x.units), None)
        w = self.striking
        if (dmg > 0 and g0 is not None and "splits" in g0.special and w is not None and w.dtype != "fire"
                and u.hp > 2):
            return self.divide(g0, u, dmg)
        before = u.hp
        u.hp -= dmg
        self.log(f"      {u.name} takes {dmg} ({why}) -> {min(u.max_hp, u.max_hp - u.hp)} of {u.max_hp} Wounds taken")
        if g0 is not None and g0.phase2 and not g0.phased and u.hp > 0 and (u.max_hp - u.hp) * 2 >= u.max_hp:
            self.switch_phase(g0, u)
        if u.hp <= 0 and u.alive:
            self.kill(u, "0 Wounds")
            left = dmg - max(0, before)
            if left > 0 and why != "overflow":
                g = next((x for x in self.groups if u in x.units), None)
                nxt = [x for x in g.alive_units] if g else []
                if nxt:
                    self.hurt_unit(nxt[0], left, "overflow")

    def switch_phase(self, g, u):
        """Bosses: at half its Wounds it changes, and gets a new action block."""
        g.phased = True
        ph = dict(g.phase2)
        wounds = ph.pop("wounds", None)
        for k, v in ph.items():
            setattr(g, k, frozenset(v) if k == "special" else v)
        if wounds:                                 # a new body (a vampire's bats)
            u.hp = u.max_hp = wounds
            u.gpool = g.guard
        g.windup = ""
        self.war_cry = 1
        self.log(f"    {g.name} CHANGES: phase 2" + (" (aloft)" if g.aloft else ""))

    def signature(self, g):
        """End of Act 6: the move announced in Act 1 lands, unless the boss was hurt this round."""
        kind, g.windup = g.windup, ""
        heads = [x for x in self.groups if "hydra" in x.special and x.active] if kind == "heads" else [g]
        if any(x.hit for x in heads) or not g.active:
            self.log(f"    {g.name}'s {kind} is SPOILED")
            return
        self.log(f"    {g.name} unleashes its {kind}")
        if kind == "breath":
            for pc in list(self.standing_pcs()):
                self.defend(pc, g, -1, "fire breath", True, magic=True)
        elif kind == "heads":
            pc = self.pick_pc(g)
            n = sum(len(x.alive_units) for x in heads)
            if pc:
                self.defend(pc, g, -1, "all heads strike", True, attackers=n)
        elif kind == "gaze":
            pc = self.pick_pc(g)
            if pc:
                res = self.forced_check(pc, g, "gaze")
                if res <= FAIL:
                    self.knock_prone(pc)
                    self.log(f"      {pc.name} is ENTHRALLED: held")
                elif res == COST:
                    self.lose_f(pc, 2)

    def divide(self, g, u, dmg):
        """Ochre jelly: a weapon splits off a jelly with as many Wounds as the harm (at most 3)."""
        x = min(dmg, 3, u.hp - 1)
        u.hp -= x
        k = sum(1 for y in self.groups if "splits" in y.special) + 1
        nu = Unit(f"Jelly{k}", 1, hd=1)
        nu.hp = nu.max_hp = x
        ng = Group("gen", nu.name, [nu], threat=g.threat, armour=g.armour, guard=0, dtype=g.dtype, harm=g.harm,
                   dice=1, block=g.block, morale_score=g.morale_score, special=g.special)
        self.groups.append(ng)
        self.log(f"      {u.name} DIVIDES: {u.hp} Wounds left, and {nu.name} splits off with {x}")

    def enemy_injury(self, pc, g, u, die):
        dtype = pc.weapon.dtype
        if dtype == "fire":
            dtype = "bludgeoning"
        row = self.d(die)
        if dtype == "slashing":
            u.bleeding = (u.bleeding or row == 1) and "undead" not in g.special
            out = row in (2, 3, 4, 5)
        elif dtype == "bludgeoning":
            if row == 1:
                g.guard = max(0, g.guard - 2)
            if row == 2:
                g.armour //= 2
            if row == 6:
                g.prone, g.guard, g.armour = "slippery" not in g.special, 0, 0
            out = row in (3, 4, 5)
        else:
            if row == 2:
                g.guard = max(0, g.guard - 2)
            if row == 4:
                u.bleeding = True
            if row == 5:
                g.guard = 0
            out = row in (3, 6)
        u.gpool = min(u.gpool, g.guard)
        self.log(f"      injury d{die}={row}{' -> out' if out else ''}")
        if out and "boss" in g.special:
            g.dice = max(1, g.dice - 1)
            self.log(f"      {g.name} shrugs it off, but loses an action die ({g.dice} left)")
            return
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
        if pc.policy == "simple":
            if pc.focus not in [u for _, u in targets]:
                pc.focus = self.rng.choice(targets)[1]
            return next(gu for gu in targets if gu[1] is pc.focus)
        # smart: leader first, else the enemy closest to dying
        caps = [gu for gu in targets if gu[0].kind == "captain"]
        if caps:
            return caps[0]
        return min(targets, key=lambda gu: gu[1].hp)

    # ---------- PC actions ----------
    def weapon_harm(self, pc, g, maximum=False, margin=0):
        backstab = pc.cls == "thief" and (pc.flank_target is g or g.unaware)
        base = self.WHARM[pc.weapon.wclass] * (2 if backstab else 1) * (2 if maximum else 1)
        if "swarm" in g.special:                 # a weapon hit deals 1 harm to a swarm, whatever the margin
            return 1, False
        harm = base + (0 if maximum else margin // 3)
        fire = pc.weapon.dtype == "fire"
        if fire and "fireproof" in g.special:        # the dragon: fire doesn't hurt it
            return 0, False
        if "halfharm" in g.special and not fire:     # mummy: ordinary weapons deal half harm, rounded up
            harm = -(-harm // 2)
        if "stone" in g.special and pc.weapon.dtype in ("slashing", "piercing"):
            harm = max(1, harm - 1)                  # gargoyle: blades deal 1 less
        elif "stone" in g.special and pc.weapon.dtype == "bludgeoning" and self.o.stone_crush:
            harm += 1                                # ... and crushing weapons 1 more
        return harm, backstab

    def pc_strike(self, pc, kind, focus=False):
        if pc.struck or pc.disarmed or pc.out:
            return
        g, u = self.choose_target(pc)
        if focus and pc.focus is not None and pc.focus.alive:
            for gg in self.enemies():
                if pc.focus in gg.units:
                    g, u = gg, pc.focus
        if not g:
            return
        if g.aloft and not g.reachable:
            self.log(f"    {pc.name} can't reach {g.name} in the air")
            return
        if kind == "heavy" and (pc.footing == 0 or pc.weapon.wclass == "light"):
            return                                # can't Heavy Strike any more: the die is lost
        if kind == "light" and pc.weapon.wclass == "heavy":
            return
        if kind == "heavy":
            pc.footing -= 1
        pc.struck = True
        edges = (1 if g.prone else 0) + (1 if pc.position == "high" else 0) + (1 if g.unaware else 0)
        if pc.flank_target is g:
            edges += 1
        bonus = self.nb(pc, "atk") + (edges - g.armour) + self.level_bonus(pc) - (1 if g.name in pc.cursed else 0)
        press = min(pc.plan_press, pc.footing)
        if press:
            pc.footing -= press
            bonus += press
            self.log(f"    {pc.name} PRESSES {press}")
        self.striking = pc.weapon
        if pc.weapon.dtype == "fire":
            g.burned = True
        step = {"light": -1, "standard": 0, "heavy": 1}[kind]
        if getattr(pc, "prepared", False):                   # Prepare: one step up (past advantage, 1 edge)
            pc.prepared, step = False, step + 1
            self.log(f"    {pc.name} is prepared: one step up")
        res, txt, margin = self.roll(bonus, step)
        self.log(f"    {pc.name} {kind} strike on {u.name}: bonus {bonus:+d}, {txt} -> {NAMES[res]}")
        coin_crit = False
        if res == FAIL and pc.debt:
            res, coin_crit = self.coin(pc, res, False)
        elif pc.policy == "random" and not pc.debt and res in (SUCC, COST, FAIL) and self.rng.random() < 0.2:
            res, coin_crit = self.coin(pc, res, True)
        if res >= SUCC or coin_crit:
            self.mark_hit(u)
        if coin_crit:
            if g.kind == "captain":
                harm, _ = self.weapon_harm(pc, g, maximum=True)
                self.hurt_unit(u, harm, "coin critical")
                if u.alive:
                    self.enemy_injury(pc, g, u, 6)
            else:
                self.kill(u, "COUP DE GRACE")
        elif res == CRIT:
            harm, bs = self.weapon_harm(pc, g, maximum=True)
            self.hurt_unit(u, harm, "critical" + (" backstab" if bs else ""))
            if u.alive:
                self.enemy_injury(pc, g, u, 6 if kind == "heavy" else 3)
        elif res == SUCC:
            harm, bs = self.weapon_harm(pc, g, margin=margin)
            self.hurt_unit(u, harm, "hit" + (" backstab" if bs else ""))
        elif res == COST:
            self.hurt_unit(u, 1, "graze")
            self.lose_f(pc)
        elif res == FAIL:
            if pc.footing > 1:
                self.lose_f(pc)
        else:
            if self.rng.random() < 0.5:
                pc.disarmed = True
            else:
                self.knock_prone(pc)
        if pc.flank_target is g:
            pc.flank_target = None
        self.striking = None

    def cast(self, pc):
        if not pc.spell:
            return
        if self.o.cast == "heavy":
            # cast like a Heavy Strike: costs 1 Footing, and any harm earlier in the round spoils it
            if pc.footing == 0:
                return
            pc.footing -= 1
        if pc.hurt or (self.o.cast in ("heavy", "late") and pc.harmed):
            self.log(f"    {pc.name}'s {pc.spell} is DISRUPTED")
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
            for _ in range(1 + (pc.level - 1) // 5):
                g, u = self.choose_target(pc)
                if u:
                    self.mark_hit(u)
                    self.hurt_unit(u, self.o.mm_harm if self.o.mm_at_will else 2, f"{pc.name}'s magic missile")

    def pc_act(self, pc, action):
        if pc.out:
            return
        if pc.prone and action not in ("recover",):
            pc.prone = False
        if action == "draw":
            pc.disarmed = False
        elif action == "staunch":                 # any action can stop your Bleeding
            pc.bleeding = False
        elif action == "aid":
            self.aid_dice.append(pc)
        elif action == "prepare":                 # Prepare: 1 Footing; your other die's roll moves one step up
            if pc.footing < 1:
                return
            self.lose_f(pc)
            pc.prepared = True
        elif action == "cast":
            self.cast(pc)
        elif action == "withdraw":
            pc.withdraw = True
        elif action == "recover":
            # Recover: +d6 Footing (Kal-Arath: d6 + AGI, at least 1), up to the maximum;
            # the other die only on Acts 1-3 (see the plans)
            pc.prone = False
            gain = max(1, self.d(6) + getattr(pc, "recover_bonus", 0))      # Kal-Arath adds AGI
            pc.footing = max(pc.footing, min(pc.max_footing, pc.footing + gain))
            self.log(f"    {pc.name} RECOVERS -> Footing {pc.footing}")
        elif action == "reposition":
            self.reposition(pc)
        elif action.endswith("@focus"):
            self.pc_strike(pc, action.split("_")[1].split("@")[0], focus=True)
        elif action == "strike_focus":
            self.pc_strike(pc, "standard" if pc.weapon.wclass != "heavy" else "heavy", focus=True)
        elif action.startswith("strike_"):
            self.pc_strike(pc, action.split("_")[1])
        # 'dash', 'setup', 'hasty', 'standard' and 'focused' do nothing useful here

    def reposition(self, pc):
        many = sum(len(g.alive_units) for g in self.enemies()) > 1
        squads = any(len(g.alive_units) > 1 for g in self.enemies())
        if pc.policy == "random":
            choice = self.rng.choice(["high", "wall", "flank"])
            if choice != "flank" and choice not in self.terrain:
                choice = "flank"
        elif pc.position:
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

    # ---------- defense ----------
    def use_aid(self, pc, step, heavy):
        if step >= 1 or not (step <= -1 or heavy):
            return step
        helpers = [p for p in self.aid_dice if p is not pc and p.standing]
        if helpers:
            self.aid_dice.remove(helpers[0])
            return step + 1
        return step

    def defend(self, pc, g, base_step, label, heavy, extra_snags=0, attackers=1,
               harry=False, injury_die=None, on_fail=None, magic=False):
        if g.name in pc.cursed:
            extra_snags += 1
        if g.footwork == "flank" and pc.position != "wall":
            extra_snags += 1
        if pc.position == "wall" and "missile" not in g.special:   # a wall doesn't stop missiles
            attackers, extra_snags = 1, 0
        swarm = "swarm" in g.special
        if swarm:                                 # it's all over you: 1 snag, and no position holds
            extra_snags += 1
            self.lose_position(pc, f"{g.name} is all over you")
        if g.harm == 0:                           # a swarm that does no harm (bats) only costs Footing
            harry = True
        pile = min(2, attackers - 1)
        step = base_step - (1 if pc.footing == 0 else 0)
        cry = 0
        if g.kind in ("orc", "captain", "ogre", "gen"):
            cry, self.war_cry = self.war_cry, 0
        snags = g.threat + extra_snags + pile + (1 if pc.prone else 0) + cry
        edges = (0 if magic else pc.armour) + (1 if pc.position == "high" else 0)
        bonus = self.nb(pc, "def") + (edges - snags) + self.level_bonus(pc)
        step = self.use_aid(pc, step, heavy)
        res, txt, over = self.roll(bonus, step)
        self.log(f"    {g.name} {label}{f' x{attackers}' if attackers > 1 else ''} -> {pc.name}: "
                 f"bonus {bonus:+d}, {txt} -> {NAMES[res]}")
        if res == FAIL and pc.debt:
            res, _ = self.coin(pc, res, False)
        elif not pc.debt and res in (COST, FAIL) and not harry:
            if pc.policy == "random":
                flip = self.rng.random() < 0.3
            elif pc.policy == "simple":
                flip = True
            else:
                flip = heavy or pc.hp <= 4
            if flip:
                res, _ = self.coin(pc, res, True)
        pc.attacked = True
        if res == CRIT:
            if not pc.disarmed and self.blocks(pc):     # a riposte only on a block, never on a dodge
                self.mark_hit(g.alive_units[0])
                self.hurt_unit(g.alive_units[0], 1 if "swarm" in g.special else self.WHARM[pc.weapon.wclass],
                               f"{pc.name}'s riposte")
            return res
        if res == SUCC:
            return res
        if harry:
            if res == CF:
                self.knock_prone(pc)
            else:
                self.lose_f(pc)
            return res
        if res == COST:
            self.harm_pc(pc, 1, "graze")
            return res
        harm = g.harm + (1 if heavy else 0) + (attackers - 1) + max(0, over - 4) // 3
        if res == CF:
            harm += 2
        harm = min(harm, 4)
        wounds = self.harm_pc(pc, harm, label)
        if on_fail and not pc.out:
            on_fail(pc)
        if pc.out or not wounds or swarm:
            return res
        if res == CF:
            self.pc_injury(pc, 6, g.dtype)
        elif injury_die:
            self.pc_injury(pc, injury_die, g.dtype)
        elif heavy:
            self.pc_injury(pc, 6 if g.larger else 3, g.dtype)
        return res

    def forced_check(self, pc, g, label, attackers=1):
        """A STR roll against a monster's trick (Shove, Grab, Web, ...)."""
        if pc.position == "wall":
            attackers = 1
        bonus = self.nb(pc, "atk") + -(g.threat + min(2, attackers - 1))
        res, txt = self.check(bonus, 0)
        self.log(f"    {g.name} {label} -> {pc.name}: STR bonus {bonus:+d}, {txt} -> {NAMES[res]}")
        if res == FAIL and pc.debt:
            res, _ = self.coin(pc, res, False)
        return res

    # ---------- monster behaviour ----------
    def pick_pc(self, g):
        standing = self.standing_pcs()
        if not standing:
            return None
        if g.kind == "captain":
            return min(standing, key=lambda p: p.hp)
        return self.rng.choice(standing)

    def finisher_target(self):
        vulnerable = [p for p in self.standing_pcs() if p.prone or p.footing == 0]
        if vulnerable:
            return self.rng.choice(vulnerable), False
        downed = [p for p in self.pcs if p.out in ("dying", "stable")]
        if downed:
            return self.rng.choice(downed), True
        return None, False

    def finish_off(self, g, pc):
        if self.o.captives and g.captor:
            pc.taken = True
            self.log(f"    {g.name} carries off the downed {pc.name}")
            return
        pc.out = "dead"
        self.log(f"    {g.name} finishes off the downed {pc.name}: DEAD")

    def wolf_act(self, g, act):
        if act == 6:
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc:
                return self.defend(pc, g, -1, "Go for the Throat", True, injury_die=6,
                                   attackers=len(g.alive_units))
            act = 5
        pc = self.pick_pc(g)
        if not pc:
            return
        n = len(g.alive_units)
        if act == 1:
            g.guard = min(3, g.guard + 1)
            for u in g.alive_units:
                u.gpool = min(3, u.gpool + 1)
            self.log(f"    {g.name} circles: Guard {g.guard}")
            self.lose_position(pc, "wolf circles")
        elif act == 2:
            self.defend(pc, g, 1, "Harry", False, harry=True, attackers=n)
        elif act == 3:
            self.defend(pc, g, 1, "Snap", False, attackers=n)
        elif act == 4:
            self.defend(pc, g, 0, "Bite", False, attackers=n)
        elif act == 5:
            self.defend(pc, g, -1, "Drag Down", True, extra_snags=1 if pc.attacked else 0,
                        attackers=n, on_fail=self.knock_prone)

    def squads_of(self, g):
        """The squads a leader commands: orc squads for an orc captain, guard squads for a guard captain."""
        if "cult" in g.special:
            return [x for x in self.groups if x.kind == "gen" and "cultist" in x.special and x.active]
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
            self.defend(pc, g, 1, "Pommel", False)
        elif act == 4:
            self.defend(pc, g, 0, "Cut", False)
        elif act == 5:
            self.defend(pc, g, -1, "Lunge", True)

    def arrive_reinforcements(self):
        due = [r for r in self.reinforcements if r <= self.round]
        if not due:
            return
        self.reinforcements = [r for r in self.reinforcements if r > self.round]
        if not any(x.kind == "captain" and x.active and "warden" in x.special for x in self.groups):
            return
        t, ar, gd, whd, harm, dice, larger, dtype, ml, smart, special, block = MONSTERS["guards"]
        for _ in due:
            k = len([x for x in self.groups if "guard" in x.special]) + 1
            units = [Unit(f"Guard{k}{c}", 1, hd=whd) for c in "ab"[:self.o.reinforce_size]]
            for u in units:
                u.hp = u.max_hp = max(1, 2 * u.hd - 1)
                u.gpool = gd
            self.groups.append(Group("gen", f"Reinforcements{k}", units, threat=t, armour=ar, guard=gd, captor="people",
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
                return self.defend(pc, g, -1, "Stomp the Fallen", True, attackers=n)
            if not self.has_leader():
                self.log(f"    {g.name} squabble over loot")
                return
            act = 5
        pc = self.pick_pc(g)
        if not pc:
            return
        if act == 1:
            self.war_cry = 1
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
            self.defend(pc, g, 1, "Hack", False, attackers=n)
        elif act == 4:
            self.defend(pc, g, 0, "Chop", False, attackers=n, extra_snags=pc.cleave)
            pc.cleave = 0
        elif act == 5:
            self.defend(pc, g, -1, "Overhead Smash", True, attackers=n, extra_snags=pc.cleave)
            pc.cleave = 0

    def captain_act(self, g, act):
        if "cult" in g.special:
            return self.gen_act(g, act)
        if "warden" in g.special:
            return self.warden_act(g, act)
        squad = next((x for x in self.groups if x.kind == "orc" and x.active), None)
        if act == 1:
            for x in self.groups:
                if x.kind == "orc":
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
                self.defend(pc, g, 1, "Backhand", False)
            elif act == 4:
                if self.defend(pc, g, 0, "Cleave", False) in (COST, FAIL, CF):
                    pc.cleave = 1
            elif act == 5:
                self.defend(pc, g, -1, "Executioner's Blow", True)

    def ogre_act(self, g, act):
        if act == 6:
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc and pc.prone:
                return self.defend(pc, g, -1, "Stomp", True)
            act = 5
        pc = self.pick_pc(g)
        if not pc:
            return
        if act == 1:
            self.war_cry = 1
            self.crowd(g, pc)
            self.log(f"    {g.name} ROARS")
        elif act == 2:
            res = self.forced_check(pc, g, "Grab")
            if res <= FAIL:
                self.knock_prone(pc)
                self.log(f"      {pc.name} is slammed to the ground")
            elif res == COST:
                self.lose_f(pc)
        elif act == 3:
            self.defend(pc, g, 1, "Backhand", False)
        elif act == 4:
            self.defend(pc, g, 0, "Club", False)
        elif act == 5:
            self.defend(pc, g, -1, "Smash", True)

    def gen_effect(self, pc, g, eff):
        if pc.out:
            return
        if eff == "coil":
            self.knock_prone(pc)
            pc.held_by = g
            self.log(f"      {pc.name} is caught in {g.name}'s coils")
        elif eff == "drink":
            for u in g.alive_units:
                u.hp = min(u.max_hp, u.hp + 2)
            self.log(f"      {g.name} drinks: heals 2")
        elif eff == "acid":
            if pc.armour > 0:
                pc.armour -= 1
                self.log(f"      acid eats {pc.name}'s armour: Armour {pc.armour}")
        elif eff == "prone" or eff == "held":
            self.knock_prone(pc)
            self.log(f"      {pc.name} is {'held' if eff == 'held' else 'knocked down'}")
        elif eff in ("poison", "paralyse"):
            res, _ = self.check(self.nb(pc, 'death') - g.threat // 2, 0)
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

    def crowd(self, g, pc):
        """Crowd: +1 Guard, and the PC is knocked out of position."""
        for u in g.alive_units:
            u.gpool = min(3, u.gpool + 1)
        self.lose_position(pc, f"{g.name} crowds in")

    def gen_act(self, g, act):
        """Bestiary monsters: each act of the block is a primitive (see MONSTERS)."""
        prim = g.block.get(act, ("std",))
        op, arg = prim[0], (prim[1] if len(prim) > 1 else None)
        n = len(g.alive_units)
        if op == "finisher":
            pc, downed = self.finisher_target()
            if pc and downed:
                return self.finish_off(g, pc)
            if pc:
                return self.defend(pc, g, -1, "finisher", True, attackers=n,
                                   on_fail=(lambda p: self.gen_effect(p, g, arg)) if arg else None)
            op, arg = g.block[5][0], (g.block[5][1] if len(g.block[5]) > 1 else None)
        if op == "standfast":
            op = "guard" if self.has_leader() else "flee_if_hurt"
        if op == "flee_if_hurt":
            if any(u.hp < u.max_hp for u in g.alive_units) or len(g.alive_units) < len(g.units):
                g.fled = True
                self.log(f"    {g.name} {'runs for help' if 'guard' in g.special else 'cuts and runs'}")
                return
            op, arg = "light", None
        if op == "reassemble":
            dead = [] if any(u.revived for u in g.units) else [u for u in g.units if not u.alive]
            if dead:
                u = dead[0]
                u.alive, u.revived, u.hp = True, True, 1
                self.log(f"    {u.name} REASSEMBLES (1 Wound)")
                return
            op = "guard"
        held = [p for p in self.standing_pcs() if p.held_by is g]
        if held:                                  # constrictor: every action is a Squeeze on the held PC
            pc = held[0]
            pc.prone, pc.footing = True, 0
            self.hurt_pc(pc, 1, f"{g.name} squeezes")
            return
        if op == "martyr":
            priest = next((x for x in self.groups if x.kind == "captain" and "cult" in x.special and x.active), None)
            if priest and g.alive_units:
                v = g.alive_units[-1]
                self.kill(v, "Blood for the Master")
                for pu in priest.alive_units:
                    pu.hp = min(pu.max_hp, pu.hp + 1)
                    pu.gpool = min(3, pu.gpool + 2)
                self.log(f"    {priest.name} drinks the blood: +2 Guard, heals 1")
                return
            op = "pack"
        if op == "lick":
            for u in g.alive_units:
                if not g.burned:
                    u.hp = min(u.max_hp, u.hp + 1)
            self.log(f"    {g.name} licks its wounds")
            op = "crowd"
        if op == "raise":
            dead = [u for x in self.groups if "cultist" in x.special for u in x.units if not u.alive]
            if dead and not self.raised:
                self.raised = True
                t, ar, gd, whd, harm, dice, larger, dtype, ml, smart, special, block = MONSTERS["zombies"]
                zu = Unit("Risen", 1, hd=whd)
                zu.hp = zu.max_hp = 2 * whd - 1
                self.groups.append(Group("gen", "Risen", [zu], threat=t, armour=ar, guard=gd, dtype=dtype,
                                         harm=harm, block=block, morale_score=ml, special=frozenset(special)))
                self.log(f"    {g.name} RAISES a fallen cultist")
                return
            op = "bolt"
        if op == "statue":
            if g.hit:
                for u in g.alive_units:
                    u.gpool = min(3, u.gpool + 2)
                self.log(f"    {g.name} turns to stone: +2 Guard")
                return
            op = "heavy"
        if op == "windup" and (g.windup or arg == "heads" and any(x.windup for x in self.groups if "hydra" in x.special)):
            op = "cry"                                # the hydra rears up once a round; other heads hiss
        if op == "windup":
            g.windup = arg
            self.log(f"    {g.name} readies its {arg}")
            return
        if op in self.ATTACK_OPS:
            g.reachable = True
        pc = self.pick_pc(g)
        if not pc:
            return
        on_fail = (lambda p: self.gen_effect(p, g, arg)) if arg else None
        if op == "crowd":
            self.crowd(g, pc)
        elif op == "pos":
            self.lose_position(pc, f"{g.name} flows around")
        elif op == "cry_guard":
            self.war_cry = 1
            for u in g.alive_units:
                u.gpool = min(3, u.gpool + 1)
            self.log(f"    {g.name} spreads its wings")
        elif op == "ward":
            for x in self.groups:
                if x.active and ("cultist" in x.special or x is g):
                    for u in x.alive_units:
                        u.gpool = min(3, u.gpool + 1)
            self.log(f"    {g.name}: DARK WARD")
        elif op in ("grab", "net"):
            res = self.forced_check(pc, g, op, attackers=n if op == "grab" else 1)
            if res <= FAIL:
                self.knock_prone(pc)
                self.log(f"      {pc.name} is held")
            elif res == COST:
                self.lose_f(pc)
        elif op == "curse":
            res = self.forced_check(pc, g, "curse", attackers=1)
            if res <= FAIL:
                pc.cursed = pc.cursed | {g.name}
                self.log(f"      {pc.name} is CURSED")
            elif res == COST:
                self.lose_f(pc)
        elif op == "pain":
            res = self.forced_check(pc, g, "word of pain", attackers=1)
            if res <= FAIL:
                self.hurt_pc(pc, 1, "word of pain")
            elif res == COST:
                self.lose_f(pc)
        elif op == "bolt":
            self.defend(pc, g, -1, "unholy fire", True, magic=True)
        elif op == "guard":
            for u in g.alive_units:
                u.gpool = min(3, u.gpool + 1)
            if arg == "pos":
                self.lose_position(pc, f"{g.name} moves around")
            self.log(f"    {g.name} gains Guard")
        elif op in ("cry", "cry_crowd"):
            if op == "cry_crowd":
                self.crowd(g, pc)
            self.war_cry = 1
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
            self.defend(pc, g, 1, "harry", False, harry=True, attackers=n)
        elif op == "light":
            self.defend(pc, g, 1, "light", False, attackers=n, on_fail=on_fail)
        elif op == "std":
            self.defend(pc, g, 0, "standard", False, attackers=n, on_fail=on_fail)
        elif op == "heavy":
            self.defend(pc, g, -1, "heavy", True, attackers=n, on_fail=on_fail)
        elif op == "pack":
            if pc.attacked or n > 1:
                self.defend(pc, g, -1, "gang up", True, attackers=n, on_fail=on_fail)
            else:
                self.defend(pc, g, 0, "standard", False, attackers=n)
        elif op == "prey":
            if pc.prone or pc.footing == 0:
                self.defend(pc, g, -1, "feast", True, attackers=n, on_fail=on_fail)
            else:
                self.defend(pc, g, 0, "standard", False, attackers=n, on_fail=on_fail)

    def enemy_act(self, g, act, command=False):
        if not g.active or not self.standing_pcs():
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
        if g.hit and act >= 5 and not (act == 6 and g.block.get(6, ("",))[0] == "statue"):
            self.log(f"    {g.name} is DISRUPTED: heavy attack lost")
            return
        {"wolf": self.wolf_act, "orc": self.orc_act, "captain": self.captain_act,
         "ogre": self.ogre_act, "gen": self.gen_act}[g.kind](g, act)

    def enemy_dice(self):
        """Roll the monsters' action dice. (A Flank lasts for the round it's made in.)"""
        pref = [6, 2, 1, 3, 4, 5]
        out = []
        for g in self.groups:
            g.footwork = ""
        for g in self.groups:
            if not g.active:
                continue
            if g.kind == "captain" and "warden" in g.special and self.calls_left > 0:
                r = (self.d(6), self.d(6))                 # a guard captain calls for help as soon as she can
                out.append((6 if 6 in r else max(r, key=pref.index), g, False))
                out.append((max(self.d(6), self.d(6), key=pref.index), g, bool(self.squads_of(g))))
            elif g.kind == "captain":
                out.append((max(self.d(6), self.d(6), key=pref.index), g, False))
                out.append((max(self.d(6), self.d(6), key=pref.index), g, bool(self.squads_of(g))))
            else:
                dice = g.dice
                if "weary" in g.special and g.units:      # wears down: one die less at half its Wounds
                    u = g.units[0]
                    if (u.max_hp - max(0, u.hp)) * 2 >= u.max_hp:
                        dice -= 1
                for _ in range(max(1, dice)):
                    if g.smart_enemy:
                        out.append((max(self.d(6), self.d(6), key=[1, 3, 6, 2, 4, 5].index), g, False))
                    else:
                        out.append((self.d(6), g, False))
        return out

    # ---------- PC plans ----------
    def plan_random(self, pc):
        plan = []
        for _ in range(pc.dice):
            act = self.d(6)
            action = self.rng.choice(self.BLOCK[act] + (["prepare"] if act == 1 else []))
            if action in ("hasty", "standard", "focused") and pc.spell and self.rng.random() < 0.5:
                action = "cast"
            plan.append((act, action))
        if any(a == "recover" for _, a in plan):  # Recover: the other dice only on Acts 1-3
            rest = []
            for _ in range(pc.dice - 1):
                act = self.d(3)
                rest.append((act, self.rng.choice([o for o in self.BLOCK[act] if o != "recover"])))
            return rest + [(3, "recover")]
        return plan

    def losing(self, pc):
        threat = sum(u.hp for g in self.enemies() for u in g.alive_units)
        return pc.hp <= 1 and pc.footing == 0 and threat >= 3

    def option_plan(self, pc, kind, press):
        pc.plan_press = press
        if kind == "recover":                       # the other die on Acts 1-3; strike first (a miss costs less)
            if pc.disarmed:
                other = (1, "draw")
            elif pc.bleeding:
                other = (2, "staunch")
            elif pc.weapon.wclass != "heavy":
                other = (3, "strike_light")
            else:
                other = (2, "reposition")
            return [other, (3, "recover")] if pc.dice > 1 else [(3, "recover")]
        plan = [(1, "draw")] if pc.disarmed else []
        plan.append((5, "strike_heavy") if kind == "heavy" else (3, "strike_light") if kind == "light"
                    else (4, "strike_standard"))
        if len(plan) < pc.dice:
            if pc.bleeding and pc.policy == "smart":
                plan.append((2, "staunch"))
            else:
                plan.append((2, "reposition") if pc.policy == "smart" else (2, "dash"))
        return plan[:pc.dice]

    def plan_pc(self, pc):
        plan = self._plan_pc(pc)
        pc.setup_mode = ""
        if pc.policy == "smart" and any(g.aloft for g in self.enemies()):
            strikes = [x for x in plan if x[1].startswith("strike_")]
            if strikes:                                # it's in the air: wait for it to swoop
                plan = [x for x in plan if x not in strikes] + [(5, "setup")]
                pc.setup_ready, pc.setup_mode = True, "aloft"
            return plan
        if self.o.setup != "off" and pc.policy == "smart" and not pc.spell:
            strikes = [x for x in plan if x[1].startswith("strike_")]
            if strikes and self.rng.random() < self.o.setup_share:
                plan = [x for x in plan if x not in strikes] + [(5, "setup")]
                pc.setup_ready = True
        return plan

    def setup_fires(self, g, act):
        """Set Up: a ready die strikes before the triggering monster action resolves."""
        if not g.active:
            return
        trig = self.o.setup == "any" or (self.o.setup == "heavy" and act >= 5)
        attack = g.block.get(act, ("std",))[0] in self.ATTACK_OPS
        for pc in self.standing_pcs():
            t = (g.aloft and attack) if pc.setup_mode == "aloft" else trig
            if pc.setup_ready and t and g.alive_units:
                pc.setup_ready = False
                old, pc.focus = pc.focus, g.alive_units[0]
                self.log(f"    {pc.name}'s SET UP fires on {g.name} (act {act})")
                was, g.reachable = g.reachable, True
                self.pc_strike(pc, "standard", focus=True)
                g.reachable = was
                pc.focus = old

    def _plan_pc(self, pc):
        if pc.out:
            return []
        if pc.policy == "random":
            plan = self.plan_random(pc)
            pc.plan_press = self.rng.randint(0, min(2, pc.footing))
            return plan
        f = pc.footing
        heavy_ok = pc.weapon.wclass != "light"
        at_will_rest = self.o.mm_at_will and pc.spell == "mm" and (pc.footing == 0 or pc.prone)
        if pc.spell and not (self.o.cast == "heavy" and pc.footing == 0) and not at_will_rest:
            pc.plan_press = 0
            act = {"any": 2, "light": 3, "heavy": 5, "late": 5}[self.o.cast]
            return [(act, "cast"), (4, "strike_standard")][:pc.dice]
        if pc.policy == "simple":
            if f == 0 or pc.prone:
                return self.option_plan(pc, "recover", 0)
            return self.option_plan(pc, "heavy" if heavy_ok else "standard", 0)
        # smart: Recover at 1 Footing or less, staunch Bleeding with the second die, Heavy Strikes with
        # 2+ Footing, and Press 1 to finish off a target (or when attacking the leader with Footing to spare)
        if f <= 1 or pc.prone:
            return self.option_plan(pc, "recover", 0)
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
        # Prepare (1 Footing) and a Standard Strike on Act 4 against a big monster with 3+ dice (not a boss):
        # the strike comes before its Act 5. Elsewhere a Reposition and a Heavy Strike do better.
        big = tg is not None and tg.larger and tg.dice >= 3 and "boss" not in tg.special
        if f >= 2 and big:
            plan = self.option_plan(pc, "standard", press)
            if pc.dice > 1 and not pc.bleeding and not pc.disarmed:
                plan = [x for x in plan if x[1].startswith("strike_")] + [(1, "prepare")]
            return plan
        if not heavy_ok or (pc.weapon.wclass != "heavy" and not heavy):
            return self.option_plan(pc, "standard", press)
        return self.option_plan(pc, "heavy" if heavy else "standard", press)

    # ---------- morale & retreat ----------
    def morale(self):
        for g in self.groups:                     # swarms don't check morale: they scatter at half their Wounds
            if g.active and "swarm" in g.special:
                for u in g.alive_units:
                    if u.max_hp - u.hp >= -(-u.max_hp // 2):
                        g.fled = True
                        self.log(f"  {g.name} SCATTERS")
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
            if lost and "fad" not in self.morale_checked:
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
        if leader and "cult" in leader.special:
            return                                # fanatics: no morale checks while the priest stands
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
            self.log(f"  morale ({key}): {r} vs {ml} -> {'ROUT' if r > ml else 'hold'}")
            if r > ml:
                for g in alive_groups:
                    g.fled = True
                return

    def pc_retreat(self):
        """Only random PCs Withdraw (smart and simple ones fight on)."""
        if not self.any_enemy():
            return
        for pc in self.standing_pcs():
            if pc.policy == "random":
                want = pc.withdraw and self.rng.random() < 0.5
            else:
                want = pc.withdraw and self.losing(pc)
            if not want:
                continue
            res, txt = self.check(self.nb(pc, 'dex'), 1)
            self.log(f"  {pc.name} retreats: {txt} -> {NAMES[res]}")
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
                if pc.policy == "smart" and pc.spell:
                    self.cast(pc)
                elif pc.policy == "random":
                    self.pc_act(pc, self.rng.choice(["strike_heavy", "strike_standard", "reposition", "dash"]))
                else:
                    self.pc_strike(pc, "standard" if pc.weapon.wclass == "light" else "heavy")
                pc.struck = False
            for g in self.groups:
                g.unaware = False

    # ---------- main loop ----------
    def run(self, max_rounds=40):
        for pc in self.pcs:
            pc.setup(self.solo)
            w = {"fighter": 3, "cleric": 3, "thief": 2, "magic-user": 2}[pc.cls]
            w += (1 if pc.CON >= 13 else -1 if pc.CON <= 8 else 0) + (pc.level - 1) // 3
            pc.hp = pc.max_hp = max(1, w)
            if pc.fad_life:
                pc.hp = pc.max_hp = (pc.fad_life + 1) // 2
            self.log(f"{pc.name} ({pc.cls}, {pc.policy}) STR {pc.STR} DEX {pc.DEX} CON {pc.CON} Wounds {pc.hp} "
                     f"Armour {pc.armour} {pc.weapon.name} Footing {pc.footing}/{pc.max_footing}"
                     f"{' spell ' + pc.spell if pc.spell else ''}")
        self.log("vs " + "; ".join(f"{g.name}: " + ", ".join(f"{u.name} {u.hp}W" for u in g.units)
                                   for g in self.groups) + f" | terrain {sorted(self.terrain) or 'open'}")
        if not self.o.no_surprise:
            self.surprise()
        while self.round < max_rounds and self.standing_pcs() and self.any_enemy():
            if not self.play_round():
                break
        return self.finish()

    def play_round(self):
        """One round: roll and set dice, resolve acts 1-6, then the end of the round.
        Returns False when the fight is over."""
        self.round += 1
        self.arrive_reinforcements()
        self.war_cry = 0
        self.aid_dice = []
        for pc in self.pcs:
            pc.struck = pc.attacked = pc.setup_ready = pc.hurt = pc.withdraw = pc.harmed = False
            pc.prepared = False
            pc.flank_target, pc.cleave = None, 0
        for g in self.groups:
            g.hit = g.burned = False
        edice = self.enemy_dice()
        plans = {pc.name: self.plan_pc(pc) for pc in self.pcs}
        self.log(f"\n-- Round {self.round}: " + "; ".join(
            f"{p.name} W {p.hp} F {p.footing}{' ' + p.out if p.out else ''} {plans[p.name]}" for p in self.pcs)
            + " | enemies " + ", ".join(f"{g.name}{'(cmd)' if c else ''}:{a}" for a, g, c in edice))
        lost_heads = [u for x in self.groups if "hydra" in x.special for u in x.units if not u.alive]
        for act in range(1, 7):
            for g in self.groups:
                g.reachable = False
            # monsters act first in each act; a ready Set Up strikes before its trigger resolves
            for a, g, cmd in edice:
                if a == act and "slow" not in g.special:
                    self.setup_fires(g, act)
                    self.enemy_act(g, act, cmd)
            for pc in self.pcs:
                for a, action in plans[pc.name]:
                    if a == act:
                        if pc.held_by is not None and pc.held_by.active and not pc.out:
                            res, _ = self.check(self.nb(pc, "atk"), 0)   # break free: STR, Threat doesn't count
                            self.log(f"    {pc.name} tries to break free -> {NAMES[res]}")
                            if res >= SUCC:
                                pc.held_by, pc.prone = None, False
                            continue
                        pc.held_by = None
                        self.pc_act(pc, action)
            for a, g, cmd in edice:                    # slow monsters (zombies) act after the PCs
                if a == act and "slow" in g.special:
                    self.setup_fires(g, act)
                    self.enemy_act(g, act, cmd)
            if act == 6:
                for g in self.groups:
                    if g.windup:
                        self.signature(g)
            if not self.standing_pcs() or not self.any_enemy():
                return False
        self.morale()
        self.pc_retreat()
        for g in self.groups:
            for u in g.alive_units:
                if u.bleeding and g.active:
                    self.hurt_unit(u, 1, "bleeding")
            if "hydra" in g.special and g is next(x for x in self.groups if "hydra" in x.special):
                heads = [x for x in self.groups if "hydra" in x.special]
                new_dead = [u for x in heads for u in x.units if not u.alive and u not in lost_heads]
                if len(new_dead) == 1 and any(x.alive_units for x in heads) and not any(x.burned for x in heads):
                    u = new_dead[0]                    # one head cut off this round grows back; two don't
                    u.alive, u.hp = True, u.max_hp
                    self.log(f"  {u.name} GROWS BACK")
            if "regen" in g.special and g.active and not g.burned:   # troll: 2 Wounds back unless burned
                for u in g.alive_units:
                    u.hp = min(u.max_hp, u.hp + 2)
        for pc in self.standing_pcs():
            if pc.bleeding:
                self.harm_pc(pc, 1, "bleeding")
            if pc.guts_timer:
                pc.guts_timer -= 1
                if pc.guts_timer == 0 and not pc.out:
                    pc.out = "dead"
            pc.footing = min(pc.footing, pc.max_footing)
        return bool(self.standing_pcs()) and self.any_enemy()

    def finish(self):
        alive_enemies = self.any_enemy()
        fighting = [p for p in self.pcs if not p.out]
        deaths = 0
        caps = self.captors() if alive_enemies else []
        binds = any(g.captor == "people" for g in caps)
        for pc in self.pcs:
            if pc.out == "dead" or pc.guts_timer:
                deaths += 1
            elif caps and pc.out in ("dying", "stable") or pc.taken:
                # taken alive: people bind a dying prisoner's wounds; beasts leave it to the flip at dawn
                deaths += 0.5 if (pc.out == "dying" and not binds) else 0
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


# ---------------- characters and monsters ----------------
WEAPONS = {
    "sword": Weapon("sword", "standard", "slashing"),
    "mace": Weapon("mace", "standard", "bludgeoning"),
    "greatsword": Weapon("greatsword", "heavy", "slashing"),
    "short sword": Weapon("short sword", "light", "slashing"),
    "dagger": Weapon("dagger", "light", "piercing"),
    "torch": Weapon("torch", "standard", "fire"),     # fire: a standard weapon that burns
}
# key: (label, class, prime requisite, weapon, Armour, armour kind)
BUILDS = {
    "fighter-leather": ("Fighter, leather+shield", "fighter", "STR", "sword", 2, "light"),
    "fighter": ("Fighter, chain+shield", "fighter", "STR", "sword", 3, "medium"),
    "fighter-plate": ("Fighter, plate+shield", "fighter", "STR", "sword", 4, "plate"),
    "greatsword": ("Fighter, greatsword, chain", "fighter", "STR", "greatsword", 2, "medium"),
    "cleric": ("Cleric, mace, chain+shield", "cleric", None, "mace", 3, "medium"),
    "thief": ("Thief, short sword, leather", "thief", "DEX", "short sword", 1, "light"),
    "mu": ("Magic-user, dagger (Sleep)", "magic-user", None, "dagger", 0, "none"),
}


def roll3d6(rng):
    return sum(rng.randint(1, 6) for _ in range(3))


def make_pc(rng, key, policy, name="PC", spell=None, level=1):
    """A BX character: 3d6 for STR, DEX and CON (13 or better in the prime requisite). Wounds are set when the fight starts."""
    _, cls, prime, weapon, armour, kind = BUILDS[key]
    s = {"STR": roll3d6(rng), "DEX": roll3d6(rng), "CON": roll3d6(rng)}
    if prime:
        s[prime] = max(s[prime], 13)
    pc = PC(name, cls, s["STR"], s["DEX"], s["CON"], 0, WEAPONS[weapon], armour, kind, policy=policy, level=level)
    if cls == "magic-user":
        if spell is None:
            spell = "sleep" if policy != "random" else rng.choice(["sleep", "mm"])
        pc.spell = spell
        pc.spell_queue = ["mm"] * (0 if level < 4 else 1 if level < 7 else 2)
    return pc


# name: (threat, armour, guard, hit dice, harm, dice, larger, dtype, morale, smart, special, block)
MONSTERS = {
    # swarms: one monster for the whole mass, Wounds 3; a large swarm (--count 2) has Wounds 6 and one more die
    "ratswarm": (0, 0, 0, 2, 1, 1, False, "piercing", 12, False, ("swarm",),
                 {1: ("web",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("prey",)}),
    "batswarm": (0, 0, 0, 2, 0, 1, False, "piercing", 12, False, ("swarm",),
                 {1: ("guard",), 2: ("web",), 3: ("harry",), 4: ("harry",), 5: ("web",), 6: ("flee_if_hurt",)}),
    "insectswarm": (1, 0, 0, 2, 1, 1, False, "piercing", 12, False, ("swarm",),
                    {1: ("guard",), 2: ("web",), 3: ("light",), 4: ("std",), 5: ("std",), 6: ("prey",)}),
    "goblins": (0, 2, 1, 1, 1, 1, False, "slashing", 7, False, (),
                {1: ("guard",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "bandits": (1, 2, 1, 1, 1, 1, False, "slashing", 8, True, (),
                {1: ("guard",), 2: ("flank",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("flee_if_hurt",)}),
    "bear": (2, 2, 0, 4, 2, 3, True, "slashing", 7, False, ("weary",),
             {1: ("cry_crowd",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "spiders": (1, 1, 1, 2, 2, 1, False, "piercing", 7, False, (),
                {1: ("guard",), 2: ("web",), 3: ("light",), 4: ("std",), 5: ("heavy", "poison"), 6: ("finisher",)}),
    "skeletons": (1, 1, 1, 1, 1, 1, False, "slashing", 12, False, ("undead",),
                  {1: ("guard",), 2: ("reassemble",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("finisher",)}),
    "ghouls": (1, 2, 1, 2, 2, 1, False, "slashing", 9, False, ("undead",),
               {1: ("guard", "pos"), 2: ("harry",), 3: ("light", "paralyse"), 4: ("std", "paralyse"),
                5: ("prey",), 6: ("finisher",)}),
    "wraith": (2, 3, 2, 4, 1, 1, False, "slashing", 12, True, ("undead",),
               {1: ("guard", "pos"), 2: ("dread",), 3: ("light", "drain1"), 4: ("std", "drain1"),
                5: ("heavy", "drain2"), 6: ("finisher",)}),
    "owlbear": (4, 2, 0, 5, 3, 3, True, "slashing", 9, False, ("weary",),
                {1: ("cry_crowd",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "rats": (0, 1, 1, 1, 1, 1, False, "piercing", 8, False, (),
             {1: ("guard", "pos"), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "bats": (1, 2, 2, 2, 1, 1, False, "piercing", 8, False, (),
             {1: ("guard", "pos"), 2: ("harry",), 3: ("light",), 4: ("std",), 5: ("heavy", "bleed"), 6: ("flee_if_hurt",)}),
    "archers": (1, 1, 1, 1, 1, 1, False, "piercing", 12, False, ("undead", "missile"),
                {1: ("guard",), 2: ("web",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "boars": (2, 1, 0, 3, 2, 1, False, "piercing", 9, False, (),
              {1: ("cry",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "bleed"), 6: ("finisher",)}),
    "scorpions": (2, 2, 2, 4, 3, 3, True, "piercing", 11, False, ("weary",),
                  {1: ("cry_crowd",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "poison"), 6: ("finisher",)}),
    "grizzly": (3, 2, 0, 5, 3, 3, True, "slashing", 8, False, ("weary",),
                {1: ("cry_crowd",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "guards": (1, 2, 1, 1, 1, 1, False, "piercing", 8, True, ("guard",),
               {1: ("guard",), 2: ("flank",), 3: ("light",), 4: ("std",), 5: ("pack", "held"), 6: ("standfast",)}),
    "zombies": (1, 1, 0, 2, 2, 1, False, "bludgeoning", 12, False, ("undead", "slow"),
                {1: ("guard",), 2: ("grab",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "mummy": (3, 3, 1, 5, 2, 1, False, "bludgeoning", 12, False, ("undead", "halfharm"),
              {1: ("curse",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "fishmen": (1, 2, 1, 2, 2, 1, False, "piercing", 9, False, ("slippery",),
                {1: ("guard", "pos"), 2: ("net",), 3: ("light",), 4: ("std",), 5: ("prey",), 6: ("finisher",)}),
    "cultists": (1, 0, 0, 1, 1, 1, False, "piercing", 7, False, ("cultist",),
                 {1: ("cry",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("martyr",)}),
    "python": (3, 2, 1, 5, 2, 2, True, "bludgeoning", 8, False, ("constrict", "weary"),
               {1: ("crowd",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "coil"), 6: ("finisher",)}),
    "troll": (3, 3, 0, 7, 3, 3, True, "slashing", 10, False, ("regen",),
              {1: ("lick",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)}),
    "jelly": (3, 1, 0, 5, 3, 1, False, "bludgeoning", 12, False, ("splits",),
              {1: ("pos",), 2: ("grab",), 3: ("light", "acid"), 4: ("std", "acid"), 5: ("heavy", "acid"),
               6: ("finisher",)}),
    "gargoyles": (2, 2, 2, 4, 2, 1, False, "piercing", 11, False, ("stone",),
                  {1: ("cry_guard",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("statue",)}),
    # bosses with body parts: each head is a squad member (count = heads)
    "hydra": (3, 2, 1, 1, 2, 1, True, "piercing", 11, False, ("hydra",),
              {1: ("windup", "heads"), 2: ("cry",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)}),
    "harpies": (2, 1, 2, 3, 2, 1, False, "slashing", 7, True, (),
                {1: ("guard",), 2: ("song",), 3: ("light",), 4: ("std",), 5: ("heavy", "prone"), 6: ("flee_if_hurt",)}),
}


def make_generic(rng, enemy, n):
    t, ar, gd, whd, harm, dice, larger, dtype, ml, smart, special, block = MONSTERS[enemy]
    if "swarm" in special:                        # one monster for the whole mass; count 2+ = a large swarm
        u = Unit(enemy.replace("swarm", " swarm").capitalize(), 1, hd=whd)
        u.fixed_wounds = 3 if n <= 1 else 6
        return [Group("gen", u.name, [u], threat=t, armour=ar, guard=gd, dtype=dtype, harm=harm,
                      dice=dice + (1 if n > 1 else 0), block=block, morale_score=ml, smart_enemy=smart,
                      special=frozenset(special))]
    base = enemy.rstrip("s").capitalize()
    units = [Unit(f"{base}{i + 1}", 1, hd=whd) for i in range(n)]
    size = 1 if n <= 3 else 2
    groups = []
    for i in range(0, n, size):
        us = units[i:i + size]
        groups.append(Group("gen", "+".join(u.name for u in us), us, threat=t, armour=ar, guard=gd,
                            dtype=dtype, harm=harm, dice=dice, larger=larger, block=block, morale_score=ml,
                            smart_enemy=smart, special=frozenset(special)))
    return groups

DRAGON_GROUND = {1: ("windup", "breath"), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("finisher",)}
DRAGON_AIR = {1: ("windup", "breath"), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy", "prone"), 6: ("finisher",)}
VAMPIRE = {1: ("windup", "gaze"), 2: ("guard", "pos"), 3: ("light",), 4: ("std",), 5: ("heavy", "drink"), 6: ("finisher",)}
VAMPIRE_BATS = {1: ("guard",), 2: ("web",), 3: ("light", "drink"), 4: ("std", "drink"), 5: ("std", "drink"), 6: ("prey",)}


def make_boss(rng, enemy):
    if enemy == "dragon":
        u = Unit("Dragon", 1, hd=7)
        return [Group("gen", "Dragon", [u], threat=4, armour=3, guard=1, dtype="slashing", harm=3, dice=4,
                      larger=True, block=DRAGON_GROUND, morale_score=10, smart_enemy=True,
                      special=frozenset({"boss", "fireproof"}),
                      phase2={"block": DRAGON_AIR, "dice": 3, "aloft": True, "special": {"boss", "fireproof"}})]
    if enemy == "vampire":
        u = Unit("Vampire", 1, hd=8)
        return [Group("gen", "Vampire", [u], threat=4, armour=3, guard=2, dtype="piercing", harm=2, dice=3,
                      block=VAMPIRE, morale_score=11, smart_enemy=True, special=frozenset({"boss", "undead"}),
                      phase2={"block": VAMPIRE_BATS, "dice": 2, "threat": 1, "armour": 0, "guard": 0, "harm": 1,
                              "special": {"swarm", "undead"}, "wounds": 6})]
    raise ValueError(enemy)


CULT_PRIEST = {1: ("ward",), 2: ("pain",), 3: ("light",), 4: ("std",), 5: ("bolt",), 6: ("raise",)}


def make_cult(rng, n):
    """n cultists in squads, and their priest (a leader: 2 dice, Command, +1 Guard and Wounds)."""
    groups = make_generic(rng, "cultists", n) if n else []
    groups.append(Group("captain", "Cult Priest", [Unit("Cult Priest", 1, hd=3)], threat=2, armour=1, guard=1,
                        dtype="bludgeoning", harm=1, dice=2, block=CULT_PRIEST, morale_score=9, smart_enemy=True,
                        special=frozenset({"cult"})))
    return groups


WARDEN_ARMOUR = [2]


CAPTORS = {"fishmen": "people", "cultists": "people", "cultpriest": "people", "troll": "beast",
           "goblins": "people", "bandits": "people", "orcs": "people", "guards": "people",
           "ogres": "beast", "wolves": "beast", "grizzly": "beast", "rats": "beast", "spiders": "beast",
           "scorpions": "beast", "ghouls": "beast", "owlbear": "beast", "harpies": "beast"}


def make_enemies(rng, enemy, n):
    groups = _make_enemies(rng, enemy, n)
    for g in groups:
        g.captor = g.captor or CAPTORS.get(enemy, "")
    return groups


def _make_enemies(rng, enemy, n):
    if enemy.startswith("mix:"):                  # mixed groups: "mix:zombies*3+cultists*2"
        groups = []
        for part in enemy[4:].split("+"):
            k, _, c = part.partition("*")
            groups += make_enemies(rng, k, int(c or 1))
        return groups
    if enemy == "cultists":
        return make_cult(rng, n)
    if enemy in ("dragon", "vampire"):
        return make_boss(rng, enemy)
    if enemy == "cultpriest":
        return make_cult(rng, 0)
    if enemy == "guards":
        groups = []
        for i in range(0, n, 3):
            groups += make_generic(rng, "guards", min(3, n - i))
        for j, g in enumerate(groups):
            g.name = f"Guards{j + 1}"
        groups.append(Group("captain", "Guard Captain", [Unit("Guard Captain", 1, hd=3)], threat=2,
                            armour=WARDEN_ARMOUR[0], guard=2, dtype="slashing", dice=2, harm=2,
                            morale_score=9, smart_enemy=True, special=frozenset({"warden"})))
        return groups
    if enemy in MONSTERS:
        return make_generic(rng, enemy, n)
    if enemy == "ogres":
        return [Group("ogre", f"Ogre{i + 1}", [Unit(f"Ogre{i + 1}", 1, hd=4)],
                      threat=2, armour=2, guard=1, dtype="bludgeoning", harm=3, larger=True, dice=2,
                      special=frozenset({"weary"}))
                for i in range(n)]
    if enemy == "wolves":
        size = 1 if n <= 3 else 2
        groups, i = [], 0
        while i < n:
            k = min(size, n - i)
            units = [Unit(f"Wolf{j + 1}", 1, hd=3) for j in range(i, i + k)]
            groups.append(Group("wolf", "+".join(u.name for u in units), units,
                                threat=1, armour=1, guard=2, dtype="piercing"))
            i += k
        return groups
    groups, i = [], 0
    while i < n:
        k = min(3, n - i)
        groups.append(Group("orc", f"Squad{len(groups) + 1}",
                            [Unit(f"Orc{j + 1}", 1, hd=1) for j in range(i, i + k)],
                            threat=1, armour=2, guard=0, dtype="slashing"))
        i += k
    groups.append(Group("captain", "Captain", [Unit("Captain", 1, hd=2)],
                        threat=1, armour=2, guard=1, dtype="slashing", dice=2, harm=2))
    return groups


def run_fight(rng, keys, policy, a, enemy, count, spell=None, level=1):
    pcs = [make_pc(rng, k, policy, f"{k}{i + 1}", spell, level) for i, k in enumerate(keys)]
    f = Fight(pcs, make_enemies(rng, enemy, count), rng, a)
    outcome, deaths = f.run()
    return {"outcome": outcome, "deaths": deaths, "rounds": f.round}


def host_pcs(a, level, rng, policy="smart"):
    """The PCs a bestiary study fights with: a BX solo fighter, a 4AD party, or a Kal-Arath warrior."""
    if a.bestiary_host == "fad":
        return fad_party(level, policy, a)
    if a.bestiary_host == "kal":
        pcs = kal_party(a, level)
    else:
        pcs = [make_pc(rng, "fighter", policy, "fighter1", None, level)]
    if a.weapon:
        for pc in pcs:
            pc.weapon = WEAPONS[a.weapon]
    return pcs


def host_fight(rng, a, enemy, count, level):
    groups = make_enemies(rng, enemy, count)
    if a.bestiary_host == "fad" and enemy in LONE_MONSTERS:
        # A monster that fights alone, against a party: Wounds x M, +D action dice, at most C dice
        # (the 4AD bestiary rule)
        m, d, *c = a.party_boss.split(":")
        mult = len(FAD_PARTY) if m == "n" else len(FAD_PARTY) - 1 if m == "n-1" else int(m)
        plus, cap = int(d), int(c[0]) if c else 99
        for g in groups:
            g.dice = min(cap, g.dice + plus)
            for u in g.units:
                u.fixed_wounds = monster_wounds(g, u) * mult
    f = Fight(host_pcs(a, level, rng), groups, rng, a)
    outcome, deaths = f.run()
    return {"outcome": outcome, "deaths": deaths, "rounds": f.round}


LONE_MONSTERS = {"ogres", "bear", "owlbear", "wraith", "scorpions", "grizzly", "mummy", "python", "troll", "vampire"}
HOST_LEVELS = {"bx": (1, 4, 7), "fad": (1, 3, 5), "kal": (1, 3, 5)}
HOST_ENCOUNTERS = {
    "bx": [("goblins", 4), ("bandits", 3), ("orcs", 3), ("ogres", 1), ("wolves", 2), ("bear", 1),
           ("spiders", 2), ("skeletons", 4), ("ghouls", 2), ("wraith", 1), ("owlbear", 1), ("harpies", 2),
           ("guards", 2), ("rats", 6), ("bats", 2), ("archers", 3), ("boars", 1), ("scorpions", 1), ("grizzly", 1),
           ("zombies", 4), ("mummy", 1), ("fishmen", 3), ("cultists", 3), ("python", 1), ("troll", 1), ("jelly", 1),
           ("gargoyles", 2)],
    "fad": [("goblins", 8), ("bandits", 6), ("orcs", 5), ("ogres", 1), ("wolves", 4), ("bear", 1),
            ("spiders", 3), ("skeletons", 6), ("ghouls", 4), ("wraith", 1), ("owlbear", 1), ("harpies", 3),
            ("guards", 4), ("rats", 10), ("bats", 5), ("archers", 5), ("boars", 3), ("scorpions", 1), ("grizzly", 1),
            ("zombies", 8), ("mummy", 1), ("fishmen", 5), ("cultists", 6), ("python", 1), ("troll", 1), ("jelly", 1),
            ("gargoyles", 3)],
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
    "warrior": ("fighter", "sword", 2, "light", 6, lambda L: L, lambda L: 0),
    "cleric": ("cleric", "mace", 2, "light", 4, lambda L: L // 2, lambda L: 0),
    "rogue": ("thief", "short sword", 1, "light", 3, lambda L: 0, lambda L: L),
    "wizard": ("magic-user", "dagger", 0, "none", 2, lambda L: 0, lambda L: 0),
}
FAD_PARTY = list(FAD_CLASSES)      # who's in the party: --fad-party
FAD_TEMPLATES = {
    "vermin": {1: ("guard", "pos"), 2: ("harry",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)},
    "minion": {1: ("guard",), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("pack",), 6: ("finisher",)},
    "monster": {1: ("guard", "pos"), 2: ("shove",), 3: ("light",), 4: ("std",), 5: ("heavy",), 6: ("finisher",)},
    "big": {1: ("cry_crowd",), 2: ("slam",), 3: ("light",), 4: ("std",), 5: ("heavy", "held"), 6: ("finisher",)},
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
    """A 4AD party. Bonuses: the connector's base bonus, plus the 4AD class bonus (halved, rounded up,
    or 1:1 with --d6-fad full)."""
    pcs = []
    conv = (lambda b: -(-b // 2)) if (o is None or o.d6_fad == "half") else (lambda b: b)
    base_bonus = 1 if o is None else o.d6_fad_base
    for key, (cls, wpn, armour, kind, base, atk, dfn) in ((k, FAD_CLASSES[k]) for k in FAD_PARTY):
        pc = PC(key.capitalize(), cls, 12, 12, 12, 1, WEAPONS[wpn], armour, kind, policy=policy, level=1)
        pc.fad_level, pc.fad_life = level, base + level
        pc.native = {"atk": base_bonus + conv(atk(level)), "def": base_bonus + conv(dfn(level)),
                     "death": base_bonus, "dex": base_bonus}
        pcs.append(pc)
    return pcs


def fad_convert(o, kind, L, n, attacks, larger, extra):
    """4AD stat line -> Close Quarters groups, using the connector's formulas
    (Threat: half of L - 3 for vermin and minions, half of L for weird monsters and bosses; Armour: half of L;
    all rounded up)."""
    minor = kind in ("vermin", "minion")
    threat = -(-max(0, L - 3 if minor else L) // 2)
    armour = -(-max(0, L) // 2)
    guard = 0 if kind == "vermin" else 1 if minor else 2
    harm = min(3, (1 if minor else 2) + (1 if larger else 0) + extra)
    block = FAD_TEMPLATES["big" if larger else "monster" if not minor else kind]
    special = frozenset({"fad"})
    if minor:
        units = [Unit(f"{kind}{i + 1}", 1, hd=1) for i in range(n)]
        size = 1 if n <= 3 else 2
        return [Group("gen", "+".join(u.name for u in units[i:i + size]), units[i:i + size], threat=threat,
                      armour=armour, guard=guard, dtype="slashing", harm=harm, dice=1, block=block,
                      special=special) for i in range(0, n, size)]
    wounds = max(1, round(n * 4.0))
    u = Unit(kind.capitalize(), wounds, hd=1)
    u.fixed_wounds = wounds
    return [Group("gen", kind.capitalize(), [u], threat=threat, armour=armour, guard=guard,
                  dtype="bludgeoning" if larger else "slashing", harm=harm,
                  dice=attacks + 1 + (1 if larger else 0), larger=larger, block=block, special=special)]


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
    """A Kal-Arath warrior: bonus = stat - 1; armour adds to max Footing."""
    pcd = KAL_PC
    pc = PC("Warrior", "fighter", 12, 12, 12, 1, WEAPONS["sword"], 0, "medium", policy="smart", level=1)
    hp = 3.5 + pcd["TOU"] + 3.5 * (level - 1)        # average Kal-Arath HP
    if o.kal_hp == "max":
        hp = 6 + pcd["TOU"] + 3.5 * (level - 1)
    pc.fad_life = round(hp)
    pc.footing_base = 3 + (level - 1) // 3 + pcd["armour"]
    pc.native = {"atk": pcd["STR"] - 1, "def": max(pcd["STR"] - 2, pcd["AGI"] - 1), "death": pcd["TOU"] - 1,
                 "dex": pcd["AGI"] - 1,
                 "block": pcd["STR"] - 2 >= pcd["AGI"] - 1}  # dodge with AGI − 1 or block with STR − 2, whichever is better
    pc.no_armour_footing = True
    pc.recover_bonus = pcd["AGI"]                    # Recover: d6 + AGI, at least 1
    return [pc]


def kal_convert(o, n, hd, armour, dmg, attacks, morale):
    """Kal-Arath stat line -> Close Quarters groups (Threat = HP dice / 2 and Armour = armour / 2, rounded down;
    Guard = armour; Wounds = 3 x HP dice - 1 + armour)."""
    harm = {"d": 0, "n": 1, "a": 2}[dmg]
    units = [Unit(f"Foe{i + 1}", 1, hd=hd) for i in range(n)]
    for u in units:
        u.fixed_wounds = max(1, 3 * hd - 1 + armour)
    size = 1 if n <= 3 else 2
    return [Group("gen", "+".join(u.name for u in units[i:i + size]), units[i:i + size], threat=hd // 2,
                  armour=armour // 2, guard=armour, dtype="slashing", harm=max(1, harm),
                  dice=attacks + 1 + (1 if hd >= 4 else 0), block=FAD_TEMPLATES["monster"],
                  morale_score=morale) for i in range(0, n, size)]


def main():
    ap = argparse.ArgumentParser(description="Close Quarters combat simulator (rules v0.63, ../play-aid/play-aid.md)")
    ap.add_argument("--seed", type=int, default=1)
    # one fight, or a party
    ap.add_argument("--log", action="store_true", help="narrate one fight (--build vs --enemy)")
    ap.add_argument("--build", choices=list(BUILDS), default="fighter-leather")
    ap.add_argument("--policy", choices=["random", "simple", "smart"], default="smart")
    ap.add_argument("--enemy", choices=["wolves", "orcs", "ogres", "dragon", "vampire"] + list(MONSTERS), default="wolves")
    ap.add_argument("--count", type=int, default=None, help="how many monsters (default 2 wolves or 3 of anything else)")
    ap.add_argument("--level", type=int, default=1)
    ap.add_argument("--terrain", choices=["random", "none", "wall", "high", "both"], default="random")
    ap.add_argument("--no-surprise", action="store_true")
    ap.add_argument("--party", default="", help="comma-separated builds for a party run (with --fights)")
    ap.add_argument("--fights", type=int, default=0)
    # studies
    ap.add_argument("--levels", type=int, default=0, help="BX fighter and magic-user at levels 1/4/7, N fights per cell")
    ap.add_argument("--fighter-only", action="store_true", help="--levels: just the fighter")
    ap.add_argument("--bestiary", type=int, default=0, help="bestiary difficulty table, N fights per cell")
    ap.add_argument("--budget", type=int, default=0, help="encounter budgets: most monsters the PCs reliably beat")
    ap.add_argument("--bestiary-host", choices=["bx", "fad", "kal"], default="bx",
                    help="--bestiary / --budget: fight with a BX fighter, a 4AD party or a Kal-Arath warrior")
    ap.add_argument("--fad", type=int, default=0, help="Four Against Darkness connector vs plain 4AD, N fights per cell")
    ap.add_argument("--fad-show", type=int, default=-1, help="narrate one 4AD connector fight: index into FAD_ENCOUNTERS")
    ap.add_argument("--kal", type=int, default=0, help="Kal-Arath connector vs plain Kal-Arath, N fights per cell")
    # the 2d6 core
    ap.add_argument("--d6-target", type=int, default=7, help="total for a success")
    ap.add_argument("--d6-cost", type=int, default=1, help="how many totals below the target are 'at a cost'")
    ap.add_argument("--d6-margin", type=int, default=1, help="+1 harm per this many points over the target")
    # spells
    ap.add_argument("--cast", choices=["any", "light", "heavy", "late", "none"], default="any",
                    help="spell timing: any act (Act 2), like a Light Strike (Act 3), or like a Heavy Strike "
                         "(Act 5, 1 Footing, spoiled by any harm earlier in the round)")
    ap.add_argument("--mu-spell", choices=["sleep", "mm"], default=None,
                    help="the magic-user's first spell (default Sleep)")
    ap.add_argument("--mm-at-will", action="store_true", help="Magic Missile can be cast every round")
    ap.add_argument("--mm-harm", type=int, default=1, help="harm per at-will missile")
    # the guard captain
    ap.add_argument("--warden-armour", type=int, default=2, help="guard captain's Armour")
    ap.add_argument("--reinforce-calls", type=int, default=2, help="calls for reinforcements per fight")
    ap.add_argument("--reinforce-delay", type=int, default=2, help="reinforcements arrive this many rounds later")
    ap.add_argument("--reinforce-size", type=int, default=2, help="guards per call")
    ap.add_argument("--captives", action="store_true",
                    help="optional rule 'taken alive': monsters that take captives pull their blows and carry PCs off")
    # Four Against Darkness
    ap.add_argument("--fad-level", type=int, default=1)
    ap.add_argument("--fad-party", default="warrior,cleric,rogue,wizard", help="4AD party: comma-separated classes")
    ap.add_argument("--party-boss", default="n-1:2:4",
                    help="4AD bestiary: a lone monster gets Wounds x M and +D action dice, at most C (M:D or M:D:C; M=n is the party size, n-1 one less)")
    ap.add_argument("--d6-fad", choices=["half", "full"], default="half", help="4AD class bonus halved or 1:1")
    ap.add_argument("--d6-fad-base", type=int, default=1, help="4AD base bonus")
    ap.add_argument("--stone-crush", type=int, default=1, help="gargoyles take +1 harm from bludgeoning weapons (1/0)")
    ap.add_argument("--weapon", choices=["sword", "mace", "greatsword", "short sword", "dagger", "torch"], default=None,
                    help="bestiary studies: the solo PC's weapon (torch = fire)")
    ap.add_argument("--study", default="", help="comma-separated encounters for --bestiary instead of the "
                    "standard list, e.g. 'troll*1,zombies*4,mix:zombies*3+cultists*2'")
    ap.add_argument("--setup", choices=["off", "any", "heavy"], default="off",
                    help="smart PCs use Set Up (ready from the start of the round, fires before its trigger) instead "
                         "of their strike: trigger on any monster action, or only on an Act 5-6 one")
    ap.add_argument("--setup-share", type=float, default=1.0, help="share of rounds a smart PC uses Set Up")
    # Kal-Arath
    ap.add_argument("--kal-level", type=int, default=1)
    ap.add_argument("--kal-hp", choices=["roll", "max"], default="roll")
    a = ap.parse_args()
    FAD_PARTY[:] = a.fad_party.split(",")
    WARDEN_ARMOUR[0] = a.warden_armour
    rng = random.Random(a.seed)
    count = a.count if a.count is not None else (2 if a.enemy == "wolves" else 3)

    if a.log:
        pc = make_pc(rng, a.build, a.policy, "Hero", level=a.level)
        Fight([pc], make_enemies(rng, a.enemy, count), rng, a, log=True).run()
    if a.levels:
        encounters = [("wolves", 2), ("orcs", 3), ("ogres", 1), ("ogres", 2)]
        print(f"\nLevel spread, {a.levels} fights per cell. Cells: win% / deaths per fight / rounds")
        print(f"{'PC':26s} {'lvl':>3s} " + " ".join(f"{(str(n) + ' ' + e + (' +capt' if e == 'orcs' else '')):>19s}" for e, n in encounters))
        for key in (("fighter",) if a.fighter_only else ("fighter", "mu")):
            for lvl in (1, 4, 7):
                for pol in (("smart",) if a.fighter_only else ("smart", "simple")):
                    cells = []
                    for enemy, n in encounters:
                        res = [run_fight(rng, [key], pol, a, enemy, n, level=lvl,
                                         spell=a.mu_spell if key == "mu" else None) for _ in range(a.levels)]
                        w, e, dth = rates(res)
                        rd = statistics.mean(r["rounds"] for r in res)
                        cells.append(f"{w:4.0%} /{dth:5.2f} /{rd:4.1f}")
                    label = f"{BUILDS[key][0][:18]} ({pol})"
                    print(f"{label:26s} {lvl:3d} " + " ".join(f"{c:>19s}" for c in cells))
            print()

    if a.budget:
        party = a.bestiary_host == "fad"
        levels = HOST_LEVELS[a.bestiary_host]
        top = 12 if party else 8
        rule = "with at most 0.1 PC deaths per fight" if party else "at least 80% of the time"
        print(f"\nEncounter budget ({a.bestiary_host}): most monsters the PCs beat {rule} ({a.budget} fights per test)")
        for enemy in ["goblins", "bandits", "orcs", "wolves", "spiders", "skeletons", "ghouls", "harpies",
                      "bear", "ogres", "owlbear", "wraith", "guards", "rats", "bats", "archers", "boars",
                      "scorpions", "grizzly", "zombies", "mummy", "fishmen", "cultists", "python", "troll", "jelly",
                      "gargoyles"]:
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

    if a.fad_show >= 0:
        label, kind, L, n, att, big, extra = FAD_ENCOUNTERS[a.fad_show]
        print(f"== {label}")
        f = Fight(fad_party(a.fad_level, o=a), fad_convert(a, kind, L, n, att, big, extra), rng, a, log=True)
        print(f.run())

    if a.fad:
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

    if a.kal:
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

    if a.bestiary:
        encounters = HOST_ENCOUNTERS[a.bestiary_host]
        if a.study:
            encounters = [(e, 1) if e.startswith("mix:") else (e.rpartition("*")[0], int(e.rpartition("*")[2]))
                          for e in a.study.split(",")]
        levels = HOST_LEVELS[a.bestiary_host]
        who = {"bx": "smart solo BX fighter", "fad": "4AD party of four", "kal": "Kal-Arath solo warrior"}[a.bestiary_host]
        print(f"\nBestiary check: {who}, {a.bestiary} fights per cell. win% / deaths / rounds")
        print(f"{'encounter':22s} " + " ".join(f"{'L' + str(l):>18s}" for l in levels))
        for enemy, n in encounters:
            cells = []
            for lvl in levels:
                res = [host_fight(rng, a, enemy, n, lvl) for _ in range(a.bestiary)]
                w, e, dth = rates(res)
                rd = statistics.mean(r["rounds"] for r in res)
                cells.append(f"{w:4.0%} /{dth:5.2f} /{rd:4.1f}")
            print(f"{(str(n) + ' ' + enemy + (' + capt' if enemy in ('orcs', 'guards') else ' + priest' if enemy == 'cultists' else '')):22s} " + " ".join(f"{c:>18s}" for c in cells))

    if a.party and a.fights:
        keys = a.party.split(",")
        w, e, dth = rates([run_fight(rng, keys, a.policy, a, a.enemy, count, spell=a.mu_spell)
                           for _ in range(a.fights)])
        print(f"{' + '.join(keys)} ({a.policy}) vs {count} {a.enemy}: win {w:.0%}, escaped {e:.0%}, "
              f"deaths/fight {dth:.2f}")


if __name__ == "__main__":
    main()
