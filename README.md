# Lethal Absorption

**Tagline:** *Consume. Evolve. Survive.*

Lethal Absorption is an original open-world multiplayer action RPG concept in which a player begins as a single cell and evolves through increasingly complex life, superhuman forms, planetary apexes, cosmic entities, and potentially godlike existence. What the player consumes, studies, survives, creates, and masters shapes their body, abilities, and available evolution paths.

> **Project status:** This repository primarily stores game design documentation and now includes an initial standalone Python Reedwater ecosystem simulation prototype with an unexecuted unit-test suite. This is not a playable game; most designed systems have not been implemented or verified.

## Core pillars

- **The Evolution Atlas:** one massive, history-sensitive progression system spanning cellular biology through cosmic and reality-altering powers.
- **No fixed classes:** anatomy, abilities, mutations, discoveries, diet, environment, and player choices define each build.
- **Character identity and development:** body plan, evolution history, saved forms, active traits, and readable strengths/trade-offs create distinct characters.
- **Free-flow combat:** chain melee, weapons, powers, mobility, defense, summons, transformations, ultimates, and player-discovered combinations.
- **Action-RPG-first hunting:** tracking and pursuit feed into responsive, skill-based melee, dodging, combos, counters, cinematic boss encounters, and evolution; exploration, training, cooking, and progression remain equally important parts of the wider adventure.
- **Adaptive body-as-weapon:** a modular Anatomy Workshop lets compatible limbs, organs, armor, senses, wings, tails, tendrils, and other evolved parts change combat and movement; the design is documented but not implemented.
- **Adaptive movement and interaction:** responsive traversal changes with anatomy and terrain; adaptive third-person camera and contextual/direct physical interactions share consistent world rules.
- **Physical world handling:** grabbing, carrying, dragging, throwing, capturing, harvesting, and preserving objects or specimens depends on anatomy, target properties, terrain, and shared-world state.
- **Bottom-up evolution stages:** begin as a nutrient-gathering amoeba, evolve into a primitive organism, develop an open-ended creature body plan, unlock a species-dependent transformation, evolve for biological spaceflight, then unlock enhanced godlike absorption after conquering three planets.
- **Expandable power catalogue:** a broad, modular index spanning biology, anatomy, movement, senses, defense, elements, energy, psychic and magical abilities, transformations, absorption, technology, space, time, creation, cosmic powers, and godlike effects.
- **100-species body-plan catalogue:** original cellular, terrestrial, predatory, giant, aerial, aquatic, insectoid, sapient, supernatural, and cosmic species that can supply compatible traits for open-ended player evolution.
- **Anime- and game-inspired original characters:** distinctive original rivals, mentors, companions, faction leaders, bosses, and cosmic figures that evoke broad genre qualities without copying protected characters or signature expression.
- **Hidden god-tier slime lineage:** a seemingly basic slime can secretly unlock extraordinary powers and transformations through rare, specific in-world actions; the endgame is not revealed at character creation.
- **Hidden god-tier skeleton lineage:** an apparently ordinary skeleton can secretly evolve into an undead spellcaster and sovereign through discoveries, spell mastery, necromancy, summon command, strategic preparation, and rare evolution trials.
- **Hidden shadow sovereign route:** a seemingly overlooked survivor can earn bounded shadow-echo command through secret action gates, strategic mastery, and costly trials.
- **Limit-breaker martial ascendant route:** a fighter earns techniques and transformations through training, combat adaptation, energy control, and high-risk challenges.
- **Goblin reclaimer route:** a weak goblin can evolve through survival, selective consumption, crafting, learned techniques, and adaptive social or solo strategies.
- **Wukong-inspired mythic staff ascendant:** a planned playable staff-fighter route built around agility, feints, counters, traversal, mythic trials, and earned transformations, expressed through original character design.
- **Reactive persistent worlds:** ecosystems, NPCs, structures, wounds, evidence, environmental damage, plant growth, repairs, and recovery can continue after players leave.
- **Open, living world:** regions are available to discover without arbitrary story locks; physical access and survival still depend on anatomy and adaptation. NPCs, creatures, settlements, and ecosystems follow routines, react to evidence and player actions, and recover through bounded persistent simulation.
- **Destruction recovery and story continuity:** significant destruction creates a persistent incident; investigation and repair/cleanup begin after five in-world minutes. Repairable damage must normally recover within 20 in-world minutes. Fully destroyed objects may need a longer rebuild or remain lost when justified by severity and story consequences; story-critical progression must retain a coherent path forward.
- **Meaningful hunting:** stalking, pursuit, witness awareness, catch security, carrying, specimen preservation, and absorption circumstances can unlock rare evolutionary opportunities.
- **Dominance and investigation:** creatures and communities remember credible encounters, assess threats, and investigate evidence without magical omniscience.
- **Shared Discovery Network:** verified discoveries become available to other players as knowledge, while personal acquisition, compatibility, and mastery requirements still apply.
- **Player-legacy NPCs:** qualifying permanent defeats can leave privacy-controlled AI legacies based on validated character snapshots; they do not resurrect the playable character.
- **NPC-threat permanent death:** eligible NPC creatures, Alphas, bosses, and designated NPC adversaries can permanently end a character under fair encounter rules; stored research may guide a new life but cannot restore that character.
- **Protected, rewarding PvP:** player-versus-player outcomes are always non-permanent, regardless of rank or consent. All eligible participants earn mode-based rewards such as genetic samples/imprints, research clues, crafting materials, items, cosmetics, and rank/season progress; winners may earn a disclosed bonus. Rewards never steal the opponent’s owned assets or automatically copy their full build. Cooperative Resonance Fusion remains separate.
- **Planetary-to-cosmic progression:** planetary completion and biological survival capabilities are required before space travel. There are no vehicles or conventional spaceships; the player evolves into a Living Ship Form.

## Progression overview

Conventional character levels and the historical 1–1050 cap are superseded as power progression rules. Actual attributes, trait compatibility, ability investment, mastery and resource constraints determine combat capability. Main-story completion unlocks NG+ independently. The previous numeric bands are historical labels, not progression gates.

The Stage V superhuman form is the visual and scale baseline for ordinary player combat. Standard forms should be comparably sized even when their anatomy is alien. Optional Battle Mode expands the character according to evolved biology; Titan Form is intended for dedicated large-scale encounters. Level alone does not make a much larger character automatically win.

## Key systems

