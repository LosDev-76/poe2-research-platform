#!/usr/bin/env python3
"""Audit/fix recommended-tree target notables vs build archetype (2026-12-19).

Jack flagged Cyclone Master at Arms (melee) allocating Remorseless
(15% increased Projectile Damage). Research verdict:
- ConquestCapped/Metaroad Cyclone guides DO list Remorseless + Ricochet in
  levels 1-23, but their stated goal is Overwhelm/two-handed damage and
  Metaroad says the planner "also takes" them along the way. Official tree
  data: Remorseless = projectile damage + stun buildup within 2m +5 Str/Dex;
  Ricochet = pure projectile (damage + chain from terrain), a leaf detour.
  Neither is needed for travel: Feel no Pain / Overwhelm / Devastation are
  reachable on the west melee path without them. Other guides (Ronarray via
  ARPGDB, RaidDex) omit both. => Remove both from the recommended tree,
  repath in guide stage order, label the deviation in gaps/priorities.
- Sweep of all 20 builds found the same class of issue in a few places:
  leveling-phase nodes kept in the endgame allocation (minion-spirit-walker
  crossbow notables, minion-infernalist spell notables), keyword-derived
  supplementary targets that don't match the archetype (entangle-oracle
  Behemoth/Captivating Companionship), and a derived projectile-doubling
  notable on a melee dagger build (ci-dagger Sharpened Storm). Removed.
- Remaining mixed/optional/travel targets get role+note labels so the UI
  never presents a wasted stat line as a build benefit.

Idempotent: rerunning rebuilds the same allocations and labels.
"""
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# build id -> target names removed from the recommended allocation
REMOVALS = {
    "cyclone-master-at-arms": {"Remorseless", "Ricochet"},
    "minion-spirit-walker": {"Honed Instincts", "Heavy Ammunition", "Careful Aim"},
    "minion-infernalist": {"Raw Power", "Empowering Remains"},
    "entangle-oracle": {"Behemoth", "Captivating Companionship"},
    "ci-dagger-assassin-topzkung": {"Sharpened Storm"},
}
# explicit target order for rebuilt Cyclone tree (guide stage order, melee path)
CYCLONE_ORDER = [
    "Battle-hardened", "Feel no Pain", "Devastation", "Finality", "Overwhelm",
    "Colossal Weapon", "Curved Weapon", "Perpetual Motion", "Battle Dance",
    "Ripping Blade", "Spirit of Daresso", "Blazing Arms", "Battle Trance",
    "Heavy Drinker", "Heavy Blade", "Mass Hysteria", "For Battle",
    "Crushing Judgement", "Tempered Defences", "Authority", "Smash",
    "Singular Purpose", "Iron Reflexes", "Cruel Methods", "Blood Rush",
    "Reverberating Impact", "Brutal", "Giant's Blood", "Crushing Verdict",
    "Light on your Feet",
]
# (build id, target name) -> (role, note). Role: core|mixed|travel|optional|leveling
LABELS = {
    ("cyclone-master-at-arms", "Giant's Blood"): ("optional",
        "Endgame variant only: two two-handed swords, needs the Strength to carry tripled requirements. Skip on one sword."),
    ("cyclone-master-at-arms", "Singular Purpose"): ("mixed",
        "Two-handed damage + stun; attack-speed penalty is the trade-off."),
    ("crossbow-tactician", "Overwhelm"): ("core",
        "Crossbows count as two-handed weapons, so the two-handed damage applies."),
    ("permafrost-witchhunter", "Overwhelm"): ("core",
        "Crossbows count as two-handed weapons, so the two-handed damage applies."),
    ("permafrost-witchhunter", "Cluster Bombs"): ("mixed",
        "Grenade support (Oil Grenade exposure setup); detonation-time line is a trade-off."),
    ("permafrost-witchhunter", "Grenadier"): ("mixed",
        "Grenade cooldown use for the Oil Grenade setup, not the bolt main skill."),
    ("shield-wall-warbringer", "Singular Purpose"): ("mixed",
        "Taken for stun buildup; two-handed damage only pays off on the two-handed weapon set."),
    ("totem-shaman", "Giant's Blood"): ("optional",
        "Optional red-map variant (two-handed mace via Vertex/Treefingers); skip otherwise."),
    ("totem-shaman", "Tawhoa's Overgrowth"): ("core",
        "Melee-totem node: Ancestral Warrior Totem slams/strikes gain the overgrowth effects."),
    ("ci-dagger-assassin-topzkung", "Perandus Heirloom"): ("mixed",
        "Taken for +0.4m melee strike range with daggers; projectile-speed line is wasted."),
    ("entangle-oracle", "Bounty Hunter"): ("mixed",
        "Taken for life/mana on kill; culling-strike threshold is a minor bonus."),
    ("minion-infernalist", "Right Hand of Darkness"): ("mixed",
        "Taken for minion area + Wither on hit; spell-damage line is secondary."),
    ("chayula-chaos", "Master Fletching"): ("core",
        "Bow build (Poisonburst Arrow): quiver bonuses apply."),
    ("lightning-spear-amazon", "Versatile Arms"): ("core",
        "One-handed melee weapon bonuses apply to spear attacks."),
    ("poisonburst-pathfinder", "Bond of the Mamba"): ("mixed",
        "Taken for physical-as-extra-chaos; companion line only matters with a companion."),
    ("companion-spirit-walker-phivu", "Giant's Blood"): ("core",
        "Snapshot keystone: big two-hand mace in one hand, companions scale off it."),
}

