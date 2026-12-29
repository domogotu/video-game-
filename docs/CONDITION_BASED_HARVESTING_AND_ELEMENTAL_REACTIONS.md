# Condition-based harvesting, consumption and elemental material reactions

Status: owner-directed gameplay requirement, design only, 2026-12-29. Original Lethal Absorption mechanics, not a reproduction of reference games. The owner specified that defeated organisms can be consumed for experience, genetic material and resources, that badly damaged or burned bodies yield less usable material, and that the actual interaction of powers with the victim's anatomy must determine the recovered materials (e.g. repeated fire against an ice organism melts its valuable ice structures). Numeric examples and the detailed balancing model below are proposals; not engine-tested. No new canonical abilities or slots counted.

## 1. Core rule: combat changes what is harvestable
Every creature, construct, resource deposit and harvestable object has a finite material inventory by component and region. Damage events update those actual components as combat happens, not just a global HP score. Defeat does not reset integrity or create a pristine loot table. A localized disabling hit can leave the rest of a body usable; widespread destruction reduces recoverable structures without requiring graphic visuals. A low-health body may be relatively intact or badly degraded; health, material integrity and genetic validity are separate.

A defeated eligible target remains an actual world resource until harvested, consumed, decomposed, reclaimed, transformed or otherwise resolved. Consumption transfers only permitted, remaining compatible fractions; processing can retain/reject/convert them according to learned functions. Interruption preserves the already processed ledger and outstanding source; no duplication by repeated harvest, shared inventory or another consumer. Recoverable material is not necessarily usable, valuable or genetically viable.

## 2. Per-component material model
Keep stable source ID and encounter ID, component ID and region, material class, mass or equivalent finite units, phase (solid/fluid/gas/energy/nonphysical where appropriate), integrity, damage type and accumulated exposure, contamination/corruption, freshness, genetic pattern completeness, organ function viability, accessibility and ownership/eligibility. Track temperature, moisture, structural stresses, energy charge, magical/spiritual anchor and other relevant properties only when supported by type. Material provenance persists through fragments, liquids, vapor, residue, recipes and storage.

Resolve each hit: identify actual delivered effects and region -> apply compatibility, active defenses and resistance -> apply damage, absorption, phase transitions, dispersion, chemical or fictional supernatural changes to affected components -> record results and update viability -> update combat/defeat state. Lingering effects resolve through simulated time, including after defeat. Add environment, other NPCs, restorative effects and time. Quantities transferred into other reservoirs or dispersed are no longer available in the original source. Do not double-count a sample's mass as biomass plus genetic resources: genetic knowledge is an information record; physical samples remain allocated once. Energy and matter conversion follow existing conversion limits and losses.

## 3. Ability-factor matrix
| Ability effect | Material-dependent result |
|---|---|
| Thermal/fire | May burn, char, dry, melt, vaporize or transform compatible material; determine actual temperature and tolerance, not a universal fire penalty. |
| Ice/cold | Can preserve some compatible samples, freeze liquids, embrittle susceptible materials or impair delicate organs; freezing is not universal preservation. |
| Lightning/electrical | May alter charge, disrupt a conductive or sensitive organ, or damage tissue; a conductive or energy-consuming creature may absorb some charge. |
| Water | May dissolve, dilute, wash away, hydrate or stabilize compatible components; dissolved resources are recoverable only with a valid collection method. |
| Acid/corrosive | Degrades susceptible materials; resistant minerals or captured reaction products might remain; unknown compatibility must be tested. |
| Kinetic/physical | Compression, fracture, deformation and dislodging depend on impact delivery, load path, hardness, armor and underlying tissue; fragments may be usable even though intact organs are lost. |
| Cutting/piercing | Affects actual struck regions and traversed structures; localized integrity loss need not penalize unaffected regions. |
| Explosive/shockwave | Broad deformation, fragmentation, dispersion, heat and secondary terrain impacts where supported; repeated hits follow actual components. |
| Gravity | May compact, distort or displace vulnerable components; material is not automatically destroyed by displacement. |
| Molecular/matter transmutation | Replaces supported material types with actual outputs under conversion budget; original genetic/structural pattern may be lost. |
| Absorption/energy drain | Removes eligible mass or reserves into a real receiving reservoir; later harvest cannot recover already transferred quantities. |
| Spiritual/astral/magical | Affects compatible nonphysical anchor, essence or magical pattern; physical tissue remains intact unless effect specifically crosses layers. |
| Psychic/illusion | May affect mental state or consciousness without physical material degradation; no automatic copying of memories or identity. |
| Radiation/plasma/solar | Determine compatible band, heat, charge, tissue integrity, contamination and exposure; radiation absorption organ may store or convert part of input. |
| Regeneration/healing | Can restore supported components while a viable organism or legitimate repair mechanism exists, using actual resources; no free resurrection or free source refill. |
| Hybrid imbuement | Resolve all currently active compatible constituent effects from the existing three-attack transition or unlocked alternative; use actual contributing proportions, interactions and order instead of just the last cast label. |
| Temporal/spatial | Changes exposure duration, accessibility, anchoring, or location only as supported; does not inherently improve or erase material integrity. |