| System | Purpose |
|---|---|
| Character profile & evolution history | Track current anatomy, active/inactive traits, forms, adaptations, and major changes |
| Modular anatomy workshop | Open-ended mix-and-match anatomy builds with data-driven part interactions, compatibility previews, trade-offs, and combat effects |
| Movement, camera & world interaction | Responsive anatomy-aware traversal, adaptive third-person framing, contextual prompts plus direct physical manipulation, and persistent world reactions |
| Object & creature handling | Anatomy-dependent grabbing, carrying, dragging, throwing, capture, harvesting, specimen preservation, and shared-state safeguards |
| Evolution stage progression | Cellular survival → primitive organism → open-ended main creature stage → species-dependent transformation → biological spaceflight → godlike evolution after three planetary conquests |
| Master power catalogue | Expandable ability index with mechanisms, effects, requirements, limitations, counters, combinations, and stage evolution |
| Species and body plans | 100 proposed base species plus rules for absorption, hybrid anatomy, compatibility, and evolving beyond fixed species classes |
| Evolution Atlas | Discover and plan biology, abilities, fusion, transformations, and cosmic evolution |
| Ability growth | Individual ability levels, specialization branches, use-based mastery, fusion rank |
| Consumption & genetics | Absorb resources and compatible traits through research and evolution choices |
| Evolutionary Codex & Shared Discovery Network | Track species, traits, materials, combinations, evidence confidence, attribution, and verified discoveries shared with eligible players |
| Hunting & predation | Evaluate how a hunt is completed and what rare opportunities it qualifies for |
| Evolution Vault | Preserve eligible specimens, organs, research, and anatomy plans; never resurrection |
| Reactive world | Persist ecosystem changes, environmental damage, growth, healing, repairs, and NPC activity |
| Dominance & investigations | Track individual awareness, witnesses, evidence, reports, and plausible consequences |
| PvP, legacy NPCs & Resonance Fusion | Explicit high-stakes absorption matches, eligible defeated-player AI legacies, and optional coordinated co-op abilities |
| Living Ship Form | Biological flight from planetary atmosphere to space after required evolution |

## Species roster

The current concept roster contains **100 proposed original base species** across ten families: cellular/primitive, small terrestrial, predators/pack hunters, giants/armored, aerial, aquatic/deep ocean, insectoid/colony, sapient, supernatural/dimensional, and cosmic/space. Species may have subspecies, regional variants, mutations, hybrids, and ascended forms where justified. Variants should change gameplay, not just appearance. These are concepts, not implemented content.

## Design principles

1. A kill is not automatically a successful hunt.
2. Being seen, identified, reported, and caught are separate states.
3. Consumption creates opportunities; it does not automatically copy every target ability.
4. Powers combine when their properties, rules, costs, anatomy, and circumstances allow.
5. NPCs can only react to knowledge they could reasonably obtain.
6. Bosses communicate danger; Titan fights are designed for Titan-scale play.
7. The world persists and recovers according to its ecology and physical/supernatural rules.
8. Only eligible NPC-controlled threats can cause permanent character death. PvP cannot permanently remove a character or character assets/progression; research persistence is not resurrection.
9. No ship or vehicle bypasses biological spaceflight progression.
10. Large-scale population support is an aspiration requiring distributed simulation and authoritative servers, not a current capability claim.

## Documentation

- **[Full Game Design Bible](docs/GAME_DESIGN_BIBLE.md)** — consolidated specification for progression, combat, evolution, anatomy, hunting, species, PvP, world persistence, investigations, NPC behavior, planetary completion, biological spaceflight, modular anatomy upgrades, unresolved decisions, and governing rules.
- **[Skill Tree and Evolution Atlas](docs/SKILL_TREE_AND_EVOLUTION_ATLAS.md)** — detailed design for interconnected evolution nodes, ability progression, mastery, prerequisites, cross-branch synergies, build planning, respec, and future implementation acceptance gates. Design-only; not implemented or tested.
- **[Slime Master Character Blueprint](docs/SLIME_MASTER_CHARACTER_BLUEPRINT.md)** — the first full life-path reference, from a limbless cell to the Null Sovereign secret boss, including movement, absorption, anatomy, defense, combat, elements, splitting, transformations, cosmic progression, weaknesses, and implementation gates. Design-only; not implemented or tested.

## Inspirations

Broad design inspiration includes action RPG combat, open-world exploration, procedural universe discovery, deep build customization, and evolving ecosystems. Referenced touchstones include Dragon Ball Z: Kakarot, Borderlands 4, Marvel’s Spider-Man 2, Hogwarts Legacy, No Man’s Sky, Watch Dogs 2, The Division, Spore, Black Myth: Wukong, Path of Exile, and Star Wars Outlaws. These are references only: Lethal Absorption should use original characters, species, art, narrative, and implementation.

## Hidden god-tier slime lineage

The [Slime Action-Gated Evolution](docs/SLIME_ACTION_GATED_EVOLUTION.md) specification describes a secret evolution path from an apparently ordinary weak slime to a potential god-tier organism. Players uncover its abilities through specific actions, clues, experiments, and evolution conditions. It uses original lore and power names while drawing on broad slime-evolution ability themes. Design-only; not implemented gameplay.

## Hidden god-tier skeleton lineage

The [Hidden God-Tier Skeleton Ascendant](docs/HIDDEN_SKELETON_ASCENDANT.md) specification defines a concealed action-gated path from a weak skeleton to a powerful undead sovereign. Its broad themes include necromancy, spell preparation, summons, layered defenses, tactical magic, domain growth, and cosmic evolution, with original lore and powers. Design-only; not implemented gameplay.

## Character inspiration and original roster

The [Character Inspiration and Original Roster](docs/CHARACTER_INSPIRATION_AND_ORIGINAL_ROSTER.md) document turns broad inspiration from the games and anime referenced in the design bible into original character concepts, combat identities, transformation systems, factions, and story roles. It includes ten initial archetype seeds and rules for originality, character agency, absorption eligibility, and status tracking. These are proposed concepts, not implemented characters.

## Species and body-plan catalogue

The 100-concept roster and player evolution rules are maintained in [`docs/SPECIES_AND_BODY_PLAN_CATALOGUE.md`](docs/SPECIES_AND_BODY_PLAN_CATALOGUE.md). This is design documentation, not a claim of implemented species.

## Power and ability catalogue

The expandable master index is maintained in [`docs/POWER_ABILITY_CATALOGUE.md`](docs/POWER_ABILITY_CATALOGUE.md). It is a design inventory, not a claim that listed abilities are implemented or approved for launch.

## Ultimate and secret skill framework

Major ultimate and hidden skills are designed to be earned through specific actions, clues, research, survival feats, training, mastery, and combinations of conditions. Every skill needs explicit activation rules, effects and boundaries, costs, duration/recovery, counters, world response, readable telegraphs, and acceptance tests. Character routes should have distinct ultimate identities rather than sharing one universal power model.

