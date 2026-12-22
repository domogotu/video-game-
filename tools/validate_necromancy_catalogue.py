"""Validate the proposed necromancy catalogue; not a gameplay test."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data" / "necromancy"

def validate():
    index = json.loads((ROOT / "index.json").read_text())
    assert index["total"] == 500
    assert len(index["branches"]) == 15
    records = {}
    names = set()
    for b in index["branches"]:
        d = json.loads((ROOT / b["path"]).read_text())
        assert d["branch"] == b["id"]
        assert d["status"] == "PROPOSED_NOT_IMPLEMENTED"
        assert len(d["abilities"]) == d["count"] == b["count"]
        assert d["defaults"]["anatomy"] and d["defaults"]["source"]
        for a in d["abilities"]:
            assert a["id"] not in records and a["name"] not in names
            assert a["kind"] in index["kindDefaults"]
            assert a["effect"] and a["counter"] and a["acquisitionTrial"]
            assert 26 <= a["minimumCharacterLevel"] <= 1050
            assert a["requiredPlanets"] in (0, 3)
            if a["requiredPlanets"]:
                assert a["minimumCharacterLevel"] >= 951
                assert a["requiresLivingShip"]
            for k in ("energyCost", "materialCostUnits", "rangeMetres",
                      "startupSeconds", "durationSeconds", "recoverySeconds",
                      "cooldownSeconds"):
                assert a[k] >= 0, (a["id"], k)
            if a["kind"] == "summon":
                assert 1 <= a["commandSlots"] <= 3
                assert a["upkeepEnergyPerSecond"] > 0
            records[a["id"]] = a
            names.add(a["name"])
    assert len(records) == len(names) == index["total"]
    for a in records.values():
        seen = {a["id"]}
        p = a["prerequisite"]
        while p:
            assert p in records and p not in seen
            seen.add(p)
            assert records[p]["minimumCharacterLevel"] <= a["minimumCharacterLevel"]
            p = records[p]["prerequisite"]
    for id in ("ND-DIV-040", "ND-REAL-040"):
        a = records[id]
        assert a["requiredPlanets"] == 3 and a["cooldownSeconds"] == 90
        assert a["energyCost"] == 30 and a["upkeepEnergyPerSecond"] == 2
    for v in index["kindDefaults"].values():
        assert v["target"] and v["budget"]
    print(f"Validated {len(records)} proposal records across {len(index['branches'])} branches; unique IDs and names, prerequisites, resource/timing fields and ascension gates.")

if __name__ == "__main__":
    validate()