Creature resistance affects damage and resulting harvest condition. E.g., heat-consuming creature may retain material or increase its bounded internal reserve when genuinely compatible; the same ability may melt an ice creature. A living alloy might melt, crack, or remain stable depending on its known material. Energy beings and spiritual entities may leave only compatible essence/reservoirs, not flesh. Preserve source-specific limitations, no blanket immunities.

## 4. Ice creature example (illustrative game units)
A fictional ice creature has 100 units: 60 structural cryomaterial, 25 core-bearing material, 15 other tissue. Same creature, different encounter outcome:
| Scenario | Intact usable cryomaterial | Damaged cryomaterial fragments | Meltwater | Dispersed | Cryomaterial total |
|---|---:|---:|---:|---:|---:|
| Minimal structural damage | 54 | 6 | 0 | 0 | 60 |
| Repeated effective fire | 9 | 6 | 35 | 10 | 60 |
| Broad physical shattering | 15 | 40 | 0 | 5 | 60 |

The physical ledger balances 60 units in all cases; meltwater is now a different state and cannot be counted again as intact ice, and dispersed material is not collected unless a valid system locates and recovers it. The separate 25-unit core and 15-unit tissue require their own damage and preservation resolution, not a blanket percentage. If that core remains viable, it may yield a compatible genetic/energy opportunity; if destroyed, no complete cryogenic organ or ability can be acquired from it. Refreezing water does not reconstruct biological microstructure or recover missing genetic information. Advanced reconstruction requires actual surviving pattern/information, viable input, knowledge, resources and compatibility.

## 5. Harvest outputs and XP
A completed legal consumption yields distinct outcomes where applicable:
- Encounter XP: record encounter/participation once under existing progression rules. A consumption event can award unclaimed eligible encounter experience, not duplicate defeat rewards.
- Harvest XP/mastery: award separate applied gathering, consumption, analysis or processing experience based on actual finite resources processed, quality, complexity, novelty and mastery; use no repeat reward for already exhausted material. Exact caps, scaling and party split pending.
- Physical resources: genetic sample material, biomass, food, crafting stock, armor material, organs, fluids, minerals, corrupted fragments, residue and compatible other material. Track mass conservation and reserve capacity.
- Information: verified genetic fragments, anatomical patterns and analyzed capability evidence. High-quality samples provide more usable data; corrupted fragments may be incomplete or misleading and require verification. No free knowledge of destroyed structures. No automatic power acquisition, unrelated-XP prerequisite substitution, forced identity transfer or copied skill mastery.
- Energy: only measured compatible residual charge or recovered energy; avoid counting the same reserve and mass twice.
- Equipment: independent permission and material state; no automatic transfer of protected player equipment.

Quality affects actual recoverable value and harvest experience, not automatic overall combat XP or universal genetic progression. No single global body-quality multiplier replaces regional/material-specific results. Higher-tier opponent does not guarantee complete sample if relevant components destroyed; lower-tier encounter may yield useful intact anatomy. A source can be valuable for ash, fragments or water even if original organs are ruined.