**Absolute Nullification** is the slime's actual activated ultimate; its skill-tree capstone path unlocks and qualifies the skill. When active and fully qualified, it nullifies defined incoming damage and converts it into capped reserves. It is not always-on and does not automatically negate non-damage control effects.

- [Ultimate and Secret Skill Framework](docs/ULTIMATE_AND_SECRET_SKILL_FRAMEWORK.md) — shared quality bar and candidate ultimate directions for the slime, shadow-command sovereign, martial ascendant, goblin reclaimer, mythic staff ascendant, and undead spell sovereign.

This is design documentation only. The skills, unlock logic, UI, animations, balance, and tests are not claimed implemented or verified.

## Open design decisions

The design bible identifies unresolved choices including the exact level curve, NG+ inventory carryover, post-1050 progression, Vault persistence/death-loss rules, boss recovery, spawn protection, controller bindings, standard-form scale limits, species details, world privacy/access, investigation timings, and the technical architecture required for persistent multiplayer. Stage progression also retains open balancing decisions for transition thresholds, transformation costs, planetary-conquest validation, and godlike absorption yields.

The working title **Lethal Absorption** has not been checked for trademark or title availability.

## Ongoing documentation and implementation workflow

This repository is the central source of truth for the project. As development continues, record every agreed new feature or material design change in the relevant documentation during the same work sequence. Update this README when the project overview, major systems, or status changes. Keep the Game Design Bible synchronized with the detailed rules and dependencies. When features are implemented in code, update implementation-specific documentation and record what changed and what verification was actually performed. Clearly distinguish **proposed**, **approved/design-specified**, **in progress**, **implemented**, and **verified** work; never report a feature as implemented or tested without evidence. Preserve unresolved questions as open decisions rather than inventing answers. After repository changes, retrieve the changed files to confirm the updates landed.


## Additional hidden evolution routes

The [Shadow Sovereign, Limit-Breaker, and Goblin Evolution Routes](docs/SHADOW_SOVEREIGN_LIMIT_BREAKER_GOBLIN_ROUTES.md) specification adds three original route concepts broadly inspired by the kinds of progression the user referenced in *Solo Leveling*, *Dragon Ball*, and *Re:Monster*: a hidden echo-commanding sovereign, a training-driven martial ascendant, and a survival/crafting/consumption-driven goblin evolution. All names and mechanics are working concepts subject to originality review. Their unlocks are action-gated, with explicit limits and counterplay; the endgame is not revealed at character creation. Design-only; not implemented or tested.


## Wukong-inspired mythic staff ascendant

The [Mythic Staff Ascendant](docs/WUKONG_INSPIRED_MYTHIC_STAFF_ASCENDANT.md) specification makes Wukong-inspired staff-fighter gameplay an explicit part of the planned roster. The route focuses on technical staff combat, agility, feints, traversal, mythic trials, and bounded transformations. It uses original characters, lore, visuals, and abilities. Starting availability versus a hidden unlock remains an open decision. Design-only; not implemented or tested.


## Expanded ability coverage matrix

The approved ability roadmap now includes a cross-route coverage matrix for the shadow-command sovereign, limit-breaking martial ascendant, adaptive goblin reclaimer, mythic staff trickster, hidden god-tier slime, and undead spell sovereign. It records the intended ability families, progression gates, costs/counters, combinations, and implementation acceptance gates. This is design coverage—not implemented gameplay.

- [Expanded Ability Coverage Matrix](docs/EXPANDED_ABILITY_COVERAGE_MATRIX.md)
- [Power & Ability Catalogue](docs/POWER_ABILITY_CATALOGUE.md)

The goal is broad coverage of the power fantasies across the referenced shows and games through original mechanics and presentation, not a direct copy of exact licensed move lists, character designs, animations, or storylines. Every ability must become an individual catalogue record and pass implementation and test gates before it can be described as playable.


## Character-specific powerset requirement

The six requested routes are required as character-specific content packages—not generic archetypes alone: Sung Jinwoo, Goku, the central goblin protagonist of *Re:Monster*, Sun Wukong, Rimuru Tempest, and Ainz Ooal Gown. Each needs a source/version-scoped inventory of its individual abilities, passive traits, skills, transformations/forms, upgrades, and unlock conditions. Deferred content must remain tracked rather than silently omitted. Exact franchise content may require rights/licensing; do not assume permissions. This is a design requirement, not a claim that powers are already implemented.

- [Character-Specific Powerset Requirements](docs/CHARACTER_SPECIFIC_POWERSET_REQUIREMENTS.md)

## Cooking, equipment, stamina, and build synergy

Character development combines core attributes and training with meal-based bonuses, equipment and armor-set effects, anatomy/body plans, absorbed genetics, mutations, mastery, and environmental condition. Stamina is a levelable resource for sustained exertion; health, stamina, energy, recovery, defense, mobility, and other attributes must have distinct purposes. Cooking grants clearly timed meal effects without replacing permanent absorption/evolution. Gear provides bonuses and trade-offs, including anatomy-aware equipment and optional set bonuses. Build combinations must remain flexible and bounded rather than creating one mandatory best build.

- [Cooking, Equipment, Stats, and Build Synergy](docs/COOKING_EQUIPMENT_STATS_AND_BUILD_SYNERGY.md)

This is a design specification, not evidence of a playable implementation. Exact formulas, durations, drop rates, gear slots, stacking rules, and balance remain open until prototyped and tested.

## Perception-driven adaptive hunter AI

Enemies react to evidence the player creates—sight, sound, scent, vibration, environmental traces, or credible ally reports—according to their actual capabilities. They investigate, search last-known positions, can lose the trail, remember witnessed tactics, and adapt with readable counterplay. A bounded tension director may vary encounter pacing but cannot teleport enemies, grant impossible knowledge, or bypass safe-start and PvP protections.

- [Perception, Investigation, and Adaptive Hunter AI](docs/PERCEPTION_INVESTIGATION_AND_ADAPTIVE_HUNTER_AI.md)

This is a design requirement, not evidence of implemented or tested AI.


## Veyra base-planet ecology data

The initial Reedwater Basin ecology dataset is now available as structured JSON, paired with a JSON Schema contract:

