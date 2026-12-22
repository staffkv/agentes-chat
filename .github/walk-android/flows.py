"""The parts of the walk. Places in dp; words as the app says them (pt-BR)."""
import json, os, re, time
from walk import *
import walk

PLACES = {"chats": "Conversas", "drive": "Drive", "agents": "Agentes", "inbox": "Caixa"}
at = {}


def places():
    """Where the bar's places and its field stand, read once from the screen."""
    at.clear()
    low = walk.H - px(150)
    for a, b in nodes():
        v = a.get("content-desc") or a.get("text") or ""
        if b[1] < low:
            continue
        for k, name in PLACES.items():
            if v.startswith(name) and k not in at:
                at[k] = (center(b)[0] / walk.S, center(b)[1] / walk.S)
        if v.startswith("Buscar") and "field" not in at:
            at["field"] = (b[0] / walk.S + 90, center(b)[1] / walk.S)
    # The field stands one step over the places.
    if "field" not in at and "chats" in at:
        at["field"] = (140, at["chats"][1] - 52)
    say("places", at)
    return at


def to(name, wait=1.4):
    if name not in at:
        places()
    tap(*at[name], wait=wait)


def row(words):
    b = find(words)
    return (center(b)[1] / walk.S) if b else None


def home():
    theme("dark")
    go("review-home", "/", cold=True, wait=2.5)
    places()
    tree("home")
    shot("home")


def launch():
    """From a closed app to the list."""
    theme("dark")
    shell(f"am force-stop {PKG}")
    rec("launch")
    go("review-home", "/", wait=2.5)
    stop()


def tabs():
    rec("tabs")
    for name in ("drive", "agents", "inbox"):
        to(name, 1.6)
        shot(name)
    swipe(180, 560, 180, 300, 300, 1.0)
    shot("inbox-read")
    to("inbox", 1.2)
    shot("inbox-top")
    for name in ("drive", "chats", "agents", "drive", "chats"):
        x, y = at[name]
        shell(f"input tap {px(x)} {px(y)}")
    time.sleep(1.5)
    shot("hurry")
    (x0, y), (x1, _) = at["chats"], at["agents"]
    swipe(x0, y, x1, y, 700, 1.2)
    shot("slid")
    to("chats", 1.2)
    stop()


def request():
    to("inbox", 1.5)
    if not word("Quer fazer o merge", 1.6):
        word("merge do PR", 1.6)
    shot("request")
    back(1.0)
    to("chats", 1.2)


def search():
    rec("search")
    tap(*at["field"], wait=1.6)
    shot("search")
    shell("input text entr")
    time.sleep(1.4)
    shot("search-typed")
    tree("search-typed")
    word("Limpar", 1.0) or word("Apagar", 1.0)
    shot("search-emptied")
    back(0.9)
    back(1.2)
    shot("search-left")
    stop()


def menu():
    rec("menu")
    swipe(60, 500, 310, 504, 260, 1.4)
    shot("menu")
    tree("menu")
    word("Mais", 1.2, exact=True)
    shot("menu-more")
    swipe(150, 600, 150, 300, 300, 1.0)
    shot("menu-more-end")
    swipe(320, 400, 60, 400, 260, 1.2)
    shot("menu-closed")
    word("Ateliê Lagoa", 1.4)
    shot("menu-by-title")
    swipe(320, 400, 60, 400, 260, 1.2)
    stop()


def rows():
    rec("rows")
    swipe(180, 560, 180, 330, 400, 1.0)
    shot("rows")
    tree("rows")
    y = row("marketing,") or 420
    swipe(80, y, 250, y, 320, 1.4)
    shot("row-swiped-right")
    y = row("vendas,") or row("artes,") or 480
    swipe(300, y, 100, y, 320, 1.4)
    shot("row-swiped-left")
    y = row("geral,") or row("artes,") or 480
    swipe(180, y, 180, y, 900, 1.6)
    shot("row-held")
    back(1.2)
    # A long, fast scroll and back.
    for _ in range(3):
        swipe(180, 600, 180, 240, 120, 0.5)
    for _ in range(4):
        swipe(180, 300, 180, 660, 120, 0.5)
    time.sleep(1)
    stop()


