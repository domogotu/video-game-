# Universal sensory vision and context controls

Status: OWNER-APPROVED DESIGN REQUIREMENTS (2026-12-29); playable rendering, controller implementation and engine integration are not yet implemented or verified. Energy perception visual design remains open. All earlier compatible rules remain; these requirements refine the camera, perception, input and physical-interaction specifications.

## Universal perception law

Perception is the organism's actual information channel, not an optical image with a decorative filter. A player-controlled organism and an autonomous NPC receive equivalent evidence from equipped, functioning sensory structures. A sense requires legitimate acquisition, biological/supernatural compatibility, range, resolution, signal path, available energy, attention and mastery. The selected mode does not alter world geometry, hitboxes, physics, movement abilities, or other entities' knowledge. No global enemy outlines, perfect live target markers, through-wall optical sight, hidden-object labels or inspection bypass. Player interface reveals only verified evidence available to that organism. Existing protected PvP, consent, identity, progression and NPC autonomy requirements remain.

### Locked presentation and gameplay
| Mode | Presentation | Information withheld and counters |
|---|---|---|
| Optical | Ordinary image-forming vision, species-specific colors, field of view and acuity; depends on actual eyes or equivalent optical receptors. | Darkness, opacity, camouflage and impaired anatomy reduce sight. No default optical sight for primitive slime. |
| Thermal | Heat-based false-color field and resolvable heat signatures. | No ordinary texture/detail or exact identification unless another valid sense provides it. Thermal insulation, background temperature, range and occlusion reduce detectability. |
| Chemical | Abstract scent/nutrient/chemical trails and concentration gradients only; render trails, not a source creature's body, silhouette, nameplate or current exact coordinates. Only separately eligible contact/terrain cues may support navigation without optical imagery. | Wind, currents, dilution, age, masking, decoys and interference; a trail may outlive or mislead about its origin. |
| Vibration | Echo pulses, wavefronts, frequency/intensity cues and direction of transmitted movement; footsteps, heartbeats, breathing and movement are distinguishable only when the sensor can resolve them. Accessible visual/vibration/audio representations of the same evidence. | No optically rendered creature. Range, amplitude, frequency, propagation medium, soft terrain, noise, distance and barriers determine detection. Heartbeats and breathing require sufficiently sensitive, compatible channels; not automatically detectable from far away. |
| Electrical | Spatially distributed electrical signal arcs, field contours and compatible bioelectric or machine signatures, not a normal optical picture. Preserve the approved electrical visual direction. | Signal strength, medium, insulation, distance, interference and sensory precision limit what can be inferred. No universal circuit or internal anatomical reveal; detail must be earned. |
| Spiritual | Luminous spectral manifestations and compatible spiritual signatures/anchors; preserve the approved spiritual visual direction. | Ordinary bodies without a sensed spiritual signature are not automatically visible. Concealment, anchor range and supernatural resistance matter. |
| Energy | Separate energy types, intensity, flow, reservoir and emission cues where detectable. | Visual style requires a dedicated design review; no automatic omniscient energy image or final color palette. |
| Spatial | Elevated overhead/oblique tactical camera, centered on organism, with continuous movement and combat. A spatially sensed map of nearby traversable geometry, distances, elevations, boundaries, anchors and disturbances, not omniscient conventional graphics. Camera may smoothly move between character-level first/third person and overhead view, subject to supported camera modes and accessibility settings. | Show only geometry legitimately sensed or remembered; unknown areas masked, uncertain contacts marked as such. Walls, roofs, floors, hidden entities and other levels are not automatically revealed. No free camera scouting, teleport unlock, altered collision, map omniscience or remote information access. |

Chemical and vibration are the original primitive slime's default views. No thermal or optical scene is displayed before their actual acquisition. The mode's limited presentation is a meaningful survival mechanic, not an optional color filter. HUD/accessibility cues must be information-equivalent, not grant a hidden secondary sense; use accessible shape, pattern, sound and haptics as alternatives. Advanced simultaneous perception is acquired separately and merges only legitimate evidence. Include sound independent of vibration where supported by appropriate anatomy.

## Spatial camera requirements

- Spatial perception changes how the player understands and navigates the environment: an original elevated top-down/oblique presentation, not an exact copy of another game's interface.
- Preserve the same character, location, world time, movement input, collision, attack resolution, ability cooldowns, resources, AI and interactions while switching cameras. Camera orientation may be adjustable, with remappable controls and camera-relative movement clearly maintained.
- Show current occupied floor, nearby detected geometry, distance and direction cues; other heights/floors only if separately sensed, with clear layering. Unknown space remains visibly unknown.
- No pause or forced camera switch during an action unless accessibility settings request it; exiting returns to prior view and orientation safely. Include comfort options and prevent accidental selection.
- Spatial view is not teleportation, gravity control, or dimensional travel; those are independent acquired powers.
- First-person support is subject to existing engine and anatomy requirements; third-person remains the default for compatible optical forms.

## Context-sensitive inputs (PlayStation baseline)