- [Veyra ecology schema](data/schemas/veyra-ecology.schema.json)
- [Reedwater Basin seed dataset](data/veyra/reedwater-basin-ecology.json)
- [Reedwater Basin food-web specification](docs/VEYRA_REEDWATER_BASIN_FOOD_WEB.md)
- [Cohabitation, breeding, and heritable traits system](docs/COHABITATION_BREEDING_AND_HERITABLE_TRAITS_SYSTEM.md) — relationship rules, reproductive compatibility, inherited variation, and population change
- [Cross-species hybridization and species emergence](docs/CROSS_SPECIES_HYBRIDIZATION_AND_SPECIES_EMERGENCE_SYSTEM.md) — compatibility classes, hybrid offspring, genetic/trait exchange, fertility, and new species across generations
- [Landscape restoration and ecological balance system](docs/LANDSCAPE_RESTORATION_AND_ECOLOGICAL_BALANCE_SYSTEM.md) — species and sapient restoration roles, counter-restoration traits, assisted migration, and long-term landscape recovery
- [Veyra native plant and resource atlas](docs/VEYRA_NATIVE_PLANT_AND_RESOURCE_ATLAS.md)
- [Veyra ecology validator](tools/validate_veyra_ecology.py) — standard-library structural/reference checks
- [Veyra resource-balance test fixture](tools/test_veyra_resource_balance.py) — deterministic tests for flood redistribution, drought-paused renewal, and overharvesting

Run locally from the repository root with `python tools/validate_veyra_ecology.py`. This validates dataset structure and cross-record references only; it does not run the ecology simulation or certify proposed feeding relationships. Run the resource-balance fixture with `python tools/test_veyra_resource_balance.py`; its numeric values are synthetic tests, not canonical world-balance values.

These are design data, not a claim that runtime simulation is implemented. Interaction status and evidence fields intentionally separate hypotheses from implemented or tested behavior.

- **[Genetic Inheritance Catalogue and Compatibility Matrix](docs/GENETIC_INHERITANCE_CATALOGUE_AND_COMPATIBILITY_MATRIX.md)** — trait families, inheritance conflicts, latent genes, Veyra research candidates, lineage tracking, and species-emergence validation (design only).

- **[Reedwater Founding Genetics Dossiers](docs/VEYRA_REEDWATER_FOUNDING_GENETICS_DOSSIERS.md)** — first four Veyra species, 20 candidate inherited modules, six unresolved pairing records, and ecological inheritance requirements (design only).

- **[Reedwater Genetics Pass 2](docs/VEYRA_REEDWATER_GENETICS_PASS_2.md)** — Glass-Eyed Pouncer, Mire Needle, Moss-Horn Browser and Root-Crown Forager genetics and landscape effects (design only).

- **[Reedwater Genetics Pass 3](docs/VEYRA_REEDWATER_GENETICS_PASS_3.md)** — Current Dart, Reedstalker, Bark Lantern and Gloam Moth candidate genetics, reproductive uncertainties, and ecology (design only).

- **[Reedwater Ecosystem Simulation Contract](docs/VEYRA_REEDWATER_ECOSYSTEM_SIMULATION_CONTRACT.md)** — integrated lifecycle, habitat, food web, genetics, multiplayer persistence, and verification gates for the first 12 species (design only).

## Executable ecology prototype (early Phase B)

- [Reedwater Python simulator](simulation/reedwater.py) — standard-library habitat cells, 12-species registry, population cohorts, resource consumption, migration, predation, gated recruitment and serialized snapshots.
- [Reedwater unit tests](tests/test_reedwater.py) — twenty-nine authored tests; **execution result not yet verified**. Run from repository root: `python -m unittest discover -s tests -v`.
- [Ecosystem integration contract](docs/VEYRA_REEDWATER_ECOSYSTEM_SIMULATION_CONTRACT.md) — requirements and outstanding implementation gates.

**Limitations:** No actual time-stepping loop, persistent storage adapter, real genetics inheritance, creature AI, networking, or playable scene yet. This prototype is an initial scaffold, not completion of Phase B.

### Phase B continuation

The standalone simulator now supports bounded deterministic environmental ticks and versioned JSON snapshot restoration. Twenty-nine authored unit tests cover basic invariants, tick bounds and save/load round-trips. [GitHub Actions workflow](.github/workflows/reedwater-tests.yml) is committed to run tests on relevant pushes or manually. **No passing workflow result has been verified yet.** Environmental regeneration uses temporary abstract limits; it is not the complete seasonal ecosystem, real genetics, AI or persistent multiplayer server.

### Phase B seasonal ecology increment

The [Reedwater prototype](simulation/reedwater.py) now has an explicit `ecology_tick(season='wet'|'dry')` method. It applies bounded humidity/oxygen changes, finite Current Dart plankton and Bark Lantern fungal-film consumption, mortality when resources/habitat are inadequate, and logged ecological events. Other species do not yet receive automatic feeding or lifecycle rules. [Fifteen authored tests](tests/test_reedwater.py) cover the expanded code. **No passing test execution has been confirmed**; this remains a prototype with placeholder ecological rates, not a balanced ecosystem.

### Phase B larger integration batch

Added [lifecycle manager](simulation/lifecycle.py) (juvenile maturation, explicit evidence-gated same-species breeding, neighboring habitat seeking), [runnable demo](simulation/demo.py), [developer guide](simulation/README.md), and [lifecycle](tests/test_lifecycle.py) plus [demo](tests/test_demo.py) tests. **29 tests authored; passing execution remains unverified.** Run `python -m unittest discover -s tests -v` and `python -m simulation.demo` from repository root. The lifecycle manager's age counters are not yet persisted; no full autonomous ecosystem, aging-to-death, multiplayer, or playable game exists.

### World coordinator regression batch

The [world coordinator](simulation/world.py) now prevents a migrating cohort from moving through multiple cells in the same world turn. Six [world regression tests](tests/test_demo.py) were added to the existing test file, bringing the authored suite to **29 tests**. They cover deterministic world turns, full save/load, juvenile maturation clocks, season rejection, migration hop bounds, and malformed duplicate age records. **Passing CI or local execution has not been verified.**

### Input validation and CI hardening

The simulator rejects fractional transaction quantities and boolean/invalid environmental tick counts. The world loader checks species identifiers in saved lifecycle clocks. The [CI workflow](.github/workflows/reedwater-tests.yml) now checks Python syntax, runs the unit suite and runs the demo. **29 tests authored; workflow result still requires inspection before any passing claim.**

## Necromancy-to-divinity specialization

The [Residue Sovereignty specification](docs/NECROMANCY_TO_DIVINITY_SPECIALIZATION.md) and [500-ability structured catalogue](data/necromancy/index.json) describe 15 original, cross-linked progression branches, including construct evolution, soul and psychic powers, artifact engineering, military command, territory and conditional ascension. This is proposed design, not implemented gameplay; existing progression, genetic compatibility, permanent death and PvP rules govern it.

