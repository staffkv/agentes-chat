# Points on an iPhone 17: 402 x 874. The status bar ends at 62, the bar's controls sit at 84.
def up(p):
    """Back to the list's start."""
    p.drag(200, 300, 200, 760, speed=2200, wait=1.2)
    p.drag(200, 300, 200, 760, speed=2200, wait=1.6)


def home(p):
    p.open("review-home", "/", "dark")
    p.shot("home")
    p.tree("home")
    # The first touch of a walk is slow to land: one that does nothing, on the status bar.
    p.tap(200, 24, wait=2.0)
    p.record("home")
    p.drag(200, 640, 200, 300, speed=1400, wait=1.4)
    p.shot("home-scrolled")
    up(p)
    # The menu: by the name, then its "Mais", then another workspace.
    p.press("Ateliê Lagoa", how="start", wait=1.6)
    p.shot("menu")
    p.tree("menu")
    p.press("Mais, ", how="start", wait=1.2)
    p.shot("menu-more")
    p.drag(200, 700, 200, 420, speed=900, wait=1.0)
    p.shot("menu-more-scrolled")
    p.drag(200, 300, 200, 760, speed=1500, wait=1.0)
    p.press("Estúdio Norte", how="start", wait=2.4)
    p.shot("switched")
    # By a pull on the rows, back to the first workspace.
    p.drag(70, 640, 350, 640, speed=700, wait=1.4)
    p.shot("menu-pulled")
    p.press("Ateliê Lagoa", how="start", wait=2.0)
    # By a pull on the two shelves, at their start; closed by a push.
    p.drag(60, 430, 340, 430, speed=600, after=1.8, shot="menu-shelf-held", wait=1.2)
    p.shot("menu-shelf")
    p.drag(300, 470, 30, 470, speed=900, wait=1.2)
    p.shot("menu-closed")
    p.drag(60, 280, 340, 280, speed=600, wait=1.2)
    p.shot("menu-widgets")
    p.drag(300, 470, 30, 470, speed=900, wait=1.2)
    # A shelf that is not at its start only scrolls.
    p.drag(340, 430, 120, 430, speed=900, wait=1.0)
    p.drag(120, 430, 300, 430, speed=600, wait=1.0)
    p.shot("shelf-scrolled-back")
    p.cut()
    p.press("Ateliê Lagoa", how="start", hold=0.7, wait=1.8)
    p.shot("workspaces")
    p.tree("workspaces")


PLACES_Y, FIELD_Y = 828, 776
PLACE = {"chats": 81, "drive": 161, "agents": 241, "inbox": 321}


def bar(p):
    """The bar at the foot of the tabs: its places by tap and by slide, the list read under it, the search, "+"."""
    p.open("review-home", "/", "dark")
    p.tap(200, 24, wait=2.0)
    p.shot("bar-home")
    p.tree("bar-home")
    p.record("bar")
    for name in ("drive", "agents", "inbox"):
        p.tap(PLACE[name], PLACES_Y, wait=1.8)
        p.shot(f"bar-{name}")
        p.tree(f"bar-{name}")
    p.drag(PLACE["inbox"], PLACES_Y, 118, PLACES_Y, speed=380, after=2.4, shot="bar-slide-held", wait=1.6)
    p.shot("bar-slid")
    # Reading down the list the places step aside; back up they come again.
    p.drag(200, 640, 200, 430, speed=900, wait=1.2)
    p.shot("bar-reading")
    p.drag(200, 430, 200, 500, speed=700, wait=1.2)
    p.shot("bar-back-up")
    # The place in front, tapped, takes its list to the top.
    p.drag(200, 640, 200, 560, speed=300, wait=0.6)
    p.drag(200, 500, 200, 540, speed=500, wait=1.0)
    p.tap(PLACE["chats"], PLACES_Y, wait=1.8)
    p.shot("bar-to-top")
    # Four places in a hurry: the last one wins.
    for name in ("drive", "inbox", "agents", "chats", "inbox"):
        p.tap(PLACE[name], PLACES_Y, wait=0.05)
    time.sleep(2.0)
    p.shot("bar-hurry")
    p.tap(PLACE["chats"], PLACES_Y, wait=1.6)
    up(p)
    p.tap(150, FIELD_Y, wait=2.2)
    p.shot("bar-search")
    p.tree("bar-search")
    p.ask("type", text="entr", via="app", timeout=150)
    time.sleep(1.4)
    p.shot("bar-typed")
    p.tree("bar-typed")
    at = p.find("entregas", how="in")
    if at:
        p.tap(at[0] + at[2] / 2, at[1] + at[3] / 2, wait=2.6)
        p.shot("bar-result")
        p.drag(3, 420, 340, 420, speed=700, before=0.02, wait=1.8)
        p.shot("bar-result-back")
    # One x: with the keyboard down it closes; while words are typed it empties them first.
    p.tap(150, FIELD_Y, wait=1.4)
    p.shot("bar-search-words")
    p.press("Limpar", how="start", wait=1.2)
    p.shot("bar-search-emptied")
    p.press("Fechar", how="start", wait=1.6)
    p.shot("bar-search-closed")
    p.tap(358, FIELD_Y, wait=2.2)
    p.shot("bar-new")
    p.cut()
    p.open("review-home", "/search", "dark")
    p.shot("bar-search-link")
    p.open("review-home", "/", "light")
    p.shot("bar-home-light")
    for name in ("drive", "agents", "inbox"):
        p.tap(PLACE[name], PLACES_Y, wait=1.6)
        p.shot(f"bar-{name}-light")
    p.tap(PLACE["chats"], PLACES_Y, wait=1.4)
    p.drag(200, 640, 200, 430, speed=900, wait=1.2)
    p.shot("bar-reading-light")
    up(p)
    p.tap(150, FIELD_Y, wait=2.0)
    p.shot("bar-search-light")


