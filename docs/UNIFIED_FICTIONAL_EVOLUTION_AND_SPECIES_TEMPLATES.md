# Lethal Absorption — Unified fictional evolution and species templates

**Status:** Design proposal and initial structured catalogues, not a playable game. User direction: character and creature references are player and NPC capability requirements, not just aesthetic inspiration. Build an open-ended universe of original character archetypes, species, active and passive powers, transformations, professions and opponents. Support the broad functional range of fantasy, superhero, science fiction, anime, animation and other fiction without reproducing proprietary characters, their exact movesets, costumes, lore, assets or distinctive presentation. No claim that every work of fiction has been inventoried or that any licensed character is available. Future references become additional capability requirements, with provenance and status tracking.

## 1. One unified system, not isolated franchise trees

A species is an ecological biological platform. A class is an optional learned specialization. A character is an individual history, body plan, skill library and relationship state. An ability is a validated combination of source, energy/material type, effect, delivery, target, modifier, resource/slot requirements, counter and stage. A form is a reversible expression of a compatible body plan; permanent evolution is an independently acquired living change. Powers do not belong exclusively to a class or species. NPCs use the same underlying rules with authored role, behavior, equipped actions and encounter tuning; they do not automatically get every player option.

User clarified optional classes fit: [12 starter specialization profiles](../data/progression/class_specializations.json). Learn a class from a meaningful training, discovery or faction trial, equip one or two role presets at a safe station, switch without losing legitimate progression. Classes initially organize role-specific training quests and loadouts only, no automatic powers or numerical advantage. No compulsory humanoid anatomy; roles can use natural limbs, sensory tissue or compatible foci. Class-based bonuses, active slot limits and progression economies remain provisional. Existing cell start, personal choice, body-plan availability, permanent death and progression rules remain governing. Base-species profiles are available as NPC templates and potential evolved player forms, not instant access to endgame bodies.

## 2. Capability coverage registry
Use the following common domains; every new supplied ability becomes a concrete record or a link to an existing record where its behavior is genuinely equivalent. Do not inflate count by renaming the same effect; implement alternate source/delivery variants only where behavior differs. Track each reference's broad mechanism, qualifying forms, expected behavior, variants, passives, counters, progression, source scope and status; never assert exhaustive canonical coverage.

| Domain | Mechanisms and integration |
|---|---|
| Biological absorption | Consumption, sample acquisition, energy/material conversion; existing slime and AS |
| Genetic evolution | GE sequencing, module evidence and stability |
| Anatomical transformation | GE partial/complete expression, anatomy workshop |
| Species replication | GE template archive, verified body reconstruction |
| Hybridization | Existing compatibility graph plus GE form composition |
| Regeneration | ND-IMM, NV-REG, PS-REG; repair current living individual |
| Physical enhancement | natural weapon, movement, muscular and skeletal routes |
| Sensory evolution | chemical, vibration, visual, thermal, magnetic EM, psionic PS and other sensory views |
| Elemental manipulation | thermal/matter forms, typed fields, compatible environmental interactions |
| Energy manipulation | shared reserve, direct projection, PL formations, MI infusion |
| Magnetic manipulation | EM local field and material response |
| Gravitational manipulation | independent bounded gravity source and force effects, future detailed catalogue |
| Temporal manipulation | localized time-related rules and cues, no history reversal or death exploit |
| Spatial manipulation | ND-DIM, verified local movement and anchors |
| Dimensional travel | existing travel gates and Living Ship; no bypass |
| Spiritual evolution | ND-SOL and NV living supernatural routes |
| Necromancy | ND constructs and decay |
| Psychic evolution | PS communication, defense, force and projection |
| Intelligence development | evidence, knowledge, cognitive capacity, research |
| Technological integration | EM machinery, living compatibility and MI equipment |
| Chemical manipulation | fictional organs and compatible effects; no real harmful synthesis instructions |
| Material manipulation | MI and EM fabrication/stock conservation |
| Environmental adaptation | GE-ENV, habitats, ecology |
| Reproduction/inheritance | C0–C5/CX plus GE-HER; no automatic species creation |
| Hive consciousness | voluntary or species-specific authored network, shared bandwidth |
| Creature command | ND-CMD, EM-ROB, PL-AUT, PS-NET |
| Magical research | ND-ARC, ND-KNW, independent evidence and preparation |
| Cosmic evolution | existing space survival, GE/PS cosmic qualifications |
| Divine ascension | level 951+ and three distinct completed conquests |
| Reality manipulation | ND-REAL and bounded local PS variants; no world/history override |