## Expanded energy and assimilation proposals

[Unified energy, assimilation and alternate forms](docs/ENERGY_ASSIMILATION_AND_ALTERNATE_FORMS.md) adds 112 individually proposed abilities in four structured catalogues: material weaving, consented skill assimilation, autonomous luminous formations and nocturnal transformation. These share existing anatomy, energy, hybridization, progression and protected multiplayer rules. 112 records are design-only, not implemented gameplay.

## Electromagnetic and living-metal evolution

[Lodestone Weave](docs/ELECTROMAGNETIC_AND_LIVING_METAL_EVOLUTION.md) introduces 80 original proposed abilities across 20 branches, including mineral assimilation, magnetic sensing, living metallic tissue, modular machinery and authorized habitat engineering. The [catalogue](data/electromagnetic/catalogue.json) has a 1,085-slot planning target. The standalone field-budget quote prototype is not a playable magnetic combat system.

## Unified species transformation, psionics and optional classes

[Unified fictional evolution](docs/UNIFIED_FICTIONAL_EVOLUTION_AND_SPECIES_TEMPLATES.md) defines the common player/NPC power ontology, 80 genome proposals, 48 psionic proposals, 20 enriched existing species templates and 12 optional specialization profiles. Original powers and designs only; no fixed classes, direct franchise copies or resurrection bypass. 820 defined ability proposals across tracked packages, not playable abilities.

## Universal emotional, hunting and survival behavior

[Adaptive predator, prey and morale](docs/ADAPTIVE_PREDATOR_PREY_AND_MORALE.md) is a standing requirement across player/NPC, ecology and civilization systems. [Emotional resonance](docs/EMOTIONAL_RESONANCE_AND_MANIFESTATION_EVOLUTION.md) adds 96 individual proposed abilities and six candidate species. Total tracked proposals: 916 (500 prior core plus 416 expansion records). Psychological and hunting allocations are overlap references, not additive. Existing permanent death, protected PvP and ascension rules remain unchanged; no playable implementation claimed.

## Autonomous raids and scout intelligence

[Autonomous warfare and scout intelligence](docs/AUTONOMOUS_WARFARE_AND_SCOUT_INTELLIGENCE.md) is a standing design requirement: resource-backed endless raids, autonomous bosses, persistent disputed territory, dedicated noncombat scouts, separate faction evidence archives, delayed verified reports and mid-raid order changes. The 1,805 warfare and 1,530 intelligence slots are overlap-aware planning targets, not additions to the 916 individual ability proposals. A standalone prototype is not integrated gameplay. Existing world, permanent defeat and PvP protections remain authoritative.

## Specialized occupations and multigenerational bloodlines

[Population organization, reproduction and succession](docs/NPC_OCCUPATIONS_BLOODLINES_AND_SUCCESSION.md) establishes 66 occupational roles, 15 caste concepts, species-specific reproductive leadership and independent lineages. Biological reinforcement requires mature, trained and available individuals. Existing genetic compatibility, identity, permanent defeat, PvP and progression rules take precedence. This is a design plus standalone prototype, not integrated world gameplay; the existing cohort simulator remains unchanged.

## Universal NPC intelligence (governing rule)

[Universal NPC intelligence](docs/UNIVERSAL_NPC_INTELLIGENCE.md) supersedes occupation-restrictive behavior descriptions: one shared brain, 20 decision categories and 30 traits for every NPC. Occupations modify priority, not reasoning access. All actions remain subject to anatomy, maturity, skill, knowledge, resources, consent and authority. No artificial spawn tether; immediate autonomous life and equal viable founding populations. Existing identity, terminal defeat, protected PvP and shared progression gates remain in force. Prototype only, not integrated gameplay.

## Unified autonomous world and persistent relationships

[Unified autonomous world master system](docs/UNIFIED_AUTONOMOUS_WORLD_MASTER.md) consolidates all 40 standing systems and original encounter history/relationship mechanics. All previous compatible designs remain. Persistent relationships apply to individuals and factions, NPC-to-NPC and player-to-NPC; evidence, verified knowledge, earned advancement and terminal defeat rules govern them. The former 1–1050 band is historical; advancement is open-ended and capability-driven. Standalone prototypes remain unintegrated.

## Emergency bloodline preservation and colony recovery

[Emergency bloodline preservation](docs/EMERGENCY_BLOODLINE_PRESERVATION.md) adds WORLD-41–50 to the cumulative framework (50 systems). Reproductive leaders may independently initiate voluntary evacuation; actual survivors, habitat compatibility, resources and valid reproduction govern recovery. Existing identity/permanent defeat, genetic compatibility, protected PvP and progression rules stand. No automatic reset or resurrection; tested standalone transfer model only, not a live world integration.

## Cumulative design overview

[Complete design overview](docs/COMPLETE_DESIGN_OVERVIEW.md) is the retained 2026-12-22 design snapshot and continuation index. It supplements, not replaces, the master registry and detailed specifications.

## Adaptive biomass and living anatomy expansion

[Adaptive biomass and living anatomy](docs/ADAPTIVE_BIOMASS_AND_LIVING_ANATOMY.md) adds 68 individually proposed records across 17 branches and 1,675 preliminary planning slots. Current tracked proposals: 984 (500 core + 484 expansion records). Shared absorption, genetics, anatomy, resource and identity rules remain; all 50 world systems and 100 original base species concepts remain. This expansion is design only, not tested gameplay. The earlier dated overview/counts remain historical snapshots.


## Environmental energy and solar expansion

[Environmental energy and solar evolution](docs/ENVIRONMENTAL_ENERGY_AND_SOLAR_EVOLUTION.md) adds 68 individually proposed records across 17 branches and 1,700 planning slots. Current tracked proposals: 1,052 (500 core + 552 expansion records across 194 branches in ten expansion packages, with 12,265 expansion planning slots). Previous dated counts are historical snapshots. All established 50 world systems and 100 original base species concepts remain. Shared power cycles, temporary form and NPC psychology modifiers, energy reserves, environmental and anatomical compatibility and fictional vitality overdrive apply to player and NPC evolution. Design only; no gameplay implementation or balancing tested.


## Velocity, form archive, spiritual, stellar and covenant expansion

[Combined evolution specification](docs/VELOCITY_FORMS_SPIRITUAL_STELLAR_AND_COVENANT_EVOLUTION.md) adds 428 design records across 107 branches and 13,900 planning slots. Current tracked proposals: 1,480 (500 core + 980 expansion records across 301 branches in 15 packages, 26,165 expansion planning slots). Prior counts remain historical. All 50 world systems, 100 base species concepts and existing rules remain. Design only; no gameplay implementation or balance testing.


