"""
Executes valuation_option_lab.ipynb in-process and saves the outputs back into the notebook,
mimicking Jupyter (prints, display() calls and the value of each cell's last expression).

Use this only if Jupyter is unavailable. Normal route:  jupyter nbconvert --to notebook --execute --inplace valuation_option_lab.ipynb
GitHub Actions separately runs the notebook on every push (see .github/workflows/deploy-pages.yml).
"""
import ast, contextlib, io, json, os, sys, types, traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
NB = sys.argv[1] if len(sys.argv) > 1 else "valuation_option_lab.ipynb"

store = []
def _rich(obj):
    import pandas as pd
    if hasattr(obj, "_md"):   return {"text/markdown": obj._md, "text/plain": "<Markdown>"}
    if hasattr(obj, "_html"): return {"text/html": obj._html, "text/plain": "<HTML>"}
    if isinstance(obj, pd.DataFrame): return {"text/html": obj.to_html(), "text/plain": obj.to_string()}
    if isinstance(obj, pd.Series):    return {"text/html": obj.to_frame().to_html(), "text/plain": obj.to_string()}
    return {"text/plain": repr(obj)}

mod = types.ModuleType("IPython.display")
class Markdown:
    def __init__(self, s): self._md = s
class HTML:
    def __init__(self, s): self._html = s
def display(*objs):
    for o in objs: store.append({"output_type": "display_data", "metadata": {}, "data": _rich(o)})
mod.Markdown, mod.HTML, mod.display = Markdown, HTML, display
pkg = types.ModuleType("IPython"); pkg.display = mod
sys.modules["IPython"], sys.modules["IPython.display"] = pkg, mod

nb = json.load(open(NB, encoding="utf-8"))
ns = {"__name__": "__main__", "display": display}
count, failed = 0, False
for cell in nb["cells"]:
    if cell["cell_type"] != "code":
        continue
    count += 1
    src = "".join(cell["source"])
    store.clear(); buf = io.StringIO(); result = None
    try:
        tree = ast.parse(src)
        last = tree.body[-1] if tree.body and isinstance(tree.body[-1], ast.Expr) else None
        body = ast.Module(body=tree.body[:-1] if last else tree.body, type_ignores=[])
        with contextlib.redirect_stdout(buf):
            exec(compile(body, f"<cell {count}>", "exec"), ns)
            if last is not None:
                result = eval(compile(ast.Expression(last.value), f"<cell {count}>", "eval"), ns)
    except Exception:
        failed = True
        tb = traceback.format_exc(); print(tb, file=sys.stderr)
        store.append({"output_type": "error", "ename": "Error", "evalue": tb.splitlines()[-1], "traceback": tb.splitlines()})
    outs = []
    if buf.getvalue():
        outs.append({"output_type": "stream", "name": "stdout", "text": buf.getvalue()})
    outs.extend(store)
    if result is not None:
        outs.append({"output_type": "execute_result", "execution_count": count, "metadata": {}, "data": _rich(result)})
    cell["outputs"], cell["execution_count"] = outs, count
    if failed:
        break
json.dump(nb, open(NB, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("FAILED" if failed else f"Executed {count} code cells; outputs saved to {NB}")
sys.exit(1 if failed else 0)