Source ideas from Vecna, adaptive slime, shadow-command protagonist, regenerative mutant, spatial mutant, kinetic projector, cryogenic elemental, material infuser, ability borrower, luminous formation, magnetic engineer, alien transformation technology and psychic/cosmic host are mapped to these common domains. No franchise character is recreated. Add incoming ideas to the same graph using stable aliases and dependencies; different sources (biological, spiritual, learned magic, artificial, cosmic, temporary borrowed) can realize the same effect while retaining distinct permissions, cost, counter and anatomy. Example telekinetic lift versus magnetic lift: both share mass, geometry and ownership handler, but magnetic lift requires responsive substrate; psionic lift consumes cognitive bandwidth instead. One universal resource ledger prevents multiple reserve duplicates.

## 3. New records and templates
- [Genome development](../data/genome/catalogue.json): 80 individually specified abilities across 20 branches. The supplied category table sums to 1,380 planning slots, not the trailing 1,420 statement. 1,300 unspecified slots remain before deduplication.
- [Psionic development](../data/psionic/catalogue.json): 48 abilities across 24 branches; planning target 1,540. The resurrection concept is mapped to **living pre-terminal recovery and permitted research legacy**, preserving established irreversible death. No anchor, duplicated body, form, backup, or cosmic power restores a permanently defeated player character.
- [Species templates](../data/genome/species_templates.json): 20 original roster entries expanded into candidate template dossiers, two from each of 10 existing families. Not 20 additional species; 100 roster concepts remain the starting inventory. Template IDs reference roster numbers. Not assigned to Veyra or any planet, not observed, not game-ready.
- [Optional class profiles](../data/progression/class_specializations.json): 12 cross-domain learnable roles, with actual starter and advancement references.
- Existing 500 necromancy and 192 expansion records remain; these 128 new records give **820 individually designed abilities across the tracked packages**, not all available powers or a playable count. This is a first inclusion pass rather than exhaustive coverage. Overlapping legacy abilities need eventual audit and consolidation.

## 4. Biological archive and form lifecycle
Actual personal encounter, legal or eligible sample, provenance, research evidence, verified essential anatomy, completeness 100% for full form, expression compatibility, stage, mastery, environment, mass, energy and control budget, candidate preview, deliberate activation, safe reversal, and verified result. Partial expression needs verified relevant module (not 100% of species), compatible socket, resource and confidence. Incomplete samples unlock research only. A template descriptor is not a creature, a copy of its complete skill library, a duplicate physical item or a person. Artificial or learned powers are not automatically replicated by a genetic template. Identity persists; active inventory, health and damage state carry through form changes after body-specific normalization with no free heal, loss of protected assets, or reset of cooldowns. Reserve additional mass from existing eligible stock, never create mass from nothing; discarded temporary mass becomes bounded recorded stock, not duplicate material. Safe-space collision checks prevent clipping, forced resizing or traversal bypass. Base form restoration allowed only while alive, subject to authoritative terminal state. Living Ship remains biological and stage gated.

Prototype form requirements: complete template 100%, compatible expression proof, rank 5 for single template and rank 10 for hybrid, stability >=60/100, suitable environment, at least 30 reserve, mass available >= required form mass, no ownership or protected area violation. Temporary form initial max 20s (cosmic 12s), sustain 2 energy/s, recovery 2s, cooldown minimum 30s. Activating at insufficient reserves fails before debit. Individual abilities may impose stronger constraints. Hybrid is an explicitly designed composition with primary chassis and supported module list, not stacking all parents' powers/stat bonuses. Two or more template combinations are theoretical; compute on demand using compatibility, slot budget and valid morphology; do not generate billions of records. A 100-species roster has 4,950 unordered pairs, 161,700 triples and 3,921,225 quartets before compatibility.

