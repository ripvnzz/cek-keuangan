"""Browser test for Cek Kesehatan Keuangan.

Run from the project folder:
    pip install playwright && python -m playwright install chromium
    python3 test/smoke.py                 # add a folder name to also save screenshots

1. The math: saving rate, installment ratio and emergency fund thresholds, the step ladder and the
   months-to-target estimate, checked on known numbers, including the exact boundaries.
2. The page: example numbers, Rupiah formatting while typing, nothing saved unless asked, remember and
   forget, Enter does not reload, the clear button, the instrument list, every input has a label,
   no requests to other servers, no page errors, no sideways scrolling. Phone and desktop sizes.
"""
import functools, http.server, json, pathlib, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
tally = {"ok": 0, "fail": 0}


def check(name, cond, detail=""):
    tally["ok" if cond else "fail"] += 1
    print("ok  " if cond else "FAIL", name, "" if cond else detail)


def base(**kw):
    v = dict(income=10_000_000, spend=5_000_000, debt=2_000_000, cash=21_000_000,
             home="single", job="fixed", hi="no", ins="yes")
    v.update(kw)
    return v


# name, input, expected values (dotted path into the result of assess())
MATH = [
    ("all healthy reaches the last step", base(),
     {"ready": True, "step": 4, "surplus.status": "sehat", "dsr.status": "sehat", "ef.status": "sehat", "ef.target": 3, "ef.months": 3}),
    ("saving exactly 10% and installments exactly 30% are healthy", base(spend=6_000_000, debt=3_000_000, cash=99_000_000),
     {"surplus.status": "sehat", "dsr.status": "sehat", "step": 4}),
    ("saving just under 10% needs attention and is the first step", base(spend=6_000_001, debt=3_000_000, cash=99_000_000),
     {"surplus.status": "perhatian", "step": 0}),
    ("spending more than income is danger, no time-to-target estimate", base(income=5_000_000, spend=5_000_000, debt=1_000_000, cash=0),
     {"surplus.status": "bahaya", "surplus.value": -1_000_000, "step": 0, "ef.reach": None, "ef.status": "bahaya"}),
    ("installments just over 30% need attention", base(debt=3_000_100, cash=99_000_000),
     {"dsr.status": "perhatian", "step": 2}),
    ("installments exactly 40% still only need attention", base(spend=4_000_000, debt=4_000_000, cash=99_000_000),
     {"dsr.status": "perhatian", "step": 2}),
    ("installments over 40% are danger", base(spend=3_000_000, debt=4_000_001, cash=99_000_000),
     {"dsr.status": "bahaya", "step": 2}),
    ("high-interest debt is danger and the third step", base(hi="yes"),
     {"debt.status": "bahaya", "step": 2}),
    ("no health cover comes before debt", base(ins="no", hi="yes"),
     {"cover.status": "perhatian", "step": 1}),
    ("irregular income aims for the upper end", base(job="variable"),
     {"ef.target": 6, "ef.status": "perhatian", "ef.gap": 21_000_000, "ef.reach": 7, "step": 3}),
    ("couple with fixed income aims for 6 months", base(home="couple"), {"ef.target": 6, "step": 3}),
    ("family with irregular income aims for 12 months", base(home="family", job="variable"), {"ef.target": 12}),
    ("emergency fund under 1 month is danger", base(cash=6_999_999), {"ef.status": "bahaya", "step": 3}),
    ("emergency fund of exactly 1 month needs attention", base(cash=7_000_000), {"ef.status": "perhatian"}),
    ("months to target rounds up", base(cash=1_000_000), {"ef.gap": 20_000_000, "ef.reach": 7}),
    ("no income means no report yet", base(income=0), {"ready": False}),
    ("no spending and no installments means no report yet", base(spend=0, debt=0), {"ready": False}),
]

FORMATS = [
    ("rp(5000000)", "Rp5.000.000"), ("rp(-1000000)", "−Rp1.000.000"), ("pct(0.1)", "10%"),
    ("pct(0.256)", "25,6%"), ("num1(4/9)", "0,4"), ("duration(23)", "23 bulan"),
    ("duration(24)", "2 tahun"), ("duration(30)", "2,5 tahun"), ("digits('Rp 7.500.000')", 7500000),
]


