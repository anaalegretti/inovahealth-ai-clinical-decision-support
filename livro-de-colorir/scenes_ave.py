"""As 5 cenas da Ave Maria (viewBox 0 0 1000 800)."""
from art import *


def scene1():
    """Ave Maria, cheia de graça — o anjo Gabriel visita Maria."""
    s = []
    for i in range(7):
        a = math.radians(40 + i * 16.6)
        s.append(f'<path class="nf thin" d="M {500+70*math.cos(a):.0f},{20+70*math.sin(a):.0f} L {500+190*math.cos(a):.0f},{20+190*math.sin(a):.0f}"/>')
    s.append(g(dove(False), 500, 70, 0.8))
    s.append(star(90, 80, 20) + star(910, 90, 22) + star(820, 240, 14) + star(170, 250, 14))
    s.append(hill_ground(top=640))
    s.append(cloud(270, 700, 1.6))
    s.append(g(angel("boy", "wave", "open"), 270, 650, 1.25))
    s.append(g(mary("pray"), 690, 735, 1.0))
    s.append(lily(905, 790, 1.0) + lily(470, 795, 0.8))
    s.append(flower(60, 795, 0.7) + grass(560, 798) + grass(990, 798))
    return "".join(s)


def scene2():
    """Bendita sois vós entre as mulheres — Maria entre as crianças, num jardim."""
    s = []
    s.append(sun(890, 105, 0.7))
    s.append(cloud(120, 110, 0.85))
    s.append(butterfly(250, 330, 0.9, -15) + butterfly(760, 330, 0.8, 15))
    s.append(hill_ground(top=630))
    s.append(tree(80, 690, 0.9))
    s.append(g(mary("open", crown=True), 500, 715, 1.0))
    s.append(g(child("girl", "open", "open"), 250, 775, 0.92))
    s.append(g(child("boy", "wave", "open"), 750, 775, 0.92))
    s.append(g(bunny(), 920, 795, 0.75))
    s.append(flower(370, 795, 0.8) + tulip(630, 795, 0.8) + flower(970, 690, 0.6) + tulip(160, 796, 0.7))
    s.append(grass(440, 798) + grass(560, 798))
    return "".join(s)


def scene3():
    """E bendito é o fruto do vosso ventre, Jesus — o presépio."""
    s = []
    s.append(big_star(850, 120, 1.0))
    for i in range(4):
        s.append(f'<path class="nf thin" d="M {800-i*28},{190+i*10} L {700-i*40},{330+i*20}"/>')
    s.append(star(100, 80, 18) + star(300, 50, 14) + star(560, 90, 16) + star(200, 230, 12))
    s.append('<path class="ln" d="M 40,330 L 330,150 L 620,330 L 590,345 L 330,185 L 70,345 Z"/>')  # telhadinho
    s.append('<rect class="ln" x="80" y="340" width="22" height="330" rx="6"/><rect class="ln" x="558" y="340" width="22" height="330" rx="6"/>')
    s.append(hill_ground(top=650))
    s.append(g(mary("pray"), 330, 740, 0.95))
    s.append(g(manger(), 640, 785, 1.05))
    s.append(g(lamb(False), 880, 795, 0.75))
    s.append(g(dove(False), 870, 470, 0.55, flip=True))
    s.append(flower(60, 795, 0.7) + grass(150, 798) + grass(470, 798) + tulip(980, 795, 0.6))
    return "".join(s)


def scene4():
    """Santa Maria, Mãe de Deus, rogai por nós — Maria com o Menino Jesus e as crianças rezando."""
    s = []
    for (x, y, sc, r) in [(110, 110, 1.0, -12), (890, 120, 1.1, 14), (240, 290, 0.7, 8), (770, 300, 0.7, -10)]:
        s.append(heart(x, y, sc, r))
    s.append(star(360, 60, 14) + star(640, 60, 14))
    s.append(hill_ground(top=640))
    s.append(g(mary("hold", g(baby_jesus(), 4, -232, 0.95, rot=-12)), 500, 715, 1.0))
    s.append(g(child("boy", "pray", "closed"), 215, 775, 0.95))
    s.append(g(child("girl", "pray", "closed"), 785, 775, 0.95))
    s.append(lily(60, 795, 0.8) + lily(950, 795, 0.8))
    s.append(flower(370, 795, 0.7) + flower(630, 795, 0.7) + grass(320, 798) + grass(690, 798))
    return "".join(s)


def scene5():
    """Agora e na hora de nossa morte. Amém — Maria acolhe as crianças sob as estrelas."""
    s = []
    s.append(moon(880, 110, 0.9))
    for (x, y, r) in [(720, 60, 16), (960, 270, 14), (50, 300, 16), (310, 210, 12), (690, 250, 12), (450, 40, 12)]:
        s.append(star(x, y, r))
    s.append(bubble_text("AMÉM", 220, 160, 125))
    s.append(hill_ground(top=630))
    s.append(g(mary("open"), 500, 715, 1.0))
    s.append(g(child("girl", "pray", "closed"), 285, 785, 0.85))
    s.append(g(child("boy", "pray", "closed"), 715, 785, 0.85))
    s.append(g(angel("girl", "pray", "closed"), 115, 650, 0.7))
    s.append(g(angel("boy", "pray", "closed"), 885, 650, 0.7))
    s.append(flower(40, 795, 0.6) + flower(960, 795, 0.6) + grass(200, 798) + grass(800, 798))
    return "".join(s)


SCENES = [scene1, scene2, scene3, scene4, scene5]