Separate form-expression graph from reproduction graph: C2 trait transfer is not fertile cross; a valid temporary composite does not establish reproductive compatibility. C3/C4 viable offspring still require documented mechanism, parent viability and actual lineage evidence. C5 recognition requires existing multigenerational criteria. Unknown CX remains unknown. Neither somatic morph nor class, skill, archive, equipment, memory or energy is automatically germline. An NPC can evolve through its own ecological pressure or earned knowledge, with individual motivation and documented lifetime history. Construct fabrication is not mating. Natural predators require evidence and ecological niches, not automatic hard counters copied from another fictional ecosystem. Research simulates bounded fictional scenarios (cold, pressure, radiation, heat, resource scarcity, predators, gravity, anomaly) only produces hypothetical adaptations, uncertainty and costs. It does not create real generations, grant abilities, or establish species by itself.

## 5. Psionic embodiment and identity protection
Physical integrity, mental strain, spiritual integrity, projection budget, and typed reserves are separate state fields of one living player; not independent lives. Chemical and vibration remain starting slime senses, later manual switching to validated magnetic, psychic and other modes. A psionic sense may detect only actual observed cues or authored game signal fields, with uncertainty; cannot read private messages, infer actual emotions, expose hidden builds or unconsented real player memories. NPC authored data may be discovered subject to story access and bounded fictional effects. Player communication links opt-in, granular permissions, revocable and locally bounded; relay actual observed signals, no forced mind control or input changes. Anonymous authored echoes are optional no identity copies. Telekinetic object movement respects mass, path, target permissions, stage and no worn-item removal. In PvP use match-owned props, ordinary bounded attacks and soft debuffs only; protected outcomes remain.

Prototype psionic caps: 100 typed reserves with shared cap, 100 cognitive strain, local network 1/2/3/4 consenting links by stage, 1–2 energy/s per active link; links use same control pool as authorized constructs where needed. At strain 75 no new link, at 100 release temporary effects and regain control; no involuntary input or personality alteration. Projection is a temporary secondary sensor/interaction with vulnerable existing body, not separate character or resurrection anchor. At terminal eligible NPC defeat, all projections and active forms end. Archives may preserve only allowed non-personal research under existing Evolution Vault rules; no recovery of defeated identity. Cosmic host concept is optional original living-host transformation, not reproduction of a franchise entity; qualifying compatibility, upkeep, counter and three-planet divine gate, no unbounded world reset.

## 6. Implementation contract
Use shared ability ID registry, ontology and references rather than hardcoded classes. Authoring queue: input guide → extract distinct functional capability requirements → normalize overlapping effects → determine NPC/player applicability → design source/variant and acquisition → link body and ecology → test counter and balance → code server handler → animation and UI → playable verification. Scope each concept even if deferred. Store IDs, template evidence, unlocked ranks, permission grants, class presets, current form and damage state, reserve ledger, body anatomy, world unlocks, history and schema version. Production must support authoritative atomic changes, replay protection, respec preview, same identity, collision, bounded network, persistent NPC ecology, multiplayer attribution, accessibility and all prior canon rules. Design record validation is not gameplay testing. First vertical slice remains unchanged.

## Specialized occupations and multigenerational bloodlines

[Population organization, reproduction and succession](NPC_OCCUPATIONS_BLOODLINES_AND_SUCCESSION.md) establishes 66 occupational roles, 15 caste concepts, species-specific reproductive leadership and independent lineages. Biological reinforcement requires mature, trained and available individuals. Existing genetic compatibility, identity, permanent defeat, PvP and progression rules take precedence. This is a design plus standalone prototype, not integrated world gameplay; the existing cohort simulator remains unchanged.