## Biological symbiosis and hive expansion

[Biological symbiosis and hive evolution](docs/BIOLOGICAL_SYMBIOSIS_AND_HIVE_EVOLUTION.md) adds 100 defined proposals across 25 branches and 3,900 planning slots. Current tracked proposals: 1,580 (500 core + 1,080 expansion records across 326 branches in 16 packages, 30,065 expansion planning slots). Prior counts are historical snapshots. Independent biological partners, voluntary links, bounded NPC parasitism, resource conservation, host support, hereditary traits, autonomous hives and living infrastructure share the established 50 world systems and 100 original base species concepts. Existing gates, protected PvP and identity/defeat rules remain. Design only; no gameplay implementation or balancing tested.


## Stress adaptation and titan evolution expansion

[Stress adaptation and titan evolution](docs/STRESS_ADAPTATION_AND_TITAN_EVOLUTION.md) adds 104 individually defined proposals across 26 branches and 4,350 preliminary planning slots. Current tracked proposals: 1,684 (500 core + 1,184 expansion records across 352 branches in 17 packages, 34,415 expansion planning slots). Prior counts remain historical snapshots. Shared affect empowerment, fictional gamma metabolism, adaptive stress, body mass conservation, consciousness aspects, local persistent physical damage and conditional anchored recovery integrate existing rules. All 50 world systems and 100 original base species concepts remain. Design only, not implemented or gameplay-tested.


## Cosmic matter, ocular evolution and consciousness integrity expansion

[Combined evolution specification](docs/COSMIC_MATTER_OCULAR_AND_CONSCIOUSNESS_EVOLUTION.md) adds 428 defined ability proposals across 107 branches and 23,950 preliminary planning slots. Current tracked proposals: 2,112 (500 core + 1,612 expansions, 459 branches across 21 packages, 58,365 expansion planning slots). Prior counts remain historical. Cosmic metabolism, matter conversion, travel, autonomous heralds, planetary restoration, independent ocular organs, sensory verification, observation learning, external manifestations, nonlethal containment, bounded NPC influence, identity protection, liberation, burst movement, spatial exchange, gravity containment, elemental shaping, foreign power, multi-reservoir accounting and dimensional colonies reuse existing shared rules. All 50 foundational world systems and 100 original base species concepts remain. Design only, not implemented or gameplay-tested.


## Universal sensory vision and context-sensitive controls

[Universal sensory vision and context controls](docs/UNIVERSAL_SENSORY_VISION_AND_CONTEXT_CONTROLS.md) is an owner-approved design requirement. Optical, thermal, trail-only chemical, vibration echoes, electrical signatures and spiritual signatures are distinct information channels rather than cosmetic filters. Spatial perception uses a sensed overhead/oblique tactical view, never omniscient map access. Energy presentation remains open for review. Primitive slime begins with chemical and vibration (no optical/thermal vision); NPCs obey the same evidence limits. R1 is dedicated to grab outside R2 wheel mode; R2+R1 cycles the next wheel. Context-dependent L2 focus/guard and R3 sensory/target/cast inputs retain the approved basic face-button layout. This is a locked design, not implemented gameplay.


## Survival-first tutorial and permanent first home

[Survival-first tutorial and home bases](docs/SURVIVAL_FIRST_TUTORIAL_AND_HOME_BASES.md) records an owner-supplied opening design: species-adaptive survival instruction within a temporary protected perimeter, ongoing exterior ecology, constructing and retaining a protected first home, action-based tutorial completion without buying all 30 foundation unlocks, then unrestricted exploration subject to real survival constraints. Additional homes may face organic discovery, occupation, and raids under the existing protected-PvP rules. Five total homes and ten-mile spacing are proposed, with pairwise interpretation pending confirmation. Design only; the separately described turn-based prototype is not integrated gameplay.


## Universal survival, metabolism and crafting

[Universal survival, metabolism and crafting](docs/UNIVERSAL_SURVIVAL_METABOLISM_AND_CRAFTING.md) specifies the survival-first loop: species-compatible nourishment, hydration/moisture, stamina, energy, thermal condition, respiration, fatigue, wounds and biomass; gather, harvest, process, consume, craft, build, store, defend and recover. Player and autonomous NPC needs share evidence and resource rules. The original protected first home remains, while secondary homes use existing discovery and raid rules. Advanced organisms earn alternate sustainable metabolism, not automatic immunity. Design only; exact rates, offline rules and gameplay implementation remain open.


## Master Evolution Atlas taxonomy and individual ability review

[Master taxonomy and ability review](docs/EVOLUTION_ATLAS_TAXONOMY_AND_ABILITY_REVIEW.md) organizes all 474 existing source branches and 2,112 distinct proposals into 15 proposed master families and 84 subcategories. [Machine-readable crosswalk](data/evolution-atlas/branch-taxonomy-v1.json) retains every original branch, record ID and 58,365 expansion-slot allocation. Classification is provisional; no deletion, duplicate merger, level change or new count. All 2,112 recorded ability minima are >=26; early survival coverage needs individual records. [First review batch](data/evolution-atlas/ability-reviews/biomass-consumption-v1.json) details four existing biomass-consumption abilities and sixteen proposed upgrade milestones, without adding canonical abilities. The remaining individual reviews and playable implementation are pending.


## Survival skill review — foundation and recovery pass

[Survival review progress](docs/EVOLUTION_ATLAS_SURVIVAL_REVIEW_PROGRESS.md) tracks 63/63 existing Survival & Metabolism proposals with first-pass detailed dossiers, 13 separate foundational candidates and 304 proposed upgrade milestones (252 existing-ability, 52 candidate). Latest pass adds 54 detailed dossiers and 216 milestones across [environmental adaptation](data/evolution-atlas/ability-reviews/survival-environmental-adaptation-v1.json) and [biological resistance](data/evolution-atlas/ability-reviews/survival-biological-resistance-v1.json). The canonical 2,112 proposals and 58,365 expansion slots remain unchanged. Individual approval, unresolved functional gates, intermediate mastery ranks, duplicates, balancing and engine tests remain pending. No gameplay implementation claimed.



## Anatomy and physical development — organs and structures

[Anatomy review progress](docs/EVOLUTION_ATLAS_ANATOMY_REVIEW_PROGRESS.md) records 33/151 existing anatomy proposals reviewed, with [33 anatomical organ and structure dossiers](data/evolution-atlas/ability-reviews/anatomical-organs-structures-v1.json) and 132 proposed upgrades. Overall: 96/2,112 existing first-pass dossiers, 13 separate survival foundation candidates and 436 proposed milestones (384 existing, 52 candidate). No canonical count or expansion allocation changes. Design only; individual approval, missing functional gates, intermediate ranks and gameplay testing remain pending.