def filters():
    swipe(180, 560, 180, 420, 400, 0.8)
    rec("filters")
    word("Não lidas", 1.2)
    shot("unread")
    word("Esperando", 1.2)
    shot("waiting")
    word("Todas", 1.0)
    word("Ver as conversas", 1.2)
    shot("views")
    word("Marcar tudo como lido", 1.6)
    shot("all-read")
    word("Não lidas", 1.2)
    shot("none-unread")
    back(1.0)
    shot("filter-back")
    stop()


def openings():
    """A conversation from its row and back: one with something new, one with nothing new."""
    go("review-home", "/", cold=True, wait=2)
    swipe(180, 560, 180, 330, 400, 0.8)
    for n, who in (("new", "Luma,"), ("seen", "geral,")):
        y = row(who)
        if y is None:
            say("no row", who)
            continue
        rec("open-" + n)
        tap(180, y, 2.2)
        shot("open-" + n)
        back(1.6)
        tap(180, y, 2.0)
        back(1.6)
        stop()


def chat():
    go("review-home", "/chat/ENT", wait=1.5)
    shot("chat")
    tree("chat")
    rec("chat")
    word("Mensagem", 1.4)
    shot("chat-kb")
    shell("input text 'Boa,%sobrigado'")
    time.sleep(1.0)
    shot("chat-typed")
    word("Enviar", 1.8)
    shot("chat-sent")
    shell("input text 'Vejo%sdepois'")
    time.sleep(0.8)
    back(1.2)
    for _ in range(4):
        swipe(180, 280, 180, 640, 160, 0.5)
    time.sleep(1.0)
    shot("chat-away")
    word("mensagens mais recentes", 1.5)
    shot("chat-latest")
    back(1.6)
    shot("chat-left")
    stop()


def held():
    go("review-home", "/chat/ENT", wait=1.5)
    rec("held")
    b = find("Achei:") or find("cupom antigo")
    if b:
        x, y = center(b)
        shell(f"input swipe {x} {y} {x} {y} 700")
        time.sleep(1.4)
        shot("held")
        tree("held")
        back(1.2)
        shell(f"input swipe {px(80)} {y} {px(230)} {y} 300")
        time.sleep(1.4)
        shot("reply")
        back(1.0)
    stop()


def dock():
    """The requests rise over the field in a conversation already on screen, fold, open and are decided."""
    rec("dock")
    go("review-dock", "/chat/ENT", cold=True, wait=2.5)
    shot("dock")
    tree("dock")
    word("Próximo pedido", 1.4)
    shot("dock-next")
    word("Recolher o pedido", 1.4)
    shot("dock-folded")
    word("pedidos esperando", 1.4)
    shot("dock-open")
    word("Aprovar", 1.8, exact=True)
    shot("dock-approved")
    word("Recusar", 1.8, exact=True)
    shot("dock-declined")
    stop()


def live():
    """The conversation goes on while it is open: an agent works and answers, a person writes, a request arrives."""
    stop()
    go("review-live", "/chat/ENT", cold=True, wait=0)
    rec("live")
    time.sleep(27)
    shot("live-asked")
    word("Aprovar", 2.0, exact=True)
    shot("live-approved")
    stop()
    # The same while the person reads further up.
    go("review-live", "/chat/ENT", cold=True, wait=0.5)
    rec("live-away")
    for _ in range(2):
        swipe(180, 280, 180, 640, 160, 0.5)
    time.sleep(25)
    shot("live-away")
    tree("live-away")
    word("mensagens mais recentes", 1.6)
    shot("live-back")
    stop()


def thread():
    go("review-home", "/chat/GER", wait=1.5)
    shot("channel")
    rec("thread")
    if word("respostas", 2.0):
        shot("thread")
        back(1.6)
    # Who it is with, from the header.
    word("Voltar", 1.4)
    stop()