| Control | Normal exploration and traversal | Active combat | R2 held |
|---|---|---|---|
| Square | Regular attack or compatible contextual action | Regular imbued attack | Assigned quick-cast ability |
| Triangle | Heavy action/attack | Heavy imbued attack | Assigned quick-cast ability |
| Circle | Dodge; contextual drop or dive | Dodge | Assigned quick-cast ability |
| X | Jump, airborne double/additional jump, hold for compatible flight, contextual climbing/vaulting | Jump and compatible aerial traversal | Assigned quick-cast ability |
| L2 | Environmental focus/inspect; while climbing stabilize grip | Block; directional left-stick evade/roll; circle dodge still independent | Defensive action must remain predictable; exact concurrent trigger arbitration requires testing |
| R1 | **Grab** (dedicated physical interaction) | **Grab** (compatible physical grab/grapple) | Cycle next ability wheel, never grab |
| L1 | Reserved/contextual action (not finalized) | Reserved/contextual action (not finalized) | Cycle previous wheel |
| R3 | Tap sensory mode toggle; hold sensory selection wheel, select with right stick, release to activate | Target lock/unlock; deliberate hold sensory access remains available with disambiguation | Cast highlighted ability |
| Left stick | Movement, directional climbing/swimming/flight | Movement and L2 directional evasion | Maintain movement |
| Right stick | Camera; directional highlight while sensory selection is held | Camera | Radial ability highlight |
| Directional pad | Contextual shortcuts, exact bindings pending | Contextual shortcuts, exact bindings pending | Switch ability categories |

R2 release equips the highlighted ability and closes wheel; face-button quick-casts are distinct from the normal Square/Triangle/Circle/X actions. Dedicated R1 grab is an owner-approved baseline; its detailed tap/hold/release behavior below is a proposed sub-binding. Avoid input ambiguity: while R2 is active, its wheel bindings take precedence; don't silently trigger a grab, jump or dodge from a quick-cast. L2 focus never reveals information beyond valid perception. Combat context should be readable and deterministic, with explicit mode override/remapping and no hidden state change stealing an input. Exact simultaneous-trigger and tap/hold thresholds require usability testing. No forced auto-switch on combat detection that causes unwanted actions.

## R1 dedicated grab integration

- R1 targets the explicitly selected or closest eligible object, creature, ledge or physical anchor in reach, using valid perception and visible/readable contextual feedback.
- Candidate actions: grip, carry, lift, drag, hold, pull, push, reposition, restraint/grapple, specimen handling and release. Different anatomy may use hands, tendrils, jaws, suction, adhesion or other compatible grips; never assume humanoid anatomy.
- Proposed mapping: tap R1 acquire/toggle hold; tap again release; hold R1 maintain a deliberate grip when appropriate. Exact hold/toggle interaction and throw button require usability review. While carrying, moving remains possible where mass, leverage, strength and stamina allow; independent grips can be acquired via compatible anatomy. X can still jump/climb where feasible; Circle can cancel/release only if specifically mapped and telegraphed. Do not quietly discard held objects when opening the ability wheel.
- Grapple, throw, consumption, capture, possession and absorption remain different actions and prerequisites. Grabbing an organism does not automatically consume it. Respect established protected PvP, resistance, applicable consent, authority, property and identity rules. Existing physical world handling specification governs resource custody, reach, capacity, shape, anchors and persistence.
- Preserve original dynamic imbuement: last activated compatible power modifies ordinary attacks; a proposed three performed-attack transition (hit not required) blends residual old and new powers. Defensive or movement imbuements are independently acquired. Do not let grab itself advance the attack transition unless the actual action qualifies as an executed attack.

## Acceptance gates (not executed gameplay tests)
1. Verify every mode depicts the same scenario while correctly withholding unsupported information.
2. A chemical-only creature follows a trail without creature silhouettes or nameplates; stale trails and decoys remain distinguishable only by valid knowledge.
3. Vibration-only creature receives plausible directional/intensity events; a quiet airborne target is not automatically detected through the ground. A sensitive near field can resolve eligible heartbeat and breathing signals.
4. Thermal, electrical and spiritual channels have independent gating, interference and cues. Energy visual mockups require owner review.
5. Spatial mode enters overhead view, masks unknown space and unsensed entities, preserves current position, inputs, collision and time, and safely returns to prior view; no camera penetration reveals hidden targets.
6. Primitive slime cannot select unacquired optical, thermal, spiritual, electrical or spatial modes. NPC awareness uses equivalent evidence and never gains player-view camera omniscience.
7. R1 grabs only when R2 is inactive; while R2 is held it cycles wheels without dropping held objects. R3 routes sensory selection, target lock and highlighted cast correctly by input context.
8. Test traversal, mounted or enlarged anatomy, simultaneous triggers, accidental tap/hold, remapping, controller accessibility, persistence, protected PvP, target selection and usability. Full in-game verification remains outstanding.

This specification does not add individually counted abilities or unfilled planning slots; it defines shared gameplay and presentation for existing and future sensory, movement, combat and grabbing abilities.
