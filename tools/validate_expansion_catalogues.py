"""Validate design records, not gameplay."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data"
EXPECTED = {"infusion": (60, 925), "assimilation": (20, 960),
            "plasmoid": (20, 930), "nocturnal": (12, 490), "electromagnetic": (80, 1085), "genome": (80, 1380), "psionic": (48, 1540), "emotional": (96, 1580), "biomass": (68, 1675), "solar": (68, 1700), "velocity": (80, 2050), "forms": (80, 3200), "spiritual": (92, 2950), "stellar": (80, 2400), "covenant": (96, 3300), "symbiosis": (100, 3900), "gamma": (104, 4350), "cosmic": (104, 5650), "ocular": (108, 5700), "mind": (108, 6000), "spatial-elemental": (108, 6600)}

def validate():
    ids, names = set(), set()
    total = 0
    for folder, (count, planned) in EXPECTED.items():
        d = json.loads((ROOT / folder / "catalogue.json").read_text())
        assert d["status"] == "PROPOSED_NOT_IMPLEMENTED"
        assert d["definedRecords"] == len(d["abilities"]) == count
        assert d["plannedSlots"] == sum(b["planned"] for b in d["branches"]) == planned
        assert sum(b["defined"] for b in d["branches"]) == count
        branches = {b["id"]: b for b in d["branches"]}
        items = {a["id"]: a for a in d["abilities"]}
        for b in branches.values():
            assert sum(a["branch"] == b["id"] for a in items.values()) == b["defined"]
        for a in d["abilities"]:
            assert a["id"] not in ids and a["name"] not in names
            ids.add(a["id"]); names.add(a["name"])
            assert a["effect"] and a["counter"] and a["acquisition"] and a["anatomy"]
            for k in ("energyCost", "rangeMetres", "durationSeconds", "cooldownSeconds"):
                assert a[k] >= 0
            assert 26 <= a["minimumCharacterLevel"] <= 1050
            if a["requiredPlanets"]:
                assert a["requiredPlanets"] == 3 and a["minimumCharacterLevel"] >= 951 and a["requiresLivingShip"]
            p = a.get("prerequisite")
            seen = {a["id"]}
            while p:
                assert p in items and p not in seen
                assert items[p]["minimumCharacterLevel"] <= a["minimumCharacterLevel"]
                seen.add(p); p = items[p].get("prerequisite")
        total += count
    assert total == len(ids) == len(names) == 1612
    print("Validated 1612 proposed records across 459 branches and twenty-one packages; 58365 planned slots.")
if __name__ == "__main__":
    validate()