def rows(p):
    p.open("review-home", "/", "dark")
    p.drag(200, 640, 200, 330, speed=900, wait=1.2)
    p.shot("rows")
    p.tree("rows")
    p.record("rows")

    def y_of(name):
        at = p.find(name, how="start")
        return at[1] + at[3] / 2 if at else None

    y = y_of("marketing,") or 640
    p.drag(340, y, 250, y, speed=420, after=2.6, shot="row-keys-held", wait=1.2)
    p.shot("row-keys")
    p.tree("row-keys")
    p.tap(120, y, wait=1.2)
    p.shot("row-keys-closed")
    y = y_of("vendas,") or 410
    p.drag(370, y, 30, y, speed=900, after=2.4, shot="row-full-held", wait=1.8)
    p.shot("row-full")
    p.tree("row-full")
    y = y_of("atendimento,") or 560
    p.hold(200, y, 1.1, wait=2.0)
    p.shot("row-hold")
    p.tree("row-hold")
    # The preview itself opens the conversation, in the page's color.
    p.tap(200, 300, wait=2.6)
    p.shot("row-peek-opened")
    p.drag(3, 420, 340, 420, speed=700, before=0.02, wait=1.8)
    p.shot("row-peek-back")
    up(p)
    p.press("Não lidas", how="start", wait=1.6)
    p.shot("filter-unread")
    p.press("Esperando", how="start", wait=1.4)
    p.shot("filter-waiting")
    p.press("Todas", how="start", wait=1.2)
    p.drag(200, 640, 200, 330, speed=900, wait=1.2)
    # Into a conversation by its row, and out by the edge.
    y = y_of("artes,") or 700
    p.tap(200, y, wait=2.4)
    p.shot("row-opened")
    p.tree("row-opened")
    p.drag(3, 420, 340, 420, speed=700, before=0.02, wait=1.8)
    p.shot("row-back")
    p.cut()


def lists(p):
    """The menu at the end of the words over the list, and everything read at once."""
    p.open("review-home", "/", "dark")
    p.tap(200, 24, wait=2.0)
    p.record("lists")
    p.press("Ver as conversas", how="start", wait=1.6)
    p.shot("views")
    p.tree("views")
    p.press("Marcar tudo como lido", how="start", wait=2.0)
    p.shot("all-read")
    p.press("Não lidas", how="start", wait=1.6)
    p.shot("none-unread")
    p.cut()


