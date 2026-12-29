"""The context layer: parser sanity + the graph verifies against the filesystem."""
import importlib.util
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CTX = REPO / "scripts" / "context.py"


def _load_context():
    spec = importlib.util.spec_from_file_location("context", CTX)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_flow_map_parser():
    context = _load_context()
    node = context._flow_map("{id: a/b.py, kind: module, tags: [x, y]}")
    assert node["id"] == "a/b.py"
    assert node["kind"] == "module"
    assert node["tags"] == ["x", "y"]


def test_graph_verifies():
    result = subprocess.run(
        [sys.executable, str(CTX), "verify"],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_find_repertoire():
    result = subprocess.run(
        [sys.executable, str(CTX), "find", "repertoire"],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "src/immuno/repertoire" in result.stdout