def light():
    theme("light")
    go("review-home", "/", cold=True, wait=2.5)
    places()
    shot("light-home")
    for name in ("drive", "agents", "inbox"):
        to(name, 1.6)
        shot("light-" + name)
    to("chats", 1.2)
    swipe(60, 500, 310, 504, 260, 1.4)
    shot("light-menu")
    swipe(320, 400, 60, 400, 260, 1.2)
    tap(*at["field"], wait=1.4)
    shot("light-search")
    back(0.8)
    back(1.0)
    swipe(180, 560, 180, 330, 400, 1.0)
    y = row("geral,") or 480
    swipe(180, y, 180, y, 900, 1.6)
    shot("light-row-held")
    back(1.0)
    go("review-home", "/chat/ENT", wait=1.5)
    shot("light-chat")
    b = find("Achei:") or find("cupom antigo")
    if b:
        x, y = center(b)
        shell(f"input swipe {x} {y} {x} {y} 700")
        time.sleep(1.4)
        shot("light-held")
        back(1.0)
    go("review-dock", "/chat/ENT", cold=True, wait=2.5)
    shot("light-dock")
    theme("dark")


def big():
    shell("settings put system font_scale 2.0")
    go("review-home", "/", cold=True, wait=2.5)
    shot("big-home")
    swipe(180, 560, 180, 330, 400, 1.0)
    shot("big-rows")
    swipe(60, 500, 310, 504, 260, 1.4)
    shot("big-menu")
    go("review-home", "/chat/ENT", cold=True, wait=2)
    shot("big-chat")
    go("review-dock", "/chat/ENT", cold=True, wait=2)
    shot("big-dock")
    shell("settings put system font_scale 1.0")


def cost(label):
    """What the same gestures cost, in frames: the list, a conversation opened from it, the conversation itself."""
    theme("dark")
    out = {}
    launches = []
    for _ in range(4):
        shell(f"am force-stop {PKG}")
        time.sleep(1)
        key, url = link("review-home", "/")
        adb("logcat", "-c")
        a = time.time()
        shell(f"am start -W -a android.intent.action.VIEW -d '{url}' {PKG}")
        settled(key)
        launches.append(round((time.time() - a) * 1000))
    out["launch_settled_ms"] = launches
    time.sleep(4)
    frames(reset=True)
    for _ in range(6):
        swipe(180, 620, 180, 220, 110, 0.7)
    for _ in range(6):
        swipe(180, 260, 180, 660, 110, 0.7)
    out["list_scroll"] = frames()
    time.sleep(1)
    swipe(180, 560, 180, 330, 400, 1.0)
    rec(f"{label}-openings")
    opened = []
    for who in ("Luma", "geral", "Luma", "geral", "Luma", "geral"):
        b = None
        for a_, b_ in nodes():
            t = a_.get("text") or a_.get("content-desc") or ""
            if (t == who or t.startswith(who + ",")) and b_[1] > px(230):
                b = b_
                break
        if not b:
            say("no row", who)
            continue
        frames(reset=True)
        tap(180, center(b)[1] / walk.S, 2.0)
        opened.append({"who": who, **frames()})
        back(1.6)
    out["openings"] = opened
    stop()
    go("review-home", "/chat/ENT", wait=2)
    frames(reset=True)
    for _ in range(6):
        swipe(180, 260, 180, 640, 110, 0.7)
    for _ in range(6):
        swipe(180, 620, 180, 240, 110, 0.7)
    out["chat_scroll"] = frames()
    out["memory_kb"] = memory()
    say("cost", label, json.dumps(out))
    with open(f"{OUT}/cost-{label}.json", "w") as f:
        json.dump(out, f, indent=1)
    with open(f"{OUT}/log-{label}.txt", "w") as f:
        f.write(adb("logcat", "-d", "-v", "time", "-s", "ReactNativeJS:*"))


def after_cost():
    cost("after")


def before_cost():
    cost("before")


