# Lethal Absorption — Lodestone Weave

**Status: proposed design with standalone field-budget prototype; no playable implementation or balance claim.** The supplied magnetic character reference motivates field control, mineral metabolism and technological symbiosis. This original branch does not reproduce that character, costume, specific abilities, storyline or signature imagery. Values are fictional gameplay parameters, not real electromagnetic, metallurgy, biological or cyber-physical models.

## 1. Catalogue
[80 individual ability records](../data/electromagnetic/catalogue.json) across 20 branches. Target 1,085 preliminary slots (1,005 remaining before deduplication); preserve 500 necromancy and 112 energy/assimilation proposals, now 692 individually defined records across these batches (not the entire game's total).
| Branch | Defined | Planned |
|---|---:|---:|
| Magnetic field generation | 4 | 60 |
| Metal manipulation | 4 | 70 |
| Electromagnetic perception | 4 | 50 |
| Magnetic attraction and repulsion | 4 | 50 |
| Electrical manipulation | 4 | 60 |
| Electromagnetic projection | 4 | 55 |
| Magnetic flight | 4 | 45 |
| Force-field generation | 4 | 55 |
| Mineral absorption | 4 | 50 |
| Metallic biological evolution | 4 | 60 |
| Alloy synthesis | 4 | 50 |
| Mechanical manipulation | 4 | 55 |
| Robotics and automation | 4 | 60 |
| Electromagnetic shielding | 4 | 45 |
| Energy conversion | 4 | 50 |
| Molecular precision | 4 | 55 |
| Planetary magnetic control | 4 | 45 |
| Electromagnetic spectrum control | 4 | 60 |
| Environmental engineering | 4 | 50 |
| Electromagnetic sovereignty | 4 | 60 |
| Total | 80 | 1085 |

Other guides used inconsistent aggregate totals; adding 1,085 to the latest 8,075 yields 9,160 gross proposed slots, NOT unique abilities. Earlier reconciled targets replace Cyclops 810 with 805, Gambit 935 with 925, and Vecna 230 with 500, giving 9,415 gross slots if those adjustments are adopted; not a commitment to produce duplicates. Use canonical source/effect/delivery/target/modifier keys and reuse existing energy conversions, field guards, formations, regeneration, command, research, equipment and hybridization handlers.

## 2. Progression
Normal character 1–1050; ability ranks 1–20 remain separate. Starting slime remains mostly blind with chemical and vibration senses; minor mineral processing can be learned through normal biology, not free magnetic powers.
| Character level | Candidate milestone | Requirements |
|---|---|---|
| 1–25 | Mineral-sensitive cell | Survival, observed nutrient/mineral evidence |
| 26–100 | Trace receptor | Trial proving mineral detection and limited responsive object interaction |
| 101–200 | Ferro tissue | Compatible soma and digestion, measured mass and mobility drawback |
| 201–350 | Field artisan | Finite energy channel, controlled shaping/assembly and stability trials |
| 351–500 | Living lattice | Tested mixed modules, stage-appropriate field control |
| 501–650 | Habitat steward | Planetary apex trial, explicit site permissions, resource and repair accounting |
| 651–800 | Magnetic navigator | Biological atmospheric and vacuum adaptation preparation |
| 801–950 | Cosmic lattice | Existing Living Ship and planet completion prerequisites, exotic material trials |
| 951–1050 | Lodestone sovereign | Verified three distinct planet conquests, cosmic trial and rank requirements |

Level alone never grants nodes. Every node's source, anatomy, prerequisite, compatible stock and training proof must be verified. Prior branch node at rank 5 (where present), research and compatibility decide unlock. At rank 10 select one efficiency/recovery/range sidegrade up to 10%, within hard caps; ranks 15 and 20 require counter-response and varied mastery trials. Earlier mastery is not inherited or stolen. NG+ story unlock and irreversible eligible NPC permanent defeat remain unchanged.

## 3. Material registry — invented game materials
| ID | Material | Response 0–100 | Strength 0–100 | Host fit | Drawback |
|---|---|---:|---:|---|---|
| EM-M01 | Lodestone grit | 80 | 35 | digestive mineral channel | abrasive strain |
| EM-M02 | Reed ceramic | 10 | 60 | flexible tissue interface | low magnetic response |
| EM-M03 | Veinplate | 75 | 80 | supported skeleton | increased mass |
| EM-M04 | Coil bloom | 60 | 45 | conductive receptor | thermal strain |
| EM-M05 | Hush lattice | 20 | 55 | sensory focus | fragile signals |
| EM-M06 | Flex mesh | 65 | 60 | movable joint | low rigid strength |
| EM-M07 | Tide gel alloy | 45 | 45 | aquatic membrane | drying weakness |
| EM-M08 | Regrowth weave | 60 | 70 | living repair tissue | nutrient upkeep |
| EM-M09 | Verge composite | 85 | 85 | cosmic-compatible socket | anchor dependency |
| EM-M10 | Crown tessera | 90 | 90 | qualified transcendent form | high upkeep |

All properties are fictional, not material science specifications. Align IDs with existing material ontology before implementation; shared names do not automatically imply identical item IDs. Metal control cannot manipulate every mineral, all organic tissue, blood, implanted anatomy, or electronics. No internal-organ control, real electromagnetic device disruption, private data access, or remote machine takeover. An artificial component remains owned and permission-controlled, even if embedded in an organism.

## 4. Field budget and prototype
Field acts on explicitly responsive, tagged, loose or authorized fixture targets in the same loaded zone, with validated clear path and no living body or equipped item. Each target has unique identity, mass in arbitrary gameplay units, response, distance, authorization, anchor state and position. A target cannot be counted twice or lifted through a solid world boundary. Prototype budgets for tiers 1–8: mass 4/8/12/18/24/32/40/50 units, 1/2/2/3/3/4/4/5 object slots, range 3/4/6/8/10/12/14/16m. Same shared command capacity as summons where applicable. Minimum responsiveness 30/100, range and load must meet both node limits and tier budgets. Field quote costs 3 + sum ceil(mass*100/response/4) + ceil(maxDistance/3), plus 2/second while maintained; this is pure game arithmetic. Catalogue active costs are baseline minimum; production pays max(baseline, quote) plus sustain, never refunds beyond actual debit. A quote is not a successful movement or server permission; reject invalid paths, protected sites, duplicates, anchored items, inadequate energy and incompatible targets before debit. PvP can use explicit match-owned props only, never another player's equipment or implant, and no indirect attribution bypass.

[Standalone prototype](../simulation/magnetic_field.py) evaluates a local field quote against the stated synthetic budget; it does not move objects, implement real physics, deduct resources, or create multiplayer state. [Tests](../tests/test_magnetic_field.py) check validation, cost, capacity, range, permissions and duplicates. The production handler must apply authoritative atomic debit + state update, revalidate before resolution and release on interruption with no duplicate refund. Anchors cannot carry a player between planets; biological Living Ship and progression remain mandatory.

## 5. Magnetic sensory interface
Chemical, vibration, visual, thermal, magnetic, spiritual and other senses are separately unlockable manual layers, not automatic full vision. Receptor signal yields bearing → approximate distance → material confidence → field gradient → verified navigation. Show detected traces using accessible contrast, pattern and audio cues; not an omniscient minimap. Interference, response, range, occlusion and shielding reduce confidence; unknown signals stay unknown. Magnetic vision cannot identify concealed players, read messages, reveal private equipment or bypass fog of war. A sensor can compare conflicting chemical and vibration cues; verified combined evidence improves confidence, never creates new information. Switching senses costs a brief setup window and cognitive bandwidth. Include uncertainty and counter feedback.

## 6. Biological, metallic and technological progression
Mineral digestion consumes existing stock → absorb compatible nutrient → somatic reinforcement → conductive/field organ → reinforced mobile joint → repairable living lattice → optional artificial module/socket → approved control interface → local automaton → distributed team signal network. Mass stays conserved; gains require actual feed, repair stock and energy; heavier frames affect speed, stamina, buoyancy and flexibility. A living alloy heals only while character is alive and has feed; repair does not recreate absent exotic material. Distinguish tissue regeneration, fixture repair and replacement of fabricated chassis. Mechanical implants and equipment have independent ID, ownership, power, integrity, socket, recipe, calibration, maintenance and removal options. No involuntary installation, full identity transfer, or resurrection. A previously lost capability can be researched and replaced, not automatically regained from a copied appearance.

Automata use shared construct registry: unique ID, blueprint, owner/authorized NPC agreement, composition and stock ledger, slot and energy cost, durability, role, control range, current order, actual observed cues, repair state, experience, upgrade history, command permissions and autonomy policy. Fabricated automata are not organisms by default and cannot breed or manufacture free units. Living biomechanical lineages require independent biological species dossier. Reserve blueprints are records, not free live machines. One command pool shared with existing necromancy summons and energy formations; PvP max 3 slots and 2 units under stricter relevant cap, aggregate construct output <=0.45B/s. No offline combat farming or unlimited remote armies. Independent sapient NPCs have agency and can withdraw agreements. Local orders require valid perception, path, permissions and stock. Command network can jam or lose relay. Repair/patrol roles prioritize authorized works and ecological recovery.

## 7. Original species hypotheses (not assigned to Veyra)
| Candidate lineage | Heritable module hypothesis | Niche / consequence |
|---|---|---|
| Gritweft Amoeba | mineral-digesting membrane | mineral-rich wet pockets; abrasions |
| Seam Burrower | segmented field receptors | subterranean survey; slow in open terrain |
| Veinplate Skitter | articulated mineral shell | rocky woodlands; increased mass |
| Axle Grazer | reinforced tendon supports | uplands; high nutrition cost |
| Tide Compass Ray | aquatic field orientation | deep water; dehydration risk |
| Lattice Spinner | mineral-reinforced filament | crystal caverns; feed deficit |
| Pulsebell Drifter | distributed signal tissue | conductive aquatic habitats; interference |
| Crestcoil Glider | anchor-linked field movement | cliffs; anchor dependency |
| Mosaic Forager | repairable living lattice | mineral deposits; slow growth |
| Relay Moss Colony | symbiotic interface | settlement edges; nutrient dependence |
| Deep Compass Colossus | local field stabilization | deep anomaly habitat; massive upkeep |
| Verge Tessera Entity | exotic field receptor | gated cosmic niche; rare substrate |

All are hypothetical until dossiers, geography, ecology and compatibility validated; existing Veyra seed data untouched. Ordinary C0–C5/CX compatibility, maturity, viability, fertility, phenotype expression, carrying capacity and multi-generation lineage recognition govern reproduction. Genetic transfer C2 can produce a symbiont or graft without fertile offspring. Examples: Gritweft Amoeba + compatible regenerative lineage might express living repairable mineral tissue only after proven transfer and tradeoffs; Tide Compass Ray + aquatic partner starts CX and may fail; Lattice Spinner + material-weaving lineage might support infused filament after compatible organ and expression trial. Artificial sockets, recipes, charge, lease, mastery, equipment and command authority are not genes. No automatic new species, forced breeding or guaranteed hybrid power.

## 8. Ecosystem and settlement engineering
Mineral foragers redistribute existing matter; collectors may deplete deposits; recycling yields bounded stock and waste; repair crews consume materials and work orders; field navigators support observed migration; habitat instruments may help fictional local field stabilization. Track carrying capacity, resource pressure, food chain effects, thermal waste, habitat ownership, protected zones and consent. Region/planet effects are managed restoration projects with NPC agency, site budgets, anchored effects and fail-safe shutdown, not one-click planet alteration. Existing five-minute investigation/cleanup and normal 20-minute repairable recovery windows apply with existing complete-destruction and story-continuity exceptions. Large fields do not override governance, territory ownership, travel locks or environmental simulation. No permanent PvP asset or infrastructure loss.

## 9. Cross-package links
- EM-MIN-002 + MI-MAT-002: refined compatible material to approved workshop component (conserve stock).
- EM-BIO-003 + MI-INF-001: living socket receives temporary allowed infusion, not automatic hereditary effect.
- EM-SNS-002 + AS-BIO-001: observed evidence for mineral module hypothesis, not automatic integration.
- EM-FLD-003 + PL-GDE-001: linked local control of compatible fictional formations; shared slots and costs.
- EM-ROB-002 + ND-CMD-013: repair automaton with relay and command cap, no new unlimited army.
- EM-GRD-003 + ND-IMM-002: living character guard and repair; no revival.
- EM-FLY-003 + MI-ACR-003: tested local motion sidegrade, no protected region/planet skip.
- EM-PLAN-004 + ND-REAL-040: after three planets, authorized local restoration event; no global law rewrite.
These are research candidates, not counted additional abilities. Distinguish field motion from kinetic direct projection, external material infusion, autonomous formations, elemental thermal manipulation, borrowed effects and spiritual summons. Existing canonical systems and limits override proposals.

## 10. Acceptance gates
Validate counts, unique IDs/names across expansion catalogues, acyclic prerequisites, stage gates, nonnegative costs, capacity, counter, genetic treatment, command costs and clear status. Prototype test pure quote budget. Later: authoritative reservation/rollback and replay protection, typed energy ledger persistence, collision physics, sensor switching/rendering and accessibility, recipe provenance, construct simulation, ecology, mating compatibility, adversarial PvP, field counters and balance. No gameplay claim from a quote model or dataset. Frozen initial vertical slice remains unchanged.