## 6. Player and NPC interaction
R1 remains context grab/physical interaction outside R2 selection. Inspect via existing L2 noncombat focus and available native senses; show observed condition, estimated recoverable fractions, uncertain/unseen components and warnings. No magical all-knowing inspection. After valid defeat, context consumption/harvest is available if organism has compatible feeding, gathering or absorption system. Exact tap/hold input and animation are proposed for UI review; no remap of existing controls. Species without absorption can manually collect/transport/process compatible materials, not automatically acquire genes. Offer choice full consume vs selective harvest vs preserve vs leave (when available). Primitive organisms can perform native compatible feeding without mandatory skill-point purchase; specialist salvage/sorting/reconstruction require legitimate progression. No graphic depiction required.

NPCs independently weigh threats, desired materials, food needs, territory, ally claims, knowledge, available abilities and recovery costs, choosing among their actual capabilities for hunting, retrieval, protection, trade, preservation or abandonment. No automatic knowledge of a target's exact anatomy. Scavengers, decomposers and colony gatherers compete for real remaining resources; ecology persists. Rivalries remember actual encounters, not fabricated knowledge. Environmental fires, storms, decay and other organisms continue changing the source.

Protected PvP remains authoritative: owner-requested defeated-player harvesting is represented by authorized non-destructive encounter salvage/reward or explicitly permitted match resource samples, not consuming the persistent player identity, actual protected inventory, unique genetics/private data, or imposing permanent loss. No forced consumption of a living/defeated player body that bypasses existing recovery protections. NPC bodies are eligible only when defeated under existing rules, not merely incapacitated or sentient negotiation targets still protected by those rules; regeneration or soul continuity follows existing compatibility and anchors, not automatic resurrection. Player reward permissions, competitive resource budget, death/recovery lifecycle and eligibility need explicit balance implementation; no new PvP rule assumed.

## 7. Integration and validation
Link to Survival & Metabolism (gathering, harvesting, preservation and consumption), Anatomy & Physical Development (material state, organ integrity), Absorption/Research (genetic acquisition and synthesis), Combat/Defense (damage, regions and counters), Elemental/Energy (compatibility and actual damage), Genetics/Forms, perception, ecology, NPC autonomy, Nemesis, and resource conservation. Existing BM-CON-001 Nutrient Sieve, BM-CON-002 Tissue Yield Sort and remaining consumption records process available eligible fractions; no new duplicate skill IDs or forced new rank gates. Apply this shared rule to future ability dossiers and review prior ones for affected material outcomes.

Acceptance cases: verify a preserved versus ruined source gives different outputs; ice/fire changes phase and availability; fire-resistant target behaves differently; localized damage only modifies affected regions; cold preservation and brittle damage coexist; transmuted material is new output, not duplicate original; physical and spiritual damage affect the correct layer; imbuement resolves actual constituent effects; reharvest/cancel/party/concurrency cannot duplicate stock or XP; protected PvP cannot lose protected inventory or identity; NPCs receive same material outputs and gates; decomposition changes condition in persistent simulation. Test all with actual engine later. No changes to canonical ability count, 2,112 proposals, 58,365 expansion slots or mastery counts.


## Conservation collectors

[Genetic Custodian and Species Recovery](GENETIC_CUSTODIAN_AND_SPECIES_RECOVERY.md) adds a dedicated NPC conservation role that competes for lawful remaining sample material and proactively preserves rare lineages. Damage and phase changes determine actual sample viability; no duplicate stock after consumption. Earlier maintained archives may provide recovery paths even when a later battle destroys all local material. Preserve protected player assets and terminal individual identity.


## Galactic robotic ecological backbone — owner clarification

[Galactic robotic ecological backbone](GALACTIC_ROBOTIC_ECOLOGICAL_BACKBONE.md) establishes a dedicated galaxy-wide robot species as a last-resort ecological safety net when native NPCs and restoration processes are absent or unable to recover. Its sole mission is habitat/world reconstruction, plant-life restoration and sustainable ecological population recovery, not recreation of individual NPCs or civilizations. Ordinary genetic custodians, NPC bloodline preservation, and local restoration guilds remain independent and unchanged; the robotic system supplements rather than replaces them. Robots prioritize plants, soil, water and ecological foundations, use actual archived resources and viable technology, and do not erase encounter history or guarantee instant respawns. Final species name, deployment density and balancing remain open. Design only; no additional canonical records or slots counted.