def chat(p):
    p.open("review-home", "/chat/ENT", "dark")
    p.shot("chat")
    p.tree("chat")
    p.record("chat")
    at = p.find("O frete apareceu zerado")
    if at:
        x, y = 160, at[1] + at[3] / 2 + 14
        p.hold(x, y, 0.9, wait=3.6)
        p.shot("chat-hold")
        p.tree("chat-hold")
        p.press("Reagir com 🎉", how="is", wait=1.6)
        p.shot("chat-reacted")
        # The second one, its views already read; then a finger that slides from the words to a reaction.
        p.hold(x, y - 20, 0.8, wait=1.6)
        p.shot("chat-hold-again")
        p.tap(396, 120, wait=1.2)
    mine = p.find("Ótimo. Manda um cupom")
    if mine:
        y = mine[1] + mine[3] / 2
        p.hold(280, y, 0.9, wait=1.8)
        p.shot("chat-hold-mine")
        p.press("Reagir com ❤️", how="is", wait=1.6)
        p.shot("chat-reacted-mine")
    at = p.find("Achei: o cupom antigo")
    if at:
        y = at[1] + at[3] / 2 + 14
        p.drag(110, y, 230, y, speed=420, after=2.4, shot="chat-reply-held", wait=1.4)
        p.shot("chat-reply")
    p.press("Mensagem", how="start", wait=1.8)
    p.shot("chat-keyboard")
    p.tree("chat-keyboard")
    p.ask("type", text="Boa, obrigado!", via="app", timeout=150)
    time.sleep(0.8)
    p.shot("chat-typed")
    p.press("Enviar", how="start", wait=2.0)
    p.shot("chat-sent")
    p.drag(200, 300, 200, 640, speed=1500, wait=1.2)
    p.shot("chat-up")
    p.drag(200, 560, 200, 200, speed=2200, wait=1.4)
    # Words left unsent, then out by the edge: the row says them.
    p.press("Mensagem", how="start", wait=1.6)
    p.ask("type", text="Vejo isso depois do almoço", via="app", timeout=150)
    time.sleep(0.6)
    p.drag(3, 420, 330, 420, speed=260, before=0.02, after=1.8, shot="chat-back-held", wait=1.8)
    p.shot("chat-back")
    p.tree("chat-back")
    p.drag(200, 640, 200, 470, speed=900, wait=1.4)
    p.shot("row-draft")
    p.cut()


def dock(p):
    p.open("review-dock", "/chat/ENT", "dark")
    p.shot("dock")
    p.tree("dock")
    p.record("dock")
    p.press("Próximo pedido", how="in", wait=1.6)
    p.shot("dock-next")
    # Down by its handle, up again.
    at = p.find("Recolher o pedido", how="is")
    y = at[1] + at[3] / 2 if at else 653
    p.drag(201, y, 201, y + 130, speed=500, wait=1.6)
    p.shot("dock-folded")
    p.tree("dock-folded")
    p.press("pedidos esperando", how="in", wait=1.6)
    p.shot("dock-unfolded")
    p.press("Aprovar", how="is", wait=2.4)
    p.shot("dock-approved")
    p.press("Recusar", how="is", wait=2.4)
    p.shot("dock-declined")
    p.cut()
    p.open("review-dock", "/chat/ENT", "light")
    p.shot("dock-light")
    at = p.find("Recolher o pedido", how="is")
    y = at[1] + at[3] / 2 if at else 653
    p.drag(201, y, 201, y + 130, speed=500, wait=1.6)
    p.shot("dock-folded-light")


def away(p):
    """A request scrolled out of view: its pill beside the way back, both themes."""
    for look, end in (("dark", ""), ("light", "-light")):
        p.open("review-home", "/chat/ENT", look)
        if not end:
            p.record("away")
        for _ in range(4):
            p.drag(200, 260, 200, 700, speed=1800, wait=1.0)
        time.sleep(0.8)
        p.shot(f"chat-away{end}")
        if end:
            continue
        p.tree("chat-away")
        p.press("espera sua aprovação", how="in", wait=2.0)
        p.shot("chat-away-seen")
        for _ in range(4):
            p.drag(200, 260, 200, 700, speed=1800, wait=1.0)
        p.press("Ir para as mensagens mais recentes", how="start", wait=1.8)
        p.shot("chat-away-latest")
        p.cut()


def thread(p):
    """A question answered in its thread: the line under it, the thread, and back."""
    for look, end in (("dark", ""), ("light", "-light")):
        p.open("review-home", "/chat/GER", look)
        p.shot(f"chat-ger{end}" if not end else "chat-ger-thread-light")
        if not end:
            p.tree("chat-ger")
        p.press("3 respostas", how="in", wait=2.4)
        p.shot(f"thread{end}")
        if not end:
            p.tree("thread")
            p.drag(3, 420, 340, 420, speed=700, before=0.02, wait=1.8)
            p.shot("thread-back")