def before_looks():
    """The same screens before: what they were, and their films."""
    theme("dark")
    go("review-home", "/", cold=True, wait=2.5)
    tree("before-home")
    shot("before-home")
    rec("before-tabs")
    for name in ("Drive", "Agentes", "Caixa", "Conversas"):
        low = walk.H - px(110)
        for a, b in nodes():
            v = a.get("content-desc") or a.get("text") or ""
            if v.startswith(name) and b[1] > low:
                x, y = center(b)
                shell(f"input swipe {x} {y} {x} {y} 60")
                time.sleep(1.8)
                shot("before-" + name.lower())
                break
    stop()
    go("review-home", "/chat/ENT", wait=2)
    shot("before-chat")
    b = find("Achei:") or find("cupom antigo")
    if b:
        x, y = center(b)
        rec("before-held")
        shell(f"input swipe {x} {y} {x} {y} 700")
        time.sleep(1.4)
        shot("before-held")
        back(1.0)
        stop()
    rec("before-dock")
    go("review-dock", "/chat/ENT", cold=True, wait=2.5)
    shot("before-dock")
    stop()


FIRST = ["launch", "home", "tabs", "openings", "chat", "dock"]
ALL = FIRST + ["live", "request", "search", "menu", "rows", "filters", "held", "thread", "light", "big", "after_cost", "before_cost", "before_looks"]


def probe_walk():
    """The measuring build: what each commit drew after a touch, in the time a phone takes."""
    theme("dark")
    go("review-home", "/", cold=True, wait=6)
    places()
    lines = []

    def step(name, act, wait=11):
        adb("logcat", "-c")
        act()
        time.sleep(wait)
        got = [l.split("[probe]", 1)[1] for l in adb("logcat", "-d", "-s", "ReactNativeJS:*").splitlines() if "[probe]" in l]
        lines.append(f"##### {name}")
        lines.extend(got)
        say("probe", name, len(got))

    def tap_row(who):
        y = row(who)
        if y is None:
            say("no row", who)
        else:
            tap(180, y, 0)

    for name in ("inbox", "chats", "drive", "agents", "chats"):
        step("to " + name, lambda: tap(*at[name], wait=0))
    swipe(180, 560, 180, 330, 400, 1.0)
    for n in ("first", "again"):
        step(f"open Luma {n}", lambda: tap_row("Luma,"))
        step(f"back from Luma {n}", lambda: back(0))
        step(f"open geral {n}", lambda: tap_row("geral,"))
        step(f"open its thread {n}", lambda: word("respostas", 0))
        step(f"back from its thread {n}", lambda: back(0))
        step(f"back from geral {n}", lambda: back(0))
    with open(f"{OUT}/probe.txt", "w") as f:
        f.write("\n".join(lines))


def trace_walk():
    """The traced build: what moves the conversation's list as requests come over the field, on the film's own clock."""
    theme("dark")
    adb("logcat", "-G", "16M")

    def log(name):
        with open(f"{OUT}/{name}.log", "w") as f:
            f.write("".join(l + "\n" for l in adb("logcat", "-d", "-v", "time", "-s", "ReactNativeJS:*").splitlines() if "[lt]" in l or "[perf]" in l or "settled" in l))

    go("review-dock", "/", cold=True, wait=6)
    swipe(180, 560, 180, 330, 400, 1.0)
    y = row("entregas,")
    say("row entregas", y)
    if y is None or y < 230:
        swipe(180, 560, 180, 400, 400, 1.0)
        y = row("entregas,") or 480
    adb("logcat", "-c")
    rec("t-open", clock=True)
    tap(180, y, 4.0)
    back(2.0)
    tap(180, y, 3.0)
    word("Recolher o pedido", 2.0)
    word("pedidos esperando", 2.5)
    word("Próximo pedido", 1.8)
    word("Aprovar", 3.5, exact=True)
    stop()
    log("t-open")
    adb("shell", f"am force-stop {PKG}")
    time.sleep(1)
    rec("t-cold", clock=True)
    go("review-dock", "/chat/ENT", cold=True, wait=5)
    stop()
    log("t-cold")
    go("review-live", "/chat/ENT", cold=True, wait=0)
    rec("t-live", clock=True)
    time.sleep(31)
    stop()
    log("t-live")
