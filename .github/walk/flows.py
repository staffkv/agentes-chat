# The same screens on the code before this work: the same phone, the same made-up workspace.
def home(p):
    p.open("review-home", "/", "dark")
    p.tap(200, 24, wait=2.0)
    p.shot("before-home")
    p.tree("before-home")
    p.record("before-home")
    p.drag(200, 640, 200, 330, speed=900, wait=1.4)
    p.shot("before-home-scrolled")
    at = p.find("marketing", how="start")
    y = at[1] + at[3] / 2 if at else 560
    p.drag(340, y, 250, y, speed=420, after=2.6, shot="before-row-keys-held", wait=1.2)
    p.shot("before-row-keys")
    p.tap(120, y, wait=0.9)
    at = p.find("atendimento", how="start")
    y = at[1] + at[3] / 2 if at else 560
    p.hold(200, y, 1.1, wait=2.0)
    p.shot("before-row-hold")
    p.tap(397, 868, wait=1.4)
    at = p.find("artes", how="start")
    p.tap(200, at[1] + at[3] / 2 if at else 640, wait=2.2)
    p.shot("before-row-opened")
    p.drag(3, 420, 340, 420, speed=700, before=0.02, wait=1.8)
    p.shot("before-row-back")
    p.cut()
    p.open("review-home", "/me", "dark")
    p.shot("before-me")


def chat(p):
    p.open("review-home", "/chat/ENT", "dark")
    p.tap(200, 24, wait=1.6)
    p.shot("before-chat-ent")
    p.record("before-chat")
    at = p.find("O frete apareceu zerado")
    if at:
        p.hold(160, at[1] + at[3] / 2, 0.9, wait=3.0)
        p.shot("before-chat-hold")
        p.tap(396, 120, wait=1.4)
    for _ in range(3):
        p.drag(200, 260, 200, 700, speed=1800, wait=1.0)
    p.shot("before-chat-away")
    p.drag(200, 560, 200, 200, speed=2200, wait=1.0)
    p.drag(200, 560, 200, 200, speed=2200, wait=1.4)
    p.press("Mensagem", how="start", wait=1.8)
    p.shot("before-chat-keyboard")
    p.ask("type", text="Boa, obrigado!", via="app", timeout=150)
    time.sleep(0.8)
    p.press("Enviar", how="start", wait=2.0)
    p.shot("before-chat-sent")
    p.cut()
    for name in ("MKT", "VEN", "GER"):
        p.open("review-home", f"/chat/{name}", "dark")
        p.shot(f"before-chat-{name.lower()}")
    p.open("review-home", "/chat/dm-tito", "dark")
    p.shot("before-dm")


def dock(p):
    p.open("review-dock", "/chat/ENT", "dark")
    p.tap(200, 24, wait=1.6)
    p.shot("before-dock")


def light(p):
    p.open("review-home", "/", "light")
    p.shot("before-home-light")
    p.drag(200, 640, 200, 300, speed=1400, wait=1.4)
    p.shot("before-home-scrolled-light")
    for name in ("ENT", "MKT", "VEN"):
        p.open("review-home", f"/chat/{name}", "light")
        p.shot(f"before-chat-{name.lower()}-light")


WALKS = [("iPhone 17", [home, chat, dock, light])]
