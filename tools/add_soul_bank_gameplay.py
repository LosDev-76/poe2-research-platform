#!/usr/bin/env python3
"""Add Gameplay Steps + early-level gameplay to Soul Bank Lich (idempotent).

Jack approved 2026-12-25: exact gameplay steps on site, including what
buttons/rotation to press at each early level band. Sources: checked
Soul Bank rotation (2026-12-24) + Act 1-2 leveling research
(~/workspace/soul-bank-act1-2-research.md, 2026-12-25: arpgdb,
Mobalytics DEADRABB1T Dec 15-18 + PESTILENCE Dec 18, poe2db/game-file
tiers, 1.0.1 notes). Build stays labelled custom/untested.
Also corrects detail.leveling summary lines that contradicted the
research (Contagion is not first click; Blasphemy starts Act 3 at
60 Spirit, not level 26 on campaign Spirit alone).
Then: python3 research_engine.py export
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/knowledge.json'

GAMEPLAY = {
    'note': ('Exact buttons, in order. Deposit = Essence Drain + Contagion build Decay. '
             'Withdraw = Soulrend cashes Decay out on rares/bosses. Normal packs never '
             'need the withdraw. Custom/untested build — test at L33/50/early maps.'),
    'play': [
        {'id': 'pack', 'title': 'Normal pack — 2 buttons', 'tag': 'Every pack',
         'skills': ['Contagion', 'Essence Drain'],
         'steps': [
             'Stop at safe distance. Never run into the middle of the pack.',
             'Cast Contagion on the pack — aim at an enemy near the center.',
             'Cast Essence Drain on the SAME enemy. Same target matters: Contagion spreads Essence Drain when that enemy dies.',
             'Walk away immediately to the next pack. Do not stand and watch.',
             'First enemy dies, Contagion jumps, the whole pack melts behind you.',
             'Next pack: repeat Contagion, Essence Drain, walk.'],
         'rule': 'No Soulrend, no Dark Effigy, no Despair on normal packs. Two casts only — this is the GPU rule.'},
        {'id': 'rare', 'title': 'Rare enemy — add one withdraw', 'tag': 'Rares only',
         'skills': ['Contagion', 'Essence Drain', 'Soulrend'],
         'steps': [
             'Contagion on the rare.',
             'Essence Drain on the rare.',
             'Wait about 2 seconds. Keep moving in a small circle, dodge attacks — Decay is filling the bank.',
             'Fire ONE Soulrend through the rare: withdraw, burst damage.',
             'Walk away. If still alive after a few seconds, repeat Essence Drain, wait, Soulrend once.'],
         'rule': 'One withdraw per deposit. Soulrend is never pack clear.'},
        {'id': 'boss', 'title': 'Boss — full deposit / withdraw loop', 'tag': 'Bosses',
         'skills': ['Despair', 'Contagion', 'Essence Drain', 'Dark Effigy', 'Soulrend'],
         'steps': [
             'Despair curse on the boss first.',
             'Contagion, then Essence Drain on the boss.',
             'Place Dark Effigy totems near the boss, not under your feet.',
             'Wait 2-3 seconds. Dodge boss attacks, stay at medium distance — the Decay bank is filling.',
             'Fire Soulrend: withdraw burst.',
             'Refresh Essence Drain before it expires.',
             'Repeat deposit, wait, withdraw until the boss dies.',
             'Blasphemy + Temporal Chains stays on automatically. Never press it.'],
         'rule': 'Dark Effigy is boss-only (GPU rule). Dodge while the DoT ticks — never stand still to cast extra skills.'},
    ],
    'rules': [
        {'title': 'Timing rules — most important part', 'mark': '⏱', 'items': [
            'Soulrend too early = empty bank = weak damage. Always wait 2-3 seconds after Essence Drain.',
            'Never spam Soulrend: it drains Decay about 6.5x faster than Essence Drain + Contagion generate it. One withdraw, then deposit again.',
            'Essence Drain must never fall off the boss. If unsure, recast it — deposit first, withdraw second.']},
        {'title': 'Defence steps', 'mark': '🛡', 'items': [
            'Energy Shield above 30%: play normally — Life cannot change while shield is up (Eternal Life).',
            'Energy Shield under 30%: run away about 2 seconds, let recharge start, then re-engage.',
            'Early game, before Eternal Life: if Life + ES drop fast, kite backwards and flask — do not face-tank packs.',
            'Never stand still inside a pack. Cast, move, cast, move.',
            'Mana empty early is normal before Soulless Form: mana flask every fight, do not buy mana gear.']},
        {'title': 'Practice order', 'mark': '✓', 'items': [
            '1. Pack rotation first, until Contagion, Essence Drain, walk is automatic.',
            '2. Then rare withdraw timing (wait 2s, one Soulrend).',
            '3. Then the full boss loop.']},
    ],
    'earlyNote': ('What to press at each early stage, level 1 to maps. Checklist under each '
                  'band is secondary — gems, passives, gear. Researched 2026-12-25 '
                  '(arpgdb, Mobalytics Dec 15-18, poe2db).'),
    'early': [
        {'band': 'Levels 1-2', 'title': 'Chaos Bolt + Unearth', 'tag': 'Act 1 start',
         'skills': ['Chaos Bolt', 'Unearth'],
         'press': [
             'Spam Chaos Bolt from the Withered Wand — it is free and stacks Withered.',
             'Cut Unearth from the first uncut gem (Riverbank). Cast it on corpses when enemies bunch up.',
             'Kite backwards while casting. Never stand in melee range — Witch is fragile at level 1.'],
         'check': [
             'Keep the Withered Wand; replace the starting sceptre with a Focus when one drops.',
             'Skip Volcano (Clearfell gem): Strength hassle + GPU. Chaos Bolt covers early single target.',
             'Mana flask on the bar from the start.']},
        {'band': 'Levels 3-5', 'title': 'Contagion first, then finish', 'tag': 'Mud Burrow / Renly quest',
         'skills': ['Contagion', 'Chaos Bolt', 'Unearth'],
         'press': [
             'Cut Contagion at the Mud Burrow / Renly quest (about level 3-4).',
             'Cast Contagion FIRST on the pack center, then Chaos Bolt / Unearth to kill that enemy.',
             'When it dies Contagion spreads — walk to the next pack, do not chase stragglers.'],
         'check': [
             'Contagion supports: Unleash, then Magnified Area I.',
             'Boots hunt starts: 10% movement speed (ilvl 1 tier). Check vendors every level-up.']},
        {'band': 'Levels 6-15', 'title': 'Two-button rotation starts', 'tag': 'Essence Drain online',
         'skills': ['Contagion', 'Essence Drain', 'Withering Presence', 'Bonestorm'],
         'press': [
             'Level 6: Essence Drain unlocks (Rust King gem). Every pack: Contagion, Essence Drain on the SAME enemy, walk away.',
             'King in the Mists (Freythorn): right-click the +30 Spirit skull, cut Withering Presence, turn the aura ON and leave it on.',
             'Bonestorm (Leitis gem, Ogham Village): bosses and chunky rares ONLY, channel in safe windows. Never pack clear — GPU rule.',
             'Bosses: keep Contagion + Essence Drain up, Chaos Bolt between casts for Wither, dodge.'],
         'check': [
             'Essence Drain supports: Swift Affliction I + Chain I. ED gem level is priority #1 forever.',
             'Withering Presence (30 Spirit) + Prolonged Duration I. Only persistent skill Act 1-2.',
             'Bonestorm supports: Burgeon I + Zenith I.',
             'No Herald, no minion army, no Ravenous Swarm — GPU rule from level 1.',
             'Passives: Raw Destruction, Entropy, Potent Incantation, Lingering Horror, Melding. Attribute nodes: Intelligence (Dex/Str only if a support needs it).',
             'Gear: life first, cold resistance for Geonor, movement boots. Save all currency — no Act 1 purchases.']},
        {'band': 'Levels 16-21', 'title': 'Same rotation, dodge bosses', 'tag': 'Act 1 end / Act 2 start',
         'skills': ['Contagion', 'Essence Drain', 'Bonestorm'],
         'press': [
             'Rotation unchanged: Contagion, Essence Drain same enemy, walk.',
             'Geonor (level 15-16): stay out of the frost circles in wolf form, dodge through frost walls, refresh both DoTs, Bonestorm only in safe windows.',
             'If Life + ES drop fast, kite backwards and flask. Retreat rule applies before Eternal Life exists.'],
         'check': [
             'About 300 life + cold resistance before Geonor (Sapphire ring/charm helps).',
             '15% movement speed boots from ilvl 15. Vendor check every level.',
             'Unearth can be dropped once Essence Drain clears alone (by Act 2).']},
        {'band': 'Levels 22-30', 'title': 'Temporal Chains + Trial 1', 'tag': 'Act 2',
         'skills': ['Temporal Chains', 'Contagion', 'Essence Drain'],
         'press': [
             'Level 22: Temporal Chains self-cast. On rares/bosses cast it BEFORE Essence Drain; normal packs skip it.',
             'Upgrade Essence Drain support Chain I to Chain II (first tier-2 support, Act 2).',
             'Trial 1 (Sekhemas) at level 25-28, before the Dreadnought: slot relics on the altar BEFORE starting, dodge traps and ground effects, Contagion + Essence Drain then move — flasks do not restore Honour.',
             'Pick Lich, then Soulless Form. Mana is solved from here (6% of max Life per second).'],
         'check': [
             'Temporal Chains + Slow Potency. Blasphemy is NOT yet: it needs 60 Spirit, campaign gives 30 until Act 3.',
             'Relics: Honour Resistance first, then maximum Honour.',
             'First Lesser Jeweller\'s Orb goes to Essence Drain only (3rd socket).',
             'Resistances all positive, 15-20% movement boots. Still save currency.']},
        {'band': 'Levels 31-33', 'title': 'Boss kit + Soulrend unlock', 'tag': 'Jamanra / Act 3 start',
         'skills': ['Despair', 'Dark Effigy', 'Blasphemy', 'Temporal Chains', 'Soulrend'],
         'press': [
             'Jamanra (level 31-32): lightning resistance up, stand in the Asala safe zone during the sandstorm, keep both DoTs refreshed.',
             'Level 31 (Act 3): Dark Effigy + Despair join the boss loop — Despair, Contagion, Essence Drain, Dark Effigy totems, dodge.',
             'After Ignagduk (+30 Spirit, 60 total): Withering Presence OFF, Blasphemy + Temporal Chains ON. Whispers of Doom lets Despair run at the same time.',
             'Drop Bonestorm and Unearth completely now — GPU rule, boss kit replaces them.'],
         'check': [
             'Level 33: Rending Staff equips (req 33 / 60 Int) and grants Soulrend — withdraw joins rare/boss rotation.',
             '+3 chaos levels needs item level 36+; a level-33 staff maxes at +2. Screenshot listings before buying, do not overpay.']},
        {'band': 'Levels 34-40', 'title': 'Bank loop complete', 'tag': 'Act 3',
         'skills': ['Contagion', 'Essence Drain', 'Soulrend', 'Dark Effigy'],
         'press': [
             'Packs: still 2 buttons. Rares: deposit, wait 2s, one Soulrend. Bosses: full loop with Dark Effigy.',
             'Practice withdraw timing here — empty-bank Soulrend is the main mistake to unlearn.'],
         'check': [
             'About level 40: Atziri\'s Disdain (req 40 / 58 Int, about 1 Exalted) — core Lich defence with Eternal Life. Verify the exact copy tooltip before buying.',
             'Trial 2 (Act 3 Chaos): Eternal Life second. Eldritch Empowerment third if ES/recharge ready, Crystalline Phylactery fourth.']},
        {'band': 'Maps', 'title': 'Endgame rules', 'tag': 'Waystones',
         'skills': ['Contagion', 'Essence Drain', 'Soulrend'],
         'press': [
             'Mapping stays 2 casts per pack; Soulrend rares, full loop bosses.',
             'Energy Shield under 30%: run 2 seconds, recharge, re-engage.'],
         'check': [
             'Cap elemental resistances 75/75/75, chaos resistance rising to cap — never leave chaos at 0%.',
             'About 100 Exalted total into maps. Test checkpoints L33/50/early maps: clear time, boss time, GPU temp, FPS, deaths/mana.']},
    ],
}

LEVELING = [
    'L1 Chaos Bolt + Unearth; Contagion at Mud Burrow/Renly (~L3-4); L6 Essence Drain main — packs: Contagion -> ED same enemy -> walk.',
    'Act 1 Withering Presence aura (30 Spirit, King in the Mists); Bonestorm boss-only, drop at L31. No Herald/minions (GPU).',
    'L22 Temporal Chains self-cast; Trial 1 L25-28 Soulless Form; Blasphemy + Temporal Chains starts Act 3 at 60 Spirit (Withering Presence off).',
    'L31 Dark Effigy + Despair boss kit; Whispers of Doom for two curses.',
    "L33 Rending Staff (req 33/60 Int, +3 chaos needs ilvl 36+) unlocks Soulrend; ~L40 Atziri's Disdain (req 40/58 Int).",
    'Maps: drop Bonestorm/Unearth completely for GPU safety. Full buttons per level: Gameplay tab.',
]


def apply(k):
    b = next(x for x in k['builds'] if x['id'] == 'soul-bank-lich')
    b['detail']['gameplaySteps'] = GAMEPLAY
    b['detail']['leveling'] = LEVELING
    return b


if __name__ == '__main__':
    k = json.loads(P.read_text(encoding='utf-8'))
    apply(k)
    P.write_text(json.dumps(k, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('gameplaySteps sections', len(GAMEPLAY['play']), 'early bands', len(GAMEPLAY['early']))
