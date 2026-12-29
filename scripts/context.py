#!/usr/bin/env python3
"""Query Immuno_back's context graph — query, don't crawl.

Commands:
  find <term>      List nodes matching a path fragment, tag, or kind
  impact <path>    What depends on <path>, and which tests to run
  map <prefix>     Summarize a subtree of the repo
  verify           Check context/graph.yaml against the filesystem (used by CI)

The graph lives in context/graph.yaml — one line per node/edge, greppable.
"""
import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
GRAPH = REPO / "context" / "graph.yaml"


# ── Minimal YAML subset parser (stdlib only) ─────────────────────────────────
# Understands exactly the format used by graph.yaml: top-level `nodes:` / `edges:`
# sections whose entries are one-line flow maps:  - {id: x, kind: y, tags: [a, b]}


def _strip_comment(line: str) -> str:
    out, quote = [], None
    for ch in line:
        if quote:
            out.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            out.append(ch)
        elif ch == "#":
            break
        else:
            out.append(ch)
    return "".join(out).rstrip()


def _scalar(token: str) -> str:
    token = token.strip()
    if len(token) >= 2 and token[0] == token[-1] and token[0] in "\"'":
        return token[1:-1]
    return token


def _split_top(text: str, sep: str = ","):
    """Split on `sep` at bracket/quote depth 0."""
    parts, depth, quote, cur = [], 0, None, ""
    for ch in text:
        if quote:
            cur += ch
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            cur += ch
        elif ch in "[{":
            depth += 1
            cur += ch
        elif ch in "]}":
            depth -= 1
            cur += ch
        elif ch == sep and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return parts


def _flow_map(text: str) -> dict:
    body = text.strip()
    if body.startswith("{") and body.endswith("}"):
        body = body[1:-1]
    entry = {}
    for part in _split_top(body):
        if ":" not in part:
            continue
        key, _, value = part.partition(":")
        key, value = key.strip(), value.strip()
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            entry[key] = [_scalar(x) for x in _split_top(inner)] if inner else []
        else:
            entry[key] = _scalar(value)
    return entry


def load_graph(path: Path = GRAPH) -> dict:
    nodes, edges, section = [], [], None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = _strip_comment(raw)
        if not line.strip():
            continue
        if not line.startswith((" ", "\t", "-")):
            section = line.strip().rstrip(":")
            continue
        item = line.strip()
        if item.startswith("- {") and item.endswith("}"):
            entry = _flow_map(item[2:].strip())
            if section == "nodes":
                nodes.append(entry)
            elif section == "edges":
                edges.append(entry)
    return {"nodes": nodes, "edges": edges}


def _as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


# ── Helpers ───────────────────────────────────────────────────────────────────


def _node_line(node: dict) -> str:
    tags = " ".join(_as_list(node.get("tags")))
    return f"  {node.get('id', '?'):<38} {node.get('kind', '-'):<10} {tags}".rstrip()


def _resolve(target: str, node_ids: list) -> str | None:
    if target in node_ids:
        return target
    for nid in node_ids:  # a file inside a known node's directory
        if target.startswith(nid + "/"):
            return nid
    prefix = [nid for nid in node_ids if nid.startswith(target)]
    return prefix[0] if len(prefix) == 1 else None


# ── Commands ──────────────────────────────────────────────────────────────────


def cmd_find(term: str) -> int:
    graph = load_graph()
    needle = term.lower()
    hits = []
    for node in graph["nodes"]:
        haystack = " ".join(
            [node.get("id", ""), node.get("kind", ""), " ".join(_as_list(node.get("tags")))]
        ).lower()
        if needle in haystack:
            hits.append(node)
    print(f"{len(hits)} node(s) match '{term}':")
    for node in hits:
        print(_node_line(node))
    if not hits:
        print("  (nothing — try: python scripts/context.py map <dir-prefix>)")
    return 0