def glass(p):
    """The name's glass over a conversation: opened cold, then from its row, many times."""
    for n in range(5):
        p.open("review-home", "/chat/" + ("ENT", "MKT", "ATE", "BOM", "GER")[n], "dark")
        p.shot(f"glass-cold-{n}")
    p.open("review-home", "/", "dark")
    p.tap(200, 24, wait=1.5)
    p.drag(200, 640, 200, 330, speed=900, wait=1.4)
    for n, name in enumerate(("entregas,", "marketing,", "atendimento,", "artes,", "vendas,", "geral,") * 2):
        at = p.find(name, how="start")
        if not at or at[1] < 150 or at[1] > 700:
            say("  ? no row", name, at)
            continue
        p.tap(200, at[1] + at[3] / 2, wait=1.8)
        p.shot(f"glass-row-{n}")
        p.drag(3, 420, 340, 420, speed=900, before=0.02, wait=1.4)


def short(p):
    """A short conversation opened again and again always stands at the same height."""
    p.open("review-home", "/", "dark")
    p.tap(200, 24, wait=1.5)
    p.drag(200, 640, 200, 330, speed=900, wait=1.4)
    for name in ("artes,", "geral,"):
        for n in range(3):
            at = p.find(name, how="start")
            if not at:
                say("  ? no row", name)
                continue
            p.tap(200, at[1] + at[3] / 2, wait=2.0)
            p.shot(f"short-{name[:-1]}-{n}")
            p.tree(f"short-{name[:-1]}-{n}")
            p.drag(3, 420, 340, 420, speed=900, before=0.02, wait=1.6)


def light(p):
    p.open("review-home", "/", "light")
    p.shot("home-light")
    p.drag(200, 640, 200, 300, speed=1400, wait=1.4)
    p.shot("home-scrolled-light")
    up(p)
    p.drag(70, 640, 350, 640, speed=700, wait=1.6)
    p.shot("menu-light")
    p.drag(300, 470, 30, 470, speed=900, wait=1.4)
    p.drag(200, 640, 200, 330, speed=900, wait=1.4)
    at = p.find("atendimento,", how="start")
    p.hold(200, at[1] + at[3] / 2 if at else 560, 1.1, wait=2.0)
    p.shot("row-hold-light")
    for name in ("ENT", "MKT", "GER"):
        p.open("review-home", f"/chat/{name}", "light")
        p.shot(f"chat-{name.lower()}-light")
        if name == "ENT":
            at = p.find("O frete apareceu zerado")
            if at:
                p.hold(160, at[1] + at[3] / 2 + 14, 0.9, wait=3.2)
                p.shot("chat-hold-light")


def more(p):
    for name in ("MKT", "ATE", "BOM"):
        p.open("review-home", f"/chat/{name}", "dark")
        p.shot(f"chat-{name.lower()}")
    p.open("review-home", "/chat/dm-tito", "dark")
    p.shot("dm")
    p.tree("dm")
    p.open("review-home", "/activity", "dark")
    p.shot("inbox")
    p.tree("inbox")
    p.open("review-home", "/agents", "dark")
    p.shot("agents")
    p.tree("agents")


def text(p):
    """The same screens at the largest of the ordinary text sizes, then at an accessibility one."""
    for size, end in (
        ("extra-extra-extra-large", "xxxl"),
        ("accessibility-large", "ax"),
        ("accessibility-extra-extra-extra-large", "ax5"),
    ):
        p.sim("ui", "content_size", size)
        p.open("review-home", "/", "dark")
        p.shot(f"home-{end}")
        p.drag(200, 640, 200, 300, speed=1400, wait=1.4)
        p.shot(f"home-scrolled-{end}")
        p.press("Ateliê Lagoa", how="start", wait=1.8)
        p.shot(f"menu-{end}")
        p.open("review-home", "/chat/ENT", "dark")
        p.shot(f"chat-{end}")
        p.drag(200, 260, 200, 700, speed=1800, wait=1.0)
        p.drag(200, 260, 200, 700, speed=1800, wait=1.4)
        p.shot(f"chat-away-{end}")
    p.sim("ui", "content_size", "large")


def large(p):
    """The same home and conversation on the widest iPhone: 440 x 956."""
    p.open("review-home", "/", "dark")
    p.shot("home")
    p.tree("home")
    p.press("Ateliê Lagoa", how="start", wait=1.6)
    p.shot("menu")
    p.open("review-home", "/chat/ENT", "dark")
    p.shot("chat")
    p.tree("chat")


WALKS = [("iPhone 17", [bar, home, rows, lists, chat, dock, away, thread, more, short, light, text]), ("iPhone 18 Pro Max", [large])]