PRIORITY_FIXES = {
    "cyclone-master-at-arms": [
        "1-23: Battle-hardened, Feel no Pain, Devastation, Finality, Overwhelm, Colossal Weapon, Curved Weapon (left/melee path first)",
        "Skip Remorseless + Ricochet: guide lists them, but both are projectile notables — projectile damage/chain is wasted on Cyclone; the west path reaches the same melee notables without them",
        "23-46: Perpetual Motion (by Act 3, cheaper channel), Battle Dance, Ripping Blade, Spirit of Daresso, Blazing Arms, Battle Trance, Heavy Drinker",
        "46-65: Heavy Blade, Mass Hysteria, For Battle, Crushing Judgement, Tempered Defences",
        "Early maps: Authority, Smash, Singular Purpose",
        "Endgame: Iron Reflexes, Cruel Methods, Blood Rush, Reverberating Impact, Brutal, Crushing Verdict, Light on your Feet; Blood Magic or Blood Price to solve mana; Giant's Blood only as the two-sword variant with Strength to carry it",
    ],
    "minion-spirit-walker": [
        "Crossbow phase (leveling only, respec out at 22): Honed Instincts, Careful Aim, Heavy Ammunition — projectile notables, NOT in the recommended endgame tree",
        "After 22 respec: Bond of the Ape, Bond of the Mamba, Inspiring Ally, Unspoken Bond, Sturdy Ally, Captivating Companionship",
        "Easy Going + Trusted Kinship keystone (needed to tame Mighty Silverfist)",
        "Early maps ES/Evasion: Enhanced Reflexes, Beastial Skin, Spectral Ward, Shimmering, Immaterial",
    ],
    "minion-infernalist": [
        "Campaign: spell damage near Witch start (Raw Power, Elemental Force — leveling only, respec out), then minion damage/revive: Emboldening Lead, Gravedigger, Necrotised Flesh, Relentless Fallen, Armed Force",
        "Act 3: Entropic Incarnation, Vile Mending, Lord of Horrors (reservation efficiency)",
        "Acts 5-6: Restless Dead, Growing Swarm, Crystalline Flesh, Right Hand of Darkness, Expendable Army (+2 Raging Spirits), Bringer of Order, Silent Guardian",
        "Endgame: drop spell nodes for ES - Heavy Buffer, Illuminated Crown, Profane Commander, Insightfulness, Melding, Dampening Shield, Pure Energy, Warding Fetish, Hallowed, Eldritch Will",
    ],
    "ci-dagger-assassin-topzkung": None,  # patched below (Sharpened Storm line)
}

GAP_NOTES = {
    "cyclone-master-at-arms":
        "Tree audit 2026-12-19: guide lists Remorseless/Ricochet at 1-23, but both are projectile notables (official stats) and neither is needed for travel — removed from recommended tree, west melee path used instead. Deviation from guide, labelled derived.",
    "minion-spirit-walker":
        "Tree audit 2026-12-19: crossbow-phase projectile notables (Honed Instincts, Careful Aim, Heavy Ammunition) removed from endgame allocation; they are leveling-only before the level-22 respec.",
    "minion-infernalist":
        "Tree audit 2026-12-19: campaign spell notables (Raw Power, Empowering Remains) removed from endgame allocation per guide's own 'drop spell nodes' instruction.",
    "entangle-oracle":
        "Tree audit 2026-12-19: keyword-derived Behemoth (slam/attack AoE) and Captivating Companionship (companion) removed — neither matches a physical-spell build.",
    "ci-dagger-assassin-topzkung":
        "Tree audit 2026-12-19: derived Sharpened Storm (dagger projectile doubling) removed — snapshot skills are melee ambush strikes; not in snapshot aggregate stats.",
}


