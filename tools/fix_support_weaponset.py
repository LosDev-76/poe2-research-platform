#!/usr/bin/env python3
"""Support-gem rules + Cyclone weapon-set-3 UI steps fix (2026-12-20).

Jack (level ~28 Cyclone Master at Arms) was told in chat, wrongly, that the
same support cannot be used on multiple skills, and Life Drain on Herald of
Ash was described as leech. Research verdict:
- Since PoE2 0.3.0 duplicate normal supports ARE allowed across skills
  (e.g. Rapid Attacks I on BOTH Charged Slash and Bloodied Blade per
  Ronarray/ARPGDB staging). Exceptions: same category/family cannot share
  one skill; Lineage supports = one copy per character; flat-Spirit-
  reservation supports = one copy per rank. Missing attribute capacity
  disables only that support, not the whole skill, and the gem stays
  socketable.
- A normal support's cost multiplier does NOT raise Spirit reservation
  (Herald stays 30); only supports with their own flat Spirit reservation
  (Precision, Deadly Herald, Clarity, Herbalism etc.) add on top.
- Life Drain support: supports a skill that Hits; recover 12% of maximum
  Life over 4 seconds when the supported skill Culls an enemy. Cull
  recovery, not leech — not a Hiltless sustain fix.
- Weapon set 3 UI steps were missing from the site: Manifold Master grants
  set III; inventory (I) numerals I/II/III above the weapon slots, click
  III and equip rare 1H main hand + Greentusk off-hand (Gladiator's
  Prowess needs dual wield — both hands filled); skills panel (G), expand
  the skill via its arrow, weapon-set checkboxes at the bottom: Engage +
  Gladiator's Prowess tick III only, Cyclone/Charged Slash/Bloodied Blade
  tick I only, Herald stays on all sets; pressing a locked skill
  auto-swaps; X manually cycles sets. Don't lock Engage/Gladiator's
  Prowess until Greentusk is owned / the Cyclone swap stage.

Idempotent: rerunning makes no further changes.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "knowledge.json"

SET3_STEPS = [
    "Weapon set 3 setup (only once Greentusk owned / at Cyclone swap — "
    "don't lock before): Manifold Master grants set III. Inventory (I): "
    "click III above the weapon slots, equip rare 1H sword main hand + "
    "Greentusk off-hand (both hands filled — Gladiator's Prowess needs "
    "dual wield).",
    "Lock skills: Skills panel (G) → expand skill (arrow) → weapon-set "
    "checkboxes at bottom. Engage + Gladiator's Prowess: III only. "
    "Cyclone / Charged Slash / Bloodied Blade: I only. Herald: all sets "
    "(no lock).",
    "Use: press Engage / Gladiator's Prowess = auto-swap to set 3; press "
    "Cyclone = back to set 1. X manually cycles sets.",
]

NOTE_SUFFIXES = {
    "Bloodied Blade": " Rapid Attacks I also on Charged Slash — duplicate "
                      "supports across skills allowed since 0.3, intended.",
    "Charged Slash": " Rapid Attacks I duplicate with Bloodied Blade is "
                     "intended — duplicates allowed across skills since 0.3.",
    "Herald of Ash / Herald of Blood / Trinity":
        " Normal supports don't raise the 30 Spirit (cost multiplier is "
        "not reservation); only flat-Spirit supports (Precision, Deadly "
        "Herald, Clarity, Herbalism) add on top. Life Drain = recover 12% "
        "max Life over 4s when the supported skill culls — cull recovery, "
        "not leech, not a Hiltless sustain fix.",
}

SUPPORT_SYNERGIES = [
    "Duplicate normal supports allowed across skills since 0.3.0 "
    "(verified) — same support on two skills is fine. Exceptions: same "
    "category/family can't share one skill; Lineage supports = 1 copy per "
    "character; flat-Spirit-reservation supports = 1 copy per rank",
    "Missing attribute capacity disables only that support — skill still "
    "works, gem stays socketed",
    "Normal support cost multiplier does not raise Spirit reservation; "
    "only flat-Spirit supports (Precision, Deadly Herald, Clarity, "
    "Herbalism) add reservation on top",
]
OLD_DUPLICATE_LINE = ("Duplicate supports allowed since 0.3, except "
                      "flat-Spirit-reservation supports limited to one "
                      "copy per rank (reported)")


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    changed = []

    cyc = next(b for b in data["builds"]
               if b["id"] == "cyclone-master-at-arms")["detail"]

    # (a) weapon-set-3 steps, right after the Cyclone-swap leveling line.
    leveling = cyc["leveling"]
    if SET3_STEPS[0] not in leveling:
        idx = next(i for i, s in enumerate(leveling)
                   if s.startswith("Switch to Cyclone"))
        leveling[idx + 1:idx + 1] = SET3_STEPS
        changed.append("cyclone leveling: weapon-set-3 steps")

    # (a)+(b) gemLink notes: duplicate Rapid Attacks, Herald Spirit/Life Drain.
    for link in cyc["gemLinks"]:
        suffix = NOTE_SUFFIXES.get(link["skill"])
        if suffix and suffix.strip() not in link["notes"]:
            link["notes"] += suffix
            changed.append(f"cyclone gemLink note: {link['skill']}")

    # (c) Support Gems (general): verified duplicate rule + exceptions,
    # attribute-capacity and Spirit-reservation rules.
    support = next(s for s in data["skills"]
                   if s["name"] == "Support Gems (general)")
    syn = support["synergies"]
    if OLD_DUPLICATE_LINE in syn:
        syn.remove(OLD_DUPLICATE_LINE)
        changed.append("support gems: dropped '(reported)' duplicate line")
    for line in SUPPORT_SYNERGIES:
        if line not in syn:
            syn.append(line)
            changed.append(f"support gems synergy: {line[:40]}...")

    if changed:
        DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print("\n".join(changed) if changed else "no changes (already applied)")


if __name__ == "__main__":
    main()
