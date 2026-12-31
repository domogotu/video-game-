# Evolution Atlas — master taxonomy and individual ability review

Status: proposed master taxonomy / review workstream, 2026-12-29. The user requests comprehensive categorization and detailed explanations and upgrades. Preserve existing records; no ability merger, renaming, unlock adjustment or gameplay implementation is authorized by this classification alone.

## Hierarchy and counts
The single Evolution Atlas has five useful navigation layers: master family -> subcategory -> specialization (original source branch) -> individually defined ability -> individual upgrade/milestone. Prerequisite links may cross any family; the categories are a navigation and review system, not classes, mandatory tracks or hard progression caps. Ability development, character level, actual prerequisite mastery, source record minimum and evolution stage remain separate. The previous 1–20 ability-level range is a proposed first mastery band, not a claim of 20 individually specified upgrades or a permanent ceiling. Any extension beyond the band must be independently designed. Level gating remains provisional and must never replace functional prerequisites.

| Family | Source branches | Defined records | Expansion planned slots |
|---|---:|---:|---:|
| Survival & metabolism | 18 | 63 | 1,905 |
| Anatomy & physical development | 36 | 151 | 3,865 |
| Absorption, research & learning | 31 | 100 | 2,650 |
| Sensory perception & detection | 22 | 84 | 3,205 |
| Locomotion & traversal | 20 | 76 | 2,305 |
| Combat, defense & weapons | 39 | 135 | 4,720 |
| Elemental & energy manipulation | 65 | 214 | 7,010 |
| Matter, equipment & technology | 17 | 87 | 1,915 |
| Mind, cognition & emotion | 58 | 226 | 7,770 |
| Spiritual abilities & magic | 34 | 318 | 3,435 |
| Space, time & gravity | 20 | 106 | 3,950 |
| Genetics, forms & reproduction | 52 | 199 | 6,405 |
| Symbiosis & distributed organisms | 10 | 37 | 1,390 |
| World, infrastructure & civilization | 18 | 124 | 2,740 |
| Cosmic, reality & ascension | 34 | 192 | 5,100 |
| Total | 474 | 2112 | 58365 |

[Machine-readable branch crosswalk](../data/evolution-atlas/branch-taxonomy-v1.json) maps all 474 source branches and 2,112 unique ability IDs to 15 families and 84 subcategories. Each source branch has one provisional primary classification; abilities inherit it provisionally until individual review. Cross-links/tagging may associate an ability with several mechanics without recounting it. Branch allocation totals include planning overlap and do not imply unique future abilities. 500 core records remain distinct from 1,612 expansion records; 58,365 expansion slots include those 1,612 records. 56,753 unfilled slots before deduplication. 527 source records have no named prerequisite; 1,585 have a named prerequisite, and all named prerequisite IDs resolve in the current catalogue snapshot. None of the 2,112 has a minimum character level of 1–25. This is a structured inventory gap, not proof that early survival design documentation is absent.

## Taxonomy
### Survival & metabolism
- `SUR.feed` — Nutrition, digestion & feeding
- `SUR.reserve` — Vitality, rest & reserves
- `SUR.env` — Environmental & stress adaptation
- `SUR.resist` — Resistances, tolerance & weaknesses
- `SUR.gather` — Gathering, harvesting & preservation — **no directly mapped structured branch yet; design coverage gap**
- `SUR.craft` — Cooking, shelter & survival crafting — **no directly mapped structured branch yet; design coverage gap**

### Anatomy & physical development
- `BIO.body` — Anatomical organs & structures
- `BIO.strength` — Strength, density & physical enhancement
- `BIO.repair` — Regeneration & reconstruction
- `BIO.mass` — Biomass, growth & distribution
- `BIO.adapt` — Specialized adaptive tissues

### Absorption, research & learning
- `ABS.acquire` — Consumption, absorption & transfer
- `ABS.assim` — Assimilation, integration & compatibility
- `ABS.copy` — Technique and power replication
- `ABS.memory` — Memory & knowledge acquisition
- `ABS.analysis` — Analysis, research & synthesis

### Sensory perception & detection
- `SEN.optical` — Optical, ocular & specialized receptors
- `SEN.trace` — Chemical, thermal, vibration & tracking
- `SEN.field` — Electrical, energy & cosmic sensing
- `SEN.predict` — Prediction, perception speed & verification
- `SEN.spirit` — Spiritual & empathic sensing
- `SEN.spatial` — Spatial perception & mapping

### Locomotion & traversal
- `MOV.ground` — Ground movement, sprinting & parkour — **no directly mapped structured branch yet; design coverage gap**
- `MOV.aerial` — Flight & propulsion
- `MOV.water` — Swimming, diving & aquatic movement — **no directly mapped structured branch yet; design coverage gap**
- `MOV.subsurface` — Burrowing, adhesion & climbing — **no directly mapped structured branch yet; design coverage gap**
- `MOV.speed` — Speed, acceleration & reaction
- `MOV.stealth` — Stealth, concealment & camouflage
- `MOV.transport` — Mounts, vessels & transportation