## Damage-dependent harvesting and consumption

[Condition-based harvesting and elemental reactions](docs/CONDITION_BASED_HARVESTING_AND_ELEMENTAL_REACTIONS.md) records the owner's requirement that defeated-organism consumption yields experience, genetic information and resources according to actual component condition, damage types, anatomical properties, phase transitions, environmental decay and compatibility. Preserve finite resource ledgers, non-duplicated XP, legitimate ability acquisition and existing protected-PvP rules. Apply this rule across all ability dossiers. No new canonical abilities or slots; design only.


## Genetic custodians and species recovery

[Genetic Custodian and Species Recovery](docs/GENETIC_CUSTODIAN_AND_SPECIES_RECOVERY.md) records the owner's dedicated NPC conservation requirement: proactively gather permissible viable samples from battle aftermath and living sources, detect declining lineages through evidence, preserve genetic data/material under real storage constraints, and support compatible repopulation and ecosystem recovery. Rare species/subspecies remain distinct. New offspring are not resurrected original individuals; true extinction remains possible if no legitimate reconstruction path survives. Existing 50-world-system and ability counts remain unchanged; proposed working role/species names and balance values remain open. Design only.


## Galactic robotic ecological backbone — owner clarification

[Galactic robotic ecological backbone](docs/GALACTIC_ROBOTIC_ECOLOGICAL_BACKBONE.md) establishes a dedicated galaxy-wide robot species as a last-resort ecological safety net when native NPCs and restoration processes are absent or unable to recover. Its sole mission is habitat/world reconstruction, plant-life restoration and sustainable ecological population recovery, not recreation of individual NPCs or civilizations. Ordinary genetic custodians, NPC bloodline preservation, and local restoration guilds remain independent and unchanged; the robotic system supplements rather than replaces them. Robots prioritize plants, soil, water and ecological foundations, use actual archived resources and viable technology, and do not erase encounter history or guarantee instant respawns. Final species name, deployment density and balancing remain open. Design only; no additional canonical records or slots counted.


## Ecological surveyor activation and complementary restoration — owner clarification

[Activation, cadence and work coordination](docs/ECOLOGICAL_SURVEYOR_ACTIVATION_AND_COORDINATION.md) defines evidence-driven damage assessment, severity-tier routine checks (7 in-game days stable, 24 hours minor, 6 hours moderate, 1 hour major, 15 minutes critical), immediate reassessment upon credible new damage, verified local capacity and non-overlapping work reservations. When local recovery is sufficient, robots may move on; when major damage benefits from faster coordinated recovery, they assist with distinct work packages even if native NPCs are present. Critical or unstaffed damaged habitats may trigger urgent fallback; healthy uninhabited sites do not. Travel, actual resources, permissions, local autonomy, ecology and identity protections remain. Timing, thresholds and 20% acceleration benchmark are proposed tuning values, not engine-tested or final. No additional canonical records counted.


## Robotic reprogramming and adaptive drone duties

[Robotic reprogramming and adaptive drone roles](docs/ROBOTIC_REPROGRAMMING_AND_ADAPTIVE_DRONE_ROLES.md) records owner-directed fictional gameplay: players and NPC colonies can acquire compatible mechanical interface, programming, contested NPC machine redirection, modular drone retrofit, scouting/defense, multi-duty scheduling, habitat objective and local network coordination capabilities. Workers and overseer/command units may gain additional duties or change specialization within real hardware, resources, permission and resistance limits. Regional custom terraforming requires legitimate ecological knowledge and viable infrastructure. The independent robotic ecological backbone remains distributed; local changes cannot automatically commandeer all robots. Ordinary NPC autonomy, protected PvP, material accounting and task non-overlap remain. Ten review-only ability candidates and 40 proposed upgrades map to MAT.machines and WOR.ecology without changing canonical counts or planned slots. Design only; no runtime implementation or tested balancing claimed.


## Owner-approved main story — the Guide and mirror clone

[The Guide and Mirror Clone](docs/MAIN_STORY_THE_GUIDE_AND_MIRROR_CLONE.md) locks the main campaign arc: initially unidentified tutorial voice helps a living player survive and evolve; later revealed as an independently diverged member of the galactic ecological restoration robot species, with a concealed plan to take over the player's body/identity. Accumulated legitimate mutations and adaptations prevent full assimilation. The Guide constructs a separate recognizable clone of the player's build as the final main-story boss and attempts to replace the original. Victory resolves the takeover threat and returns the player to continuing free roam; optional existing NG+ unlock remains, no forced reset. Larger restoration species remains primarily non-hostile and independent; tutorial protections, native senses, functional acquisition, player identity/asset restrictions, NPC autonomy and existing terminal-defeat rules remain. Boss exact snapshot, story names, scenes, defeat/retry, rewards and final disposition remain design decisions. Owner-approved core narrative, not implemented or gameplay-tested.


## Concealed reconstruction arc — owner-approved story refinement

[Hidden reconstruction missions and final reveal](docs/MAIN_STORY_HIDDEN_RECONSTRUCTION_MISSIONS.md) locks the surprise: following failed assimilation, the player pursues real upgrades and credible restoration/engineering objectives, unknowingly supplying a separate funded and compatible mirror-body construction process. The Guide appears disconnected or contained but survives through a legitimate route; ordinary NPCs need not be complicit. The player is not told a clone or final boss is being built; its mind transfers after viable construction and the replica is only disclosed at the climactic encounter. Eight working mission concepts map each real benefit to a hidden component or capability, without duplicate resources or player asset theft. Exact mission names, tasks, routes, dialogue and staging remain proposed; this is owner-approved plot direction, not implemented or gameplay-tested. Existing victory/free-roam and optional NG+ remain.


## Secret mission specialist shops, laboratories and trainers — owner refinement

[Specialist hubs and trainers](docs/SECRET_MISSION_SPECIALIST_HUBS_AND_TRAINERS.md) expands the concealed construction arc into genuine persistent progression services: signal technology store, genetic ability exchange, structural workshop, adaptive organ sanctuary, energy grandmaster/academy, neural institute, combat master/trial arena and proposed integration workshop. Rare expert-made abilities/variants can be purchased or learned in-world subject to actual compatibility, functional prerequisites, stock, research and mastery; no automatic power or unrelated XP bypass. Combat training teaches longer and more fluid compatible combos, new build-specific techniques, and sampled observed behavior; the concealed antagonist uses only legitimately observed combat evidence for bounded, readable counters, not omniscience or auto-immunity. All real rewards remain meaningful and the clone reveal stays hidden. These services continue into free roam, with independent NPC access and legitimate provider continuity. Working hub names/inventories, costs, prerequisites, individual catalogue links and implementation remain open; no canonical count or expansion-slot changes.


