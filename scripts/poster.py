"""woodcut-hanzi: a few large Chinese characters, cut like an old woodblock, on plain paper. See SKILL.md.

    from poster import make
    make("out.png", title="松下問", layout="down", lines=["松下問童子，言師採藥去", "只在此山中，雲深不知處"], source="賈島　尋隱者不遇")
"""
import html, json, os, re, subprocess, sys, tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAPERS = {  # paper, ink
    "night": ("#2c322f", "#e7dcc2"),
    "sand":  ("#dbc9a5", "#93461f"),
    "sage":  ("#b4bda2", "#232d21"),
    "moon":  ("#ccd6d5", "#1f3340"),
    "lotus": ("#dcc4ba", "#5b2429"),
}


def make(path, title, lines, layout="across", paper="night", ink=None, english="", source="", script="tc", seed=7, age=0):
    """layout: across | hang | pair | down.  script: tc | sc.  ink="black" for black ink.
    age: 0 clean, 1 a little ink rubbed off, 2 more."""
    ground, own = PAPERS[paper]
    spec = dict(title=title, lines=lines, layout=layout, paper=ground, ink={"black": "#0b0a08", None: own}.get(ink, ink),
                english=english, source=source, script=script, seed=seed, age=age)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "poster.html")) as f:
        page = f.read().replace("/*SPEC*/null", json.dumps(spec, ensure_ascii=False).replace("</", "<\\/"))
    with tempfile.TemporaryDirectory() as t:
        file = os.path.join(t, "p.html")
        with open(file, "w") as f:
            f.write(page)
        run = lambda *a: subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={t}/u",
             "--force-device-scale-factor=2", "--window-size=1080,1440", *a, "file://" + file],
            check=True, capture_output=True, text=True, timeout=60).stdout
        # the page's own script holds the same tag as text, so take the last one
        found = re.findall(r'<pre id="report"[^>]*>(.*?)</pre>', run("--dump-dom"), re.S)
        if len(found) < 2:
            sys.exit("not saved: the page failed to draw")
        bad = json.loads(html.unescape(found[-1]))
        if bad:
            sys.exit("not saved:\n- " + "\n- ".join(bad))
        run("--screenshot=" + os.path.abspath(path))
    print(os.path.abspath(path))