def get(d, path):
    for part in path.split("."):
        d = d[part]
    return d


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def ui(browser, url, label, viewport):
    ctx = browser.new_context(viewport=viewport, locale="id-ID")
    page = ctx.new_page()
    errors, foreign = [], []
    origin = url.rsplit("/", 1)[0]
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append("console: " + m.text) if m.type == "error" else None)
    page.on("request", lambda r: None if r.url.startswith(origin) or r.url.startswith("data:") else foreign.append(r.url))
    page.goto(url)
    t = lambda name: f"[{label}] {name}"

    if label == "phone":
        for name, v, want in MATH:
            got = page.evaluate("v => assess(v)", v)
            bad = {k: (get(got, k), w) for k, w in want.items() if get(got, k) != w}
            check(t("math: " + name), not bad, f"got vs want {bad}")
        for expr, want in FORMATS:
            got = page.evaluate(expr)
            check(t(f"format {expr}"), got == want, f"{got!r} != {want!r}")

    check(t("empty state shows first"), page.locator(".empty").count() == 1)
    check(t("every input has a label"), page.evaluate("[...document.querySelectorAll('input')].every(i => i.labels && i.labels.length)"))

    page.click('[data-act="example"]')
    check(t("example: current step"), page.inner_text(".now .big") == "Bereskan utang yang berat", page.inner_text(".now .big"))
    ladder = page.eval_on_selector_all(".stairs li", "els => els.map(e => e.className)")
    check(t("example: ladder done, done, here, open, open"), ladder == ["done", "done", "here", "", ""], ladder)
    chips = page.eval_on_selector_all(".rapor .status", "els => els.map(e => e.className.replace('status ', ''))")
    check(t("example: report statuses"), chips == ["sehat", "sehat", "bahaya", "bahaya", "sehat"], chips)
    vals = page.eval_on_selector_all(".rapor .rval", "els => els.map(e => e.textContent)")
    check(t("example: report values"), vals == ["Rp500.000", "20%", "0,4 bulan", "Ada", "Ada"], vals)
    check(t("screen reader hears the step"), "Bereskan utang yang berat" in page.inner_text("#live"))
    check(t("nothing saved unless asked"), page.evaluate("localStorage.length") == 0)

    page.click('label:has(input[name="ins"][value="no"]) span')
    check(t("switching a choice updates the step"), page.inner_text(".now .big") == "Daftar jaminan kesehatan", page.inner_text(".now .big"))
    page.click('label:has(input[name="ins"][value="yes"]) span')

    page.fill("#income", "")
    page.locator("#income").press_sequentially("7500000")
    check(t("typing formats Rupiah"), page.input_value("#income") == "7.500.000", page.input_value("#income"))
    check(t("caret stays at the end while typing"), page.evaluate("document.getElementById('income').selectionStart") == len("7.500.000"))

    page.evaluate("window.__probe = 1")
    page.press("#cash", "Enter")
    check(t("Enter does not reload the page"), page.evaluate("window.__probe") == 1)

    if SHOTS and label == "phone":
        page.screenshot(path=str(SHOTS / "phone-result.png"), full_page=True)

    page.check("#remember")
    saved = json.loads(page.evaluate("localStorage.getItem('ckk.v1')") or "{}")
    check(t("remember saves the numbers"), saved.get("income") == 7_500_000 and saved.get("hi") == "yes", saved)
    page.reload()
    check(t("numbers come back after reload"), page.input_value("#income") == "7.500.000" and page.is_checked("#remember"))
    check(t("report comes back after reload"), page.locator(".now").count() == 1)
    page.uncheck("#remember")
    check(t("unticking forgets the numbers"), page.evaluate("localStorage.getItem('ckk.v1')") is None)

    page.check("#remember")
    page.click("#clear")
    check(t("clear empties every field"), all(page.input_value(f"#{k}") == "" for k in ("income", "spend", "debt", "cash")))
    check(t("clear resets the choices"), page.is_checked('input[name="hi"][value="no"]') and not page.is_checked("#remember"))
    check(t("clear deletes saved numbers"), page.evaluate("localStorage.length") == 0)
    check(t("clear brings back the empty state"), page.locator(".empty").count() == 1)

    check(t("six instruments listed"), page.locator(".inst details").count() == 6)
    page.click(".inst details:first-child summary")
    check(t("an instrument opens"), page.evaluate("document.querySelector('.inst details').open") is True)
    check(t("each instrument explains four things"), page.locator(".inst details:first-child dt").count() == 4)

    page.click('[data-act="example"]')
    wide = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    check(t("no sideways scrolling"), wide <= 0, f"{wide}px too wide")
    if SHOTS:
        page.wait_for_timeout(400)
        page.screenshot(path=str(SHOTS / f"{label}.png"), full_page=True)

    check(t("no requests to other servers"), not foreign, foreign)
    check(t("no page errors"), not errors, errors)
    ctx.close()


def main():
    if SHOTS:
        SHOTS.mkdir(parents=True, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ui(browser, url, "phone", {"width": 360, "height": 740})
        ui(browser, url, "desktop", {"width": 1280, "height": 900})
        browser.close()
    srv.shutdown()
    print(f"\n{tally['ok']} ok, {tally['fail']} FAIL")
    sys.exit(1 if tally["fail"] else 0)


if __name__ == "__main__":
    main()