def load_tree():
    payload = ""
    for i in range(1, 40):
        f = ROOT / "assets" / f"tree-{i}.js"
        if not f.exists():
            break
        payload += json.loads(f.read_text(encoding="utf-8").split(".push(", 1)[1].rstrip(");\n"))
    return json.loads(payload)


def main():
    tree = load_tree()
    N = tree["nodes"]
    adj = [[] for _ in N]
    for a, b in tree["edges"]:
        adj[a].append(b); adj[b].append(a)
    by_name = {}
    for i, n in enumerate(N):
        if n[3] in (1, 2) and n[6] < 0 and n[4]:
            by_name.setdefault(n[4], []).append(i)
    cls_index = {c["name"]: c["index"] for c in tree["classes"]}

    def root_for(cls):
        return next(i for i, n in enumerate(N) if n[3] == 4 and cls_index[cls] in n[7])

    def path(allocated, root, target, banned):
        prev = {root: -1}; q = deque([root] + list(allocated))
        for s in allocated:
            prev.setdefault(s, -1)
        while q:
            cur = q.popleft()
            if cur == target:
                out = []
                while cur != -1 and cur not in allocated and cur != root:
                    out.append(cur); cur = prev[cur]
                return out[::-1]
            for nb in adj[cur]:
                if nb not in prev and nb not in banned and N[nb][6] < 0 and N[nb][3] != 6:
                    prev[nb] = cur; q.append(nb)
        return None

    knowledge = json.loads((ROOT / "data/knowledge.json").read_text(encoding="utf-8"))
    for b in knowledge["builds"]:
        det = b["detail"]; ta = det["treeAllocation"]
        if b["id"] in PRIORITY_FIXES and PRIORITY_FIXES[b["id"]]:
            det["passivePriorities"] = PRIORITY_FIXES[b["id"]]
        if b["id"] == "ci-dagger-assassin-topzkung":
            det["passivePriorities"] = [
                p.replace("Dagger notables: Perandus Heirloom, Sharpened Storm — strike range and projectile doubling for dagger skills.",
                          "Dagger notable: Perandus Heirloom — melee strike range (projectile-speed line wasted).")
                for p in det["passivePriorities"]]
        if b["id"] in REMOVALS:
            remove = REMOVALS[b["id"]]
            banned = {i for nm in remove for i in by_name.get(nm, [])}
            if b["id"] == "cyclone-master-at-arms":
                old = {t["name"]: t for t in ta["targets"]}
                targets = [{"name": nm, "why": old.get(nm, {}).get(
                    "why", "Melee path notable (tree audit 2026-12-19)")} for nm in CYCLONE_ORDER]
            else:
                targets = [t for t in ta["targets"] if t["name"] not in remove]
            root = root_for(b["class"])
            allocated, order, taken = set(), [], []
            for t in targets:
                best = None
                for cand in by_name.get(t["name"], []):
                    p = [] if cand in allocated else path(allocated, root, cand, banned)
                    if p is not None and (best is None or len(p) < len(best[1])):
                        best = (cand, p)
                assert best, f"{b['id']}: {t['name']} unreachable"
                cand, p = best
                assert len(allocated) + len(p) <= 123, f"{b['id']}: over budget at {t['name']}"
                for x in p:
                    if x not in allocated:
                        allocated.add(x); order.append(x)
                taken.append({"name": t["name"], "why": t.get("why", "")[:160],
                              "id": N[cand][0]})
            ids = [N[i][0] for i in order]
            ta["nodeIds"] = ids; ta["targets"] = taken
            ta["points"] = len(ids)
            ta["stages"] = {"leveling": ids[:40], "earlyMaps": ids[:80], "endgame": ids}
            note = GAP_NOTES[b["id"]]
            ta["gaps"] = [g for g in ta.get("gaps", []) if "Tree audit 2026-12-19" not in g] + [note]
            print(f"{b['id']}: rebuilt {len(ids)}/123, {len(taken)} targets, removed {sorted(remove)}")
        # role/note labels on every target (all builds)
        for t in ta["targets"]:
            role, note = LABELS.get((b["id"], t["name"]), ("core", ""))
            t["role"] = role; t["note"] = note
    (ROOT / "data/knowledge.json").write_text(
        json.dumps(knowledge, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("labels applied to", sum(len(b["detail"]["treeAllocation"]["targets"])
                                   for b in knowledge["builds"]), "targets")


if __name__ == "__main__":
    main()
