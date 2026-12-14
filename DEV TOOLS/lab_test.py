"""Open The Curiosity Lab, screenshot one experiment's home page and all four tabs, and sweep
every slider to catch errors. Nothing is clicked by hand; the window is captured with
PrintWindow, so other windows on top don't matter.

    set PYTHONIOENCODING=utf-8
    python lab_test.py "..\\THE CURIOSITY LAB_v0-13-W.py" shots "The Raindrop"

An optional 4th argument scrolls the Why tab down (0 top, 1 bottom) for a second shot, why2.png:
    python lab_test.py "..\\THE CURIOSITY LAB_v0-66-W.py" shots "The Swing Mystery" 0.45

Writes home.png, guess.png, explore.png, tab3.png and why.png into the shots folder and
prints "ERRORS: 0" when nothing went wrong (errors inside button and slider callbacks are
caught and printed, and the app closes instead of hanging).
"""
import ctypes
import importlib.util
import os
import sys
import time
from ctypes import wintypes

from PIL import Image

script, out, name = sys.argv[1:4]
why_scroll = float(sys.argv[4]) if len(sys.argv) > 4 else None
os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))     # for jj_about_coffee_ctk
spec = importlib.util.spec_from_file_location("lab", script)
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

app = M.LabApp()
app.geometry("1240x860+10+10")
u32, g32 = ctypes.windll.user32, ctypes.windll.gdi32


def pump(sec):
    end = time.time() + sec
    while time.time() < end:
        app.update()
        time.sleep(0.02)


def shot(file):
    app.update(); time.sleep(0.5); app.update()
    hwnd = u32.GetParent(app.winfo_id()) or app.winfo_id()
    r = wintypes.RECT(); u32.GetWindowRect(hwnd, ctypes.byref(r))
    w, h = r.right - r.left, r.bottom - r.top
    hdc = u32.GetWindowDC(hwnd); mdc = g32.CreateCompatibleDC(hdc); bmp = g32.CreateCompatibleBitmap(hdc, w, h)
    g32.SelectObject(mdc, bmp); u32.PrintWindow(hwnd, mdc, 2)

    class BIH(ctypes.Structure):
        _fields_ = [("biSize", ctypes.c_uint32), ("biWidth", ctypes.c_int32), ("biHeight", ctypes.c_int32),
                    ("biPlanes", ctypes.c_uint16), ("biBitCount", ctypes.c_uint16), ("biCompression", ctypes.c_uint32),
                    ("biSizeImage", ctypes.c_uint32), ("a", ctypes.c_int32), ("b", ctypes.c_int32),
                    ("c", ctypes.c_uint32), ("d", ctypes.c_uint32)]
    bih = BIH(ctypes.sizeof(BIH), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
    buf = ctypes.create_string_buffer(w * h * 4)
    g32.GetDIBits(mdc, bmp, 0, h, buf, ctypes.byref(bih), 0)
    Image.frombuffer("RGBA", (w, h), buf, "raw", "BGRA", 0, 1).convert("RGB").save(os.path.join(out, file))
    g32.DeleteObject(bmp); g32.DeleteDC(mdc); u32.ReleaseDC(hwnd, hdc)


errors = []
app.report_callback_exception = lambda *a: errors.append(repr(a[1]))


def sweep(p):
    """Every slider to its lowest, highest and middle value."""
    for v in list(vars(p).values()):
        if isinstance(v, M.LabeledSlider):
            lo, hi = v.slider.cget("from_"), v.slider.cget("to")
            for x in (lo, hi, (lo + hi) / 2):
                v.set(x); v.slider._command(x); app.update()


def run():
    app.end_splash()
    k = [i for i, e in enumerate(M.EXPERIMENTS) if e[0] == name][0]
    app.home.go(k // 9); pump(0.6); shot("home.png")
    app.open_experiment(k); p = app.pages[k]; pump(0.6); shot("guess.png")
    p.guess.choose(p.guess.correct)
    p.tabs.set(M.TAB_EXPLORE); pump(1.0); shot("explore.png")
    p.tabs.set(p.tab3_name); pump(1.0); shot("tab3.png")
    p.tabs.set(M.TAB_WHY); pump(0.8); shot("why.png")
    if why_scroll is not None:
        p.why._parent_canvas.yview_moveto(why_scroll); pump(0.6); shot("why2.png")
    for t in (M.TAB_EXPLORE, p.tab3_name):
        p.tabs.set(t); app.update(); sweep(p); pump(0.3)
    print("ERRORS:", len(errors)); [print(e) for e in errors[:3]]
    app.destroy()


def run_safely():
    try:
        run()
    except Exception:
        import traceback
        traceback.print_exc()
        app.destroy()


app.after(700, run_safely)
app.mainloop()
