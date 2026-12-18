"""Optional, stateless checks. Run python3 -I -B scripts/check.py from the skill folder.
Supply one UTF-8 JSON object on stdin (64 KiB maximum). Use a safe stdin channel,
never interpolate untrusted text into shell commands. No filesystem or network I/O.

{"v":1,"op":"fields","mapping":{"due":"By"},"rows":[{"By":""},{}]}
{"v":1,"op":"verify","events":[["id1","repeat"],["id2","pass"],["id3","unknown"]]}
{"v":1,"op":"preview","project":"demo","source":"event-3@v1","path":"notes.md",
 "before":"First draft","old":"draft","new":"review"}

Use explicit distinct event IDs per project and lesson after resolving copies.
A preview binds the exact input, including the project and evidence revision.
Use null for a missing file. An empty old string requires a missing or empty file.
For recheck, resubmit fresh data with "expected" set to the reviewed digest.
A match is not approval, a filesystem safety check or a write lock.
"""
import hashlib
import json
import sys


def require(condition, code="invalid_input"):
    if not condition:
        raise ValueError(code)


def pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate_key")
        result[key] = value
    return result


def text(value):
    return isinstance(value, str) and bool(value.strip())


def sha(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def state(row, key):
    if key not in row:
        return "absent"
    value = row[key]
    if value is None:
        return "null"
    return "empty" if value == "" else "present"


def fields(mapping, rows):
    require(isinstance(mapping, dict) and mapping and isinstance(rows, list))
    require(all(text(k) and text(v) for k, v in mapping.items()))
    require(len(set(mapping.values())) == len(mapping), "ambiguous_mapping")
    require(len(rows) * len(mapping) <= 4096, "too_many_cells")
    require(len(json.dumps(list(mapping))) * len(rows) <= 65536, "output_too_large")
    require(all(isinstance(row, dict) for row in rows))
    return {"states": [{k: state(row, v) for k, v in mapping.items()} for row in rows]}


def verify(events):
    require(isinstance(events, list))
    seen = {}
    for pair in events:
        require(isinstance(pair, list) and len(pair) == 2)
        key, outcome = pair
        require(text(key) and outcome in ("pass", "repeat", "unknown"))
        require(key not in seen or seen[key] == outcome, "conflicting_observations")
        seen[key] = outcome
    counts = list(seen.values())
    return dict(duplicates=len(events) - len(seen), unknown=counts.count("unknown"),
                repeats=counts.count("repeat"), evaluated=len(seen) - counts.count("unknown"))


def preview(data):
    require(set(data) == {"v", "op", "project", "source", "path", "before", "old", "new"})
    path = data["path"]
    require(text(path) and path.endswith(".md") and text(data["project"]) and text(data["source"]))
    require(not any(ord(c) < 32 or c in "\\:" for c in path)
            and all(part and not part.endswith((".", " ")) for part in path.split("/")),
            "invalid_target")
    before, old, new = data["before"], data["old"], data["new"]
    require(before is None or isinstance(before, str))
    require(isinstance(old, str) and text(new) and new != old)
    if before:
        require(text(old) and before.find(old) >= 0 and before.find(old) == before.rfind(old),
                "missing_or_ambiguous_match")
        after = before.replace(old, new, 1)
    else:
        require(old == "")
        after = new
    return dict(before_sha256=None if before is None else sha(before),
                after_sha256=sha(after),
                digest=sha(json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)))


def check(data):
    require(isinstance(data, dict) and type(data.get("v")) is int and data["v"] == 1)
    if data.get("op") == "fields":
        require(set(data) == {"v", "op", "mapping", "rows"})
        return fields(data["mapping"], data["rows"])
    if data.get("op") == "verify":
        require(set(data) == {"v", "op", "events"})
        return verify(data["events"])
    require(data.get("op") == "preview")
    original = {k: v for k, v in data.items() if k != "expected"}
    result = preview(original)
    require(data.get("expected", result["digest"]) == result["digest"], "stale_preview")
    return result


def main():
    try:
        raw = sys.stdin.buffer.read(65537)
        require(len(raw) <= 65536, "input_too_large")
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                          parse_constant=lambda _: require(False))
        json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf-8")
        print(json.dumps(check(data), sort_keys=True))
        return 0
    except (ValueError, RecursionError) as exc:
        code = str(exc) if type(exc) is ValueError and str(exc).isidentifier() else "invalid_input"
        print(json.dumps({"error": code}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
