"""Check that nothing in The Curiosity Lab has been broken by a change somewhere else.

    python open_all.py "..\\THE CURIOSITY LAB_v0-148-W.py"

1. Lists top-level names defined twice (the later one silently replaces the earlier one).
2. Draws every home card, opens every experiment and visits all four tabs.
Ends with "ERRORS: 0" when nothing went wrong.
"""
import ast
import importlib.util
import io
import os
import sys
import time
import traceback

KNOWN_TWICE = {"ICE_EDGE",             # the same colour both times
               "MOON_LR", "MOON_B"}    # text first, then turned into numbers

script = sys.argv[1]
seen = {}
for node in ast.parse(io.open(script, encoding="utf-8").read()).body:
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
        names = [node.name]
    elif isinstance(node, ast.Assign):
        names = [n.id for t in node.targets for n in ast.walk(t) if isinstance(n, ast.Name)
                 and isinstance(n.ctx, ast.Store)]
    else:
        names = []
    for name in names:
        seen.setdefault(name, []).append(node.lineno)
errors = [f"{name} is defined twice, on lines {lines}"
          for name, lines in seen.items() if len(lines) > 1 and name not in KNOWN_TWICE]

sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
spec = importlib.util.spec_from_file_location("lab", script)
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
M.SPLASH_SOUND_VOLUME = 0
app = M.LabApp()
app.geometry("1240x860+10+10")
doing = ["starting"]
app.report_callback_exception = lambda *a: errors.append(f"{doing[0]}: {a[1]!r}")


def pump(sec):
    end = time.time() + sec
    while time.time() < end:
        app.update()
        time.sleep(0.02)


def run():
    app.end_splash()
    for group, _ in M.EXPERIMENT_GROUPS:
        for page in range(-(-len(M.group_members(group)) // M.HomePage.PER_PAGE)):
            doing[0] = f"home cards, {group} page {page + 1}"
            app.home.set_group(group, page)
            pump(0.5)
    for k, entry in enumerate(M.EXPERIMENTS):
        if entry[4] is None:
            continue
        doing[0] = entry[0]
        try:
            app.open_experiment(k)
            p = app.pages[k]
            pump(0.3)
            p.guess.choose(p.guess.correct)
            for tab in (M.TAB_EXPLORE, p.tab3_name, M.TAB_WHY):
                p.tabs.set(tab)
                pump(0.4)
        except Exception as e:
            errors.append(f"{entry[0]}: {e!r}")
            traceback.print_exc()
        app.show_home()
        pump(0.1)
    print(len(M.EXPERIMENTS), "experiments opened")
    print("ERRORS:", len(errors))
    for e in errors:
        print("  ", e)
    app.destroy()


app.after(700, run)
app.mainloop()
