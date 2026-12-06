"""Test suite for the PennyLane example notebooks (ex<N>-<M>_<keyword>.ipynb in the repository root).

Static checks (fast, always run):
- every numbered example of the book (EXAMPLES below) has exactly one notebook, named after it;
- notebooks are stored with the outputs of one top-to-bottom run without errors (or with no outputs),
  with a Python 3 kernelspec and a title "# Example N.M ...";
- the notebooks use PennyLane and nothing of CUDA-Q;
- an "Open in Colab" badge pointing at the notebook itself, and figures that exist in figures/.

Execution (marked `execute`):
- each notebook runs top to bottom without errors.

Run:
  python -m pytest tests/test_notebooks.py               # static + execution
  python -m pytest tests/test_notebooks.py -m "not execute"
"""
import glob
import os
import re

import pytest

nbformat = pytest.importorskip("nbformat")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOKS = sorted(glob.glob(os.path.join(ROOT, "ex*.ipynb")))
REPO = "ssuai/qml_pennylane"
NAME_RE = re.compile(r"^ex(\d+)-(\d+)_[a-z0-9]+(?:_[a-z0-9]+){0,2}\.ipynb$")
CUDAQ = re.compile(r"cudaq|nudaq|CUDA-Q|CUDA Q", re.I)


def rel(p):
    return os.path.relpath(p, ROOT)


# The numbered examples of the book (Schuld & Petruccione, 2nd ed.); chapters 1, 6, 8 and 9 have none.
EXAMPLES = ([(2, m) for m in range(1, 7)] + [(3, m) for m in range(1, 13)] + [(4, 1)] +
            [(5, m) for m in range(1, 4)] + [(7, m) for m in range(1, 4)])


def book_examples():
    return sorted(EXAMPLES)


def notebook_ids():
    ids = []
    for p in NOTEBOOKS:
        m = NAME_RE.match(rel(p))
        if m:
            ids.append((int(m.group(1)), int(m.group(2))))
    return ids


def code_cells(nb):
    return [c for c in nb.cells if c.cell_type == "code"]


# ---------------------------------------------------------------- coverage
def test_every_example_has_one_notebook():
    want = book_examples()
    have = notebook_ids()
    missing = [f"{n}.{m}" for n, m in want if (n, m) not in have]
    extra = [f"{n}.{m}" for n, m in have if (n, m) not in want]
    dups = sorted({f"{n}.{m}" for n, m in have if have.count((n, m)) > 1})
    assert not missing, f"examples without a notebook: {missing}"
    assert not extra, f"notebooks without a book example: {extra}"
    assert not dups, f"several notebooks for one example: {dups}"


# ---------------------------------------------------------------- static checks
@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_file_name(path):
    assert NAME_RE.match(rel(path)), "expected ex<N>-<M>_<1-3 lowercase words>.ipynb"


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_valid_and_outputs_from_one_run(path):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    counts = [c.get("execution_count") for c in code_cells(nb)]
    if any(n is not None for n in counts):
        assert counts == list(range(1, len(counts) + 1)), \
            f"outputs are not from one top-to-bottom run (execution counts {counts}); run tools/execute_notebooks.py"
    for i, c in enumerate(code_cells(nb)):
        for o in c.get("outputs", []):
            assert o.get("output_type") != "error", f"code cell {i} has a stored error"
            assert not (o.get("output_type") == "stream" and o.get("name") == "stderr"), \
                f"code cell {i} has stored stderr output"
    ks = nb.metadata.get("kernelspec", {})
    assert ks.get("language") == "python" and ks.get("name") == "python3"


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_title_matches_file(path):
    nb = nbformat.read(path, as_version=4)
    m = NAME_RE.match(rel(path))
    first = nb.cells[0]
    assert first.cell_type == "markdown"
    assert first.source.lstrip().startswith(f"# Example {m.group(1)}.{m.group(2)}"), first.source[:80]


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_uses_pennylane(path):
    nb = nbformat.read(path, as_version=4)
    src = "\n".join(c.source for c in code_cells(nb))
    assert "import pennylane as qml" in src
    assert "@qml.qnode" in src
    assert re.search(r"qml\.(state|counts|sample|expval|probs)\(", src)


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_no_cudaq(path):
    nb = nbformat.read(path, as_version=4)
    for i, c in enumerate(nb.cells):
        hit = CUDAQ.search(c.source)
        assert not hit, f"cell {i} mentions {hit.group(0)!r}"


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_has_figures_and_takeaways(path):
    nb = nbformat.read(path, as_version=4)
    src = "\n".join(c.source for c in code_cells(nb))
    md = "\n".join(c.source for c in nb.cells if c.cell_type == "markdown")
    assert len(re.findall(r"plt\.show\(\)|\.savefig\(|display\(", src)) >= 3, "fewer than 3 figures"
    assert re.search(r"^##+ Key takeaways", md, re.M | re.I)


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_install_and_setup_cells(path):
    nb = nbformat.read(path, as_version=4)
    code = code_cells(nb)
    assert "%pip install -q pennylane" in code[0].source, "the first code cell installs PennyLane if it is missing"
    assert "import pennylane as qml" in code[1].source, "the setup cell imports pennylane as qml"
    assert 'print("pennylane", qml.__version__)' in code[1].source


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_colab_badge(path):
    nb = nbformat.read(path, as_version=4)
    url = f"https://colab.research.google.com/github/{REPO}/blob/main/{rel(path)}"
    assert f"[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({url})" \
        in nb.cells[0].source, "first cell needs an Open in Colab badge for this file"


@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_figures_exist(path):
    nb = nbformat.read(path, as_version=4)
    raw = f"https://raw.githubusercontent.com/{REPO}/main/"
    for c in nb.cells:
        if c.cell_type != "markdown":
            continue
        for target in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", c.source):
            if target == "https://colab.research.google.com/assets/colab-badge.svg":
                continue
            assert target.startswith(raw + "figures/"), f"figure link must point at {raw}figures/: {target}"
            assert os.path.isfile(os.path.join(ROOT, target[len(raw):])), f"missing file for {target}"


# ---------------------------------------------------------------- execution
@pytest.mark.execute
@pytest.mark.parametrize("path", NOTEBOOKS, ids=rel)
def test_executes(path, tmp_path):
    nbclient = pytest.importorskip("nbclient")
    pytest.importorskip("pennylane")
    nb = nbformat.read(path, as_version=4)
    client = nbclient.NotebookClient(nb, timeout=900, kernel_name="python3",
                                     resources={"metadata": {"path": os.path.dirname(path)}})
    client.execute()
    if os.environ.get("QML_KEEP_EXECUTED"):
        nbformat.write(nb, os.path.join(tmp_path, os.path.basename(path)))
    errors = [o for c in nb.cells for o in c.get("outputs", []) if o.get("output_type") == "error"]
    assert not errors