## False ending, hidden true ending and visiting NPC trigger — owner-approved refinement

[False ending and hidden true-ending route](docs/FALSE_ENDING_AND_HIDDEN_TRUE_ENDING_ROUTE.md) supersedes any compulsory mirror encounter or story-locked specialist shop. Failed assimilation ends in a convincing apparent conclusion cutscene; the voice stops and normal free roam resumes. All eight locations and legitimate ordinary services can be discovered before that ending. Only after the apparent ending, the player must return to the shops in the exact prescribed 1–8 order. At each correct return a distinct new NPC visitor, absent on prior visits to that shop, provides new information; the player interacts to begin a simple genuine gather-materials, locate-something, or fight-eligible-NPC objective (or compatible combination). Early/out-of-order visits and ordinary purchases never trigger or credit hidden stages; no public secret-ending quest marker or spoiler. Completion of each enables the next visitor; mission 7 trials collect actual combat evidence; mission 8 final validation leads to Act VII reveal/dialogue, not automatic combat. Player regains control and must approach and explicitly interact to start the Mirror encounter. Victory completes the optional true ending and preserves free roam/optional NG+; false-ending NG+ availability remains undecided. All original service benefits, NPC autonomy, resource-accounting, identity and protected PvP rules persist. Exact NPC names, locations/tasks, clue design, interaction mapping and implementation remain open. Owner-approved structure, not engine implemented or tested.


## Owner-approved traveling specialist merchants

[Protected traveling specialist merchants](docs/PROTECTED_TRAVELING_SPECIALIST_MERCHANTS.md) supersedes fixed-location shop assumptions: the eight specialist services belong to persistent indestructible traveling merchant NPCs, encountered after the tutorial in randomized initial safe areas and roaming independent routes per world. No fixed geographic trail, no external displacement, damage, path editing, combat control or hacking of these protected merchants. Normal stops occur for valid nearby player/NPC interactions; detected danger ahead causes a safe stop for three minutes, followed by validated teleport past the hazard if it persists, on the same intended route. Three in-game minutes is the proposed time interpretation. Regional fast travel to eligible discovered areas helps players approach the merchant's possible route, never directly summon/teleport to the merchant. Seed/route progress, identities, inventory and visits persist across loads; shared world uses consistent authoritative physical positions. The hidden true-ending sequence checks the merchant service identities, not coordinates, and the expected new post-ending NPC contact appears at a valid merchant encounter; early or wrong-order encounters remain ordinary trade. Mission 8 leads to an actual final testing area, surprise reveal and voluntary boss initiation. Existing NPC vulnerability and eligible robotic hacking remain outside this explicit protected merchant exception. Exact travel routes, appearances, trade-stop rules, fast travel timing/cost and three-minute time scale remain open. Design only, not engine implemented or tested; no ability count changes.


## Owner-approved mobile market platforms and combat-gated boarding

[Traveling market platforms and boarding protection](docs/TRAVELING_MARKET_PLATFORMS_AND_BOARDING_PROTECTION.md) expands protected roaming specialists into land-based walkable market carts, approximately 8–9 distinct shops per platform. Proposed fleet retains eight principal specialist identities, each anchoring a mobile market with supporting vendors. Approaching players cause a safe stop for boarding; eligible players can shop aboard while market continues moving. NPCs/creatures ignore market and legitimately boarded passengers, but active combat/pursuit blocks boarding protection. Cart waits three minutes for legitimate defeat/disengagement; proposed expiry behavior departs without still-engaged player if safe. Route, platforms, merchants and valid onboard protection cannot be manipulated or exploited for attacks/instant combat escape. Existing hazard detection/three-minute bypass retained, with legitimate onboard passenger continuation proposed. Regional fast travel and randomized roaming remain; hidden sequence checks principal service identity, not location or support vendors, and final test arena remains separate. This is an explicit protected merchant transport exception, not controllable player vehicles or progression bypass. Existing three-minute in-game interpretation, exact fleet composition, stock, boarding/exit rules and runtime balance remain proposed. Design only, not implemented/tested; no canonical ability totals changed.


## Predominantly robotic traveling marketplaces — owner clarification

[Traveling market platforms and boarding protection](docs/TRAVELING_MARKET_PLATFORMS_AND_BOARDING_PROTECTION.md) establishes robotic-majority merchant communities, with compatible living customers and occasional nonrobotic traders permitted. Ordinary creatures generally have no prey/territorial interest in market robots or their cart, even if detectable; explicit protected-market rules remain for exceptional aggressors. Valid onboard passenger protection, active-combat boarding gate, three-minute wait and hazard avoidance remain unchanged. This exception does not make all robots invulnerable or remove normal robotic hacking, NPC autonomy or independent ecological restoration duties. Exact staff composition and robot origins remain design choices. Design only, no canonical count changes or runtime testing.

## Ability-driven combat and original power design (2026-12-31)
The [binding combat and ability research specification](docs/ABILITY_DRIVEN_COMBAT_AND_FIREARM_EXCLUSION.md) excludes conventional firearms, conventional firearm ammunition, firearm manufacture, loot and trade, including advanced technology and NPCs. Ranged weapon-like effects instead develop through original biological, elemental and supernatural projectile abilities with functional prerequisites. Native anatomy, martial arts and compatible powers are central; fantasy melee equipment remains optional. Character references are research into functional effects only, not in-world copies: original names, presentation, mechanics, acquisition and ecology are required. This rule supersedes any inconsistent wording above. Design only; implementation pending.

## Stat-driven progression and real combat thresholds (2026-12-31)
[Authoritative stat-driven evolution and damage specification](docs/STAT_DRIVEN_EVOLUTION_AND_DAMAGE_THRESHOLDS.md): independently evolving persistent attributes, ability development points distinct from expendable energy, functional upgrade prerequisites, compatible food-driven lasting stat gains plus temporary meals, energy reserve vs throughput, and zero health damage when effective attack does not exceed applicable defense. A hit below both damage and impact thresholds does not flinch or displace the target. Conventional level bands and the old cap are superseded as combat/progression requirements. All players and NPCs obey the same laws; no invisible level scaling or minimum chip damage. This supersedes conflicting older level/nutrition/damage wording without changing story, protection or acquisition rules. Design only, implementation and balance testing pending.