def cmd_impact(target: str) -> int:
    graph = load_graph()
    node_ids = [n["id"] for n in graph["nodes"]]
    resolved = _resolve(target, node_ids)
    if resolved is None:
        print(f"no node matches '{target}' (exact, parent-dir, or unique prefix)")
        return 1

    node = next(n for n in graph["nodes"] if n["id"] == resolved)
    print(f"target : {node['id']}  ({node.get('kind', '-')})")
    notes = node.get("notes")
    if notes:
        print(f"notes  : {notes}")
    reads = _as_list(node.get("reads"))
    if reads:
        print(f"reads  : {', '.join(reads)}")

    # reverse-dependency closure: everything that (transitively) depends on the target
    dependents, frontier, seen = [], [resolved], {resolved}
    while frontier:
        current = frontier.pop(0)
        for edge in graph["edges"]:
            if edge.get("to") == current and edge.get("from") not in seen:
                seen.add(edge["from"])
                frontier.append(edge["from"])
                dependents.append((edge["from"], edge.get("kind", "")))
    print("used by:")
    if dependents:
        for src, kind in dependents:
            print(f"  {src:<38} ({kind})")
    else:
        print("  (nothing — this is a leaf)")

    tests = set(_as_list(node.get("tests")))
    for src, _ in dependents:
        dep = next(n for n in graph["nodes"] if n["id"] == src)
        tests.update(_as_list(dep.get("tests")))
    print("run these tests:")
    if tests:
        for test in sorted(tests):
            print(f"  {test}")
    else:
        print("  make test   (no specific tests registered)")
    return 0


def cmd_map(prefix: str) -> int:
    graph = load_graph()
    hits = [n for n in graph["nodes"] if n["id"].startswith(prefix)]
    print(f"{len(hits)} node(s) under '{prefix}':")
    for node in hits:
        print(_node_line(node))
    if not hits:
        print("  (nothing — list zones: python scripts/context.py map ''")
    return 0


def cmd_verify() -> int:
    graph = load_graph()
    problems = []
    node_ids = set()
    for node in graph["nodes"]:
        nid = node.get("id")
        if not nid:
            problems.append(f"node without id: {node}")
            continue
        node_ids.add(nid)
        if not (REPO / nid).exists():
            problems.append(f"stale node (missing on disk): {nid}")
        for test in _as_list(node.get("tests")):
            if not (REPO / test).exists():
                problems.append(f"missing test file: {test} (node {nid})")
        notes = node.get("notes")
        if notes and not (REPO / notes).exists():
            problems.append(f"missing notes file: {notes} (node {nid})")
        for read in _as_list(node.get("reads")):
            if not (REPO / read).exists():
                problems.append(f"reads target missing: {read} (node {nid})")
    for edge in graph["edges"]:
        for end in (edge.get("from"), edge.get("to")):
            if not end:
                problems.append(f"edge missing endpoint: {edge}")
            elif end not in node_ids and not (REPO / end).exists():
                problems.append(f"edge endpoint unknown: {end}")

    # completeness: every .py under src/ and scripts/ must be covered by a node
    py_files = sorted(REPO.glob("src/**/*.py")) + sorted(REPO.glob("scripts/**/*.py"))
    for path in py_files:
        rel = path.relative_to(REPO).as_posix()
        if not any(rel == nid or rel.startswith(nid + "/") for nid in node_ids):
            problems.append(f"file not in graph: {rel}")

    if problems:
        print(f"graph verify FAILED — {len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(
        f"graph OK: {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, "
        f"{len(py_files)} python files covered"
    )
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_find = sub.add_parser("find", help="list nodes matching a term")
    p_find.add_argument("term")
    p_impact = sub.add_parser("impact", help="what depends on a path")
    p_impact.add_argument("path")
    p_map = sub.add_parser("map", help="summarize a subtree")
    p_map.add_argument("prefix", nargs="?", default="")
    sub.add_parser("verify", help="check graph against the filesystem (CI)")
    args = parser.parse_args(argv)

    if args.command == "find":
        return cmd_find(args.term)
    if args.command == "impact":
        return cmd_impact(args.path)
    if args.command == "map":
        return cmd_map(args.prefix)
    return cmd_verify()


if __name__ == "__main__":
    sys.exit(main())