### Combat, defense & weapons
- `COM.melee` — Physical combat, techniques & natural weapons
- `COM.range` — Ranged attacks & projectile mastery
- `COM.guard` — Armor, shields & countermeasures
- `COM.infuse` — Weapon and attack imbuement
- `COM.construct` — Combat constructs, clones & avatars
- `COM.control` — Restraint, containment & suppression

### Elemental & energy manipulation
- `ENE.source` — Energy absorption, conversion & generation
- `ENE.store` — Energy storage, circulation & stabilization
- `ENE.shape` — Energy shaping, projection & guidance
- `ENE.thermal` — Fire, heat, cold & plasma
- `ENE.electric` — Electricity, magnetism & electromagnetism
- `ENE.kinetic` — Kinetic energy, motion & force
- `ENE.light` — Light, solar & radiation
- `ENE.nature` — Water, air, earth & biological elements — **no directly mapped structured branch yet; design coverage gap**
- `ENE.synth` — Elemental or energy synthesis

### Matter, equipment & technology
- `MAT.material` — Matter, molecular & atomic manipulation
- `MAT.synthesis` — Material synthesis, transmutation & stabilization
- `MAT.artifact` — Equipment, artifacts & enchantments
- `MAT.machines` — Mechanisms, automation & mechanical integration

### Mind, cognition & emotion
- `MND.cognition` — Intelligence, cognition & processing
- `MND.emotion` — Emotion, fear & empowerment
- `MND.influence` — Mental influence, intent & manipulation
- `MND.illusion` — Illusion, deception & subjective experience
- `MND.identity` — Identity, consciousness & protection
- `MND.network` — Mental communication & distributed cognition

### Spiritual abilities & magic
- `SPI.soul` — Soul, life-force & spiritual interaction
- `SPI.astral` — Astral projection & spiritual manifestations
- `SPI.magic` — Arcane magic, ritual & curses
- `SPI.nec` — Necromancy, undead & summoning
- `SPI.guard` — Spiritual protection, purification & recovery
- `SPI.bond` — Spiritual bonding, contracts & possession
- `SPI.domain` — Spiritual domains & sealing

### Space, time & gravity
- `SPA.space` — Spatial exchange, anchoring & manipulation
- `SPA.portal` — Portals & dimensional traversal
- `SPA.gravity` — Gravity, containment & inertia
- `SPA.time` — Temporal manipulation & protection
- `SPA.phase` — Vibration, phasing & intangible movement

### Genetics, forms & reproduction
- `GEN.archive` — Genetic analysis, archive & identification
- `GEN.form` — Full and partial species transformation
- `GEN.hybrid` — Hybrid synthesis & species creation
- `GEN.stability` — Genetic repair, stability & engineering
- `GEN.inherit` — Reproduction, inheritance & bloodlines
- `GEN.control` — Transformation speed, control & stability

### Symbiosis & distributed organisms
- `SYM.bond` — Biological bonding, host support & compatibility
- `SYM.hive` — Hive networks, shared identity & autonomy
- `SYM.distributed` — Multi-host, distributed organisms & colonies

### World, infrastructure & civilization
- `WOR.build` — Building, infrastructure & engineering
- `WOR.ecology` — Ecological interaction, restoration & terraforming
- `WOR.colony` — Colonization, civilization & migration
- `WOR.command` — Military command, territory & heralds
- `WOR.social` — Communication, diplomacy & cooperation

### Cosmic, reality & ascension
- `COS.stellar` — Stellar & cosmic metabolism and power
- `COS.travel` — Interstellar and cosmic traversal
- `COS.reality` — Reality, existence & divine ascension
- `COS.sovereign` — Advanced synthesis & sovereignty

## Survival-first review order and gap closure
Start with playable early survival capabilities, native perception, feeding/hydration, movement (crawl, hop, run, climb, swim where compatible), grabbing/harvesting, simple crafting, shelter, rest, basic combat/defense and recovery. Build the actual first-home tutorial before using advanced combat as the progression baseline. A native capability is available only if the creature has the actual compatible organ or mechanism; no arbitrary tutorial skill-point purchases for actions it can already perform. Native abilities, learned techniques, earned passive upgrades and research discoveries are distinct. Current recorded minimum levels begin at 26; retain source levels until a separate early-game record and gate review, not an automatic blanket decrease. Close explicitly empty subcategories (gathering/harvesting/preservation, cooking/shelter survival crafting, ground locomotion, swimming/diving, adhesion/burrowing/climbing, and natural elements) with individual records as we review rather than count fictional placeholders as completed. Existing conceptual abilities may have relevant secondary tags and must be consolidated before new entries.