## Adaptive biomass and living anatomy expansion

[Adaptive biomass and living anatomy](ADAPTIVE_BIOMASS_AND_LIVING_ANATOMY.md) adds 68 individually proposed records across 17 branches and 1,675 preliminary planning slots. Current tracked proposals: 984 (500 core + 484 expansion records). Shared absorption, genetics, anatomy, resource and identity rules remain; all 50 world systems and 100 original base species concepts remain. This expansion is design only, not tested gameplay. The earlier dated overview/counts remain historical snapshots.


## Environmental energy and solar expansion

[Environmental energy and solar evolution](ENVIRONMENTAL_ENERGY_AND_SOLAR_EVOLUTION.md) adds 68 individually proposed records across 17 branches and 1,700 planning slots. Current tracked proposals: 1,052 (500 core + 552 expansion records across 194 branches in ten expansion packages, with 12,265 expansion planning slots). Previous dated counts are historical snapshots. All established 50 world systems and 100 original base species concepts remain. Shared power cycles, temporary form and NPC psychology modifiers, energy reserves, environmental and anatomical compatibility and fictional vitality overdrive apply to player and NPC evolution. Design only; no gameplay implementation or balancing tested.


## Velocity, form archive, spiritual, stellar and covenant expansion

[Combined evolution specification](VELOCITY_FORMS_SPIRITUAL_STELLAR_AND_COVENANT_EVOLUTION.md) adds 428 design records across 107 branches and 13,900 planning slots. Current tracked proposals: 1,480 (500 core + 980 expansion records across 301 branches in 15 packages, 26,165 expansion planning slots). Prior counts remain historical. All 50 world systems, 100 base species concepts and existing rules remain. Design only; no gameplay implementation or balance testing.


## Biological symbiosis and hive expansion

[Biological symbiosis and hive evolution](BIOLOGICAL_SYMBIOSIS_AND_HIVE_EVOLUTION.md) adds 100 defined proposals across 25 branches and 3,900 planning slots. Current tracked proposals: 1,580 (500 core + 1,080 expansion records across 326 branches in 16 packages, 30,065 expansion planning slots). Prior counts are historical snapshots. Independent biological partners, voluntary links, bounded NPC parasitism, resource conservation, host support, hereditary traits, autonomous hives and living infrastructure share the established 50 world systems and 100 original base species concepts. Existing gates, protected PvP and identity/defeat rules remain. Design only; no gameplay implementation or balancing tested.


## Stress adaptation and titan evolution expansion

[Stress adaptation and titan evolution](STRESS_ADAPTATION_AND_TITAN_EVOLUTION.md) adds 104 individually defined proposals across 26 branches and 4,350 preliminary planning slots. Current tracked proposals: 1,684 (500 core + 1,184 expansion records across 352 branches in 17 packages, 34,415 expansion planning slots). Prior counts remain historical snapshots. Shared affect empowerment, fictional gamma metabolism, adaptive stress, body mass conservation, consciousness aspects, local persistent physical damage and conditional anchored recovery integrate existing rules. All 50 world systems and 100 original base species concepts remain. Design only, not implemented or gameplay-tested.


## Cosmic matter, ocular evolution and consciousness integrity expansion

[Combined evolution specification](COSMIC_MATTER_OCULAR_AND_CONSCIOUSNESS_EVOLUTION.md) adds 428 defined ability proposals across 107 branches and 23,950 preliminary planning slots. Current tracked proposals: 2,112 (500 core + 1,612 expansions, 459 branches across 21 packages, 58,365 expansion planning slots). Prior counts remain historical. Cosmic metabolism, matter conversion, travel, autonomous heralds, planetary restoration, independent ocular organs, sensory verification, observation learning, external manifestations, nonlethal containment, bounded NPC influence, identity protection, liberation, burst movement, spatial exchange, gravity containment, elemental shaping, foreign power, multi-reservoir accounting and dimensional colonies reuse existing shared rules. All 50 foundational world systems and 100 original base species concepts remain. Design only, not implemented or gameplay-tested.
