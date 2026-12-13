import json
import os
from model.LevelResult import LevelResult

PLAYER_FILE = 'data/player_record.json'


def _load_all() -> dict:
    if not os.path.exists(PLAYER_FILE):
        return {}
    with open(PLAYER_FILE, 'r') as f:
        content = f.read().strip()
    return json.loads(content) if content else {}


def load_result(pseudo: str, title: str) -> LevelResult | None:
    """Return the saved result of this player on this level (None if never completed)."""
    for result in _load_all().get(pseudo, []):
        if result['title'] == title:
            return LevelResult.from_dict(result)
    return None


def save_result(pseudo: str, result: LevelResult) -> None:
    """Save the result only if it is the first one or better than the saved one."""
    datas = _load_all()
    results = datas.setdefault(pseudo, [])
    for i in range(len(results)):
        if results[i]['title'] == result.title:
            if result.is_better_than(LevelResult.from_dict(results[i])):
                results[i] = result.to_dict()    # update with the better result
            break
    else:                                        # first time -> add
        results.append(result.to_dict())

    with open(PLAYER_FILE, 'w') as f:
        json.dump(datas, f, indent=4)