## Individual ability dossier contract
Every ability must have one canonical ID and retain source provenance. Rename only with alias history. Clear player-readable summary and technical gameplay definition, type (native action, active, passive, transformation, construct, upgrade, mastery, etc.), family/subcategory, exact prerequisite ability/organ/knowledge/mastery/evidence, unlock process (alternatives where valid), level/stage/world gates, target and delivery/control input, effect calculation, units, range/area, startup/active/recovery/cooldown, cost and upkeep, compatible anatomy, interactions/imbuement, environmental dependence, limits/counters, failure handling and telegraph, PvE/NPC behavior, multiplayer eligibility, inheritance, upgrade options including their before/after mechanical changes, prerequisites/costs/trade-offs and specific acceptance tests. Keep missing fields explicitly pending; generic "increase power" or repeated percentage copies are not complete upgrades. Numeric values from source records are illustrative pending simulation/balance. Avoid forcing every passive trait into a combat wheel. No unauthorized permanent PvP control/asset loss, automatic omnipotence, unearned resurrection, or NPC favoritism.

## Upgrade model
Distinguish a separate linked ability (new ID and mechanic) from an upgrade of the same ID. A mastery improvement may improve efficiency, reliability, precision, duration or speed, but a branch upgrade must clearly specify what changes, how it is acquired, and what limitation remains. Specializations may be mutually exclusive where incompatible; declare tradeoffs. Do not let generic mastery bypass anatomy, knowledge, resource conservation, environment or functional prerequisites. Display before/after and status. Track detailed dossier count separately from existing defined-record and planning-slot counts. Do not call a milestone or upgrade implemented until tested in the actual engine.

## Review workflow
1. Locate canonical source and existing prerequisite/related records, preserving fields and IDs.
2. Assign primary category, secondary tags, and explicit overlap candidates; flag category ambiguity for individual review.
3. Fill dossier and all chosen upgrades with meaningful semantics, units and prerequisites; mark unresolved numbers rather than inventing final balance.
4. Validate references, compatibility, acquisition and counters; peer/review user feedback and test future runtime.
5. Only after approval, merge genuine duplicates (maintain aliases), create missing foundation abilities or adjust level gates. Never delete original branch allocation history.

First review batch: [Biomass consumption — four individual ability dossiers](../data/evolution-atlas/ability-reviews/biomass-consumption-v1.json). These are enhanced provisional design records linked to existing IDs, not new counted abilities. The rest of the catalogue remains pending individual detailed upgrade review.

Repository status is design only. No playable skill tree, actual stat balance or upgrade runtime execution has been verified.


## Survival foundation review continuation

[Review progress](EVOLUTION_ATLAS_SURVIVAL_REVIEW_PROGRESS.md) adds 13 early foundational candidate records with 52 milestone upgrades, plus detailed dossiers for 5 existing rest and dormancy abilities with 20 milestone upgrades; previous 4 consumption dossiers and 16 milestones preserved. Total 9/63 existing survival proposals have detailed dossiers. Candidate IDs remain separate pending individual approval and duplicate checks; no canonical record or planning-slot counts change. Native functions require compatible biology, not mandatory purchases. Intermediate mastery ranks, numeric costs and gameplay testing remain open; no live implementation is claimed.


## Survival first dossier pass complete

[Progress tracker](EVOLUTION_ATLAS_SURVIVAL_REVIEW_PROGRESS.md): 63/63 existing Survival & Metabolism proposals have initial detailed dossiers, including [36 environmental adaptation records](../data/evolution-atlas/ability-reviews/survival-environmental-adaptation-v1.json) and [18 resistance records](../data/evolution-atlas/ability-reviews/survival-biological-resistance-v1.json). Total 252 milestone upgrade proposals for existing records and 52 for 13 unapproved foundation candidates (304 combined). Original canonical source IDs, fields and allocation counts remain unchanged. Design review only; intermediate ranks, unresolved gates, balance, duplicates and engine testing pending.


## Anatomy and physical development — organs and structures

[Anatomy review progress](EVOLUTION_ATLAS_ANATOMY_REVIEW_PROGRESS.md) records 33/151 existing anatomy proposals reviewed, with [33 anatomical organ and structure dossiers](../data/evolution-atlas/ability-reviews/anatomical-organs-structures-v1.json) and 132 proposed upgrades. Overall: 96/2,112 existing first-pass dossiers, 13 separate survival foundation candidates and 436 proposed milestones (384 existing, 52 candidate). No canonical count or expansion allocation changes. Design only; individual approval, missing functional gates, intermediate ranks and gameplay testing remain pending.


## Robotic reprogramming and adaptive drone duties

[Robotic reprogramming and adaptive drone roles](ROBOTIC_REPROGRAMMING_AND_ADAPTIVE_DRONE_ROLES.md) records owner-directed fictional gameplay: players and NPC colonies can acquire compatible mechanical interface, programming, contested NPC machine redirection, modular drone retrofit, scouting/defense, multi-duty scheduling, habitat objective and local network coordination capabilities. Workers and overseer/command units may gain additional duties or change specialization within real hardware, resources, permission and resistance limits. Regional custom terraforming requires legitimate ecological knowledge and viable infrastructure. The independent robotic ecological backbone remains distributed; local changes cannot automatically commandeer all robots. Ordinary NPC autonomy, protected PvP, material accounting and task non-overlap remain. Ten review-only ability candidates and 40 proposed upgrades map to MAT.machines and WOR.ecology without changing canonical counts or planned slots. Design only; no runtime implementation or tested balancing claimed.


## Secret mission specialist shops, laboratories and trainers — owner refinement

[Specialist hubs and trainers](SECRET_MISSION_SPECIALIST_HUBS_AND_TRAINERS.md) expands the concealed construction arc into genuine persistent progression services: signal technology store, genetic ability exchange, structural workshop, adaptive organ sanctuary, energy grandmaster/academy, neural institute, combat master/trial arena and proposed integration workshop. Rare expert-made abilities/variants can be purchased or learned in-world subject to actual compatibility, functional prerequisites, stock, research and mastery; no automatic power or unrelated XP bypass. Combat training teaches longer and more fluid compatible combos, new build-specific techniques, and sampled observed behavior; the concealed antagonist uses only legitimately observed combat evidence for bounded, readable counters, not omniscience or auto-immunity. All real rewards remain meaningful and the clone reveal stays hidden. These services continue into free roam, with independent NPC access and legitimate provider continuity. Working hub names/inventories, costs, prerequisites, individual catalogue links and implementation remain open; no canonical count or expansion-slot changes.

## Ability-driven combat and original power design (2026-12-31)
The [binding combat and ability research specification](ABILITY_DRIVEN_COMBAT_AND_FIREARM_EXCLUSION.md) excludes conventional firearms, conventional firearm ammunition, firearm manufacture, loot and trade, including advanced technology and NPCs. Ranged weapon-like effects instead develop through original biological, elemental and supernatural projectile abilities with functional prerequisites. Native anatomy, martial arts and compatible powers are central; fantasy melee equipment remains optional. Character references are research into functional effects only, not in-world copies: original names, presentation, mechanics, acquisition and ecology are required. This rule supersedes any inconsistent wording above. Design only; implementation pending.

## Stat-driven progression and real combat thresholds (2026-12-31)
[Authoritative stat-driven evolution and damage specification](STAT_DRIVEN_EVOLUTION_AND_DAMAGE_THRESHOLDS.md): independently evolving persistent attributes, ability development points distinct from expendable energy, functional upgrade prerequisites, compatible food-driven lasting stat gains plus temporary meals, energy reserve vs throughput, and zero health damage when effective attack does not exceed applicable defense. A hit below both damage and impact thresholds does not flinch or displace the target. Conventional level bands and the old cap are superseded as combat/progression requirements. All players and NPCs obey the same laws; no invisible level scaling or minimum chip damage. This supersedes conflicting older level/nutrition/damage wording without changing story, protection or acquisition rules. Design only, implementation and balance testing pending.

## Comprehensive fictional attack research scope (2026-12-31)
Owner directive: systematically research attacks and offensive supernatural techniques across anime, manga, comics and related fictional media. Begin with Fire, Water, Air, Earth, Light and Darkness and extend to electricity, ice, metal, plant, poison/acid, crystal, sound/vibration, kinetic force, plasma, gravity, space/time, psychic, spiritual, cosmic and compatible hybrids. Record distinct underlying functional effects, delivery patterns and mechanics, including melee, projectiles, beams, volleys, bursts, area fields, constructs, traps, enhancement, transformations, summoned entities and environmental manipulation. Include defensive/utility derivatives separately where appropriate. Maintain source/continuity/coverage and duplicate mapping in a private research ledger; no claim of literally exhaustive coverage across all fiction until auditable evidence exists. Translate abstract mechanics into independently designed original names, visuals, anatomy, costs, conditions, counters, and unlock paths; do not reproduce recognizable signature techniques, characters or assets. Do not add conventional firearms. Normalize into existing atlas family/subfamily and unique IDs; distinguish a genuinely new ability from attack-pattern variants, elemental affinities and upgrade modifiers. Every original attack is independently developable through AP, energy output, efficiency, mastery, resources and prerequisites, with channel-specific damage/impact thresholds and equal NPC/player access. Do not count research candidates as implemented abilities. For the first review, build an element-by-delivery-pattern coverage matrix, check gaps, then detail individual records and upgrades one family at a time. Scope accepted, research and implementation pending.
