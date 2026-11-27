"""As 5 cenas do Pai Nosso (viewBox 0 0 1000 800)."""
from art import *

W, H = 1000, 800


def scene1():
    """Pai Nosso que estais nos céus — Jesus nas nuvens com as crianças rezando."""
    s = []
    for (x, y, r) in [(90, 90, 26), (300, 60, 18), (700, 70, 20), (905, 120, 28), (840, 300, 16), (150, 330, 16), (620, 220, 14), (380, 230, 13)]:
        s.append(star(x, y, r))
    s.append(cloud(170, 470, 1.1) + cloud(860, 460, 0.95))
    s.append(g(dove(), 175, 200, 0.9))
    s.append(cloud_bank(top=660, bottom=810))
    s.append(g(jesus("open"), 500, 700, 1.12))
    s.append(g(child("girl", "pray", "closed"), 205, 765, 1.0))
    s.append(g(child("boy", "pray", "closed"), 800, 765, 1.0))
    return "".join(s)


def scene2():
    """Venha a nós o vosso reino... assim na terra como no céu."""
    s = []
    s.append(rainbow(500, 560, 470, band=36, n=3))
    s.append(sun(880, 110, 0.72))
    s.append(cloud(120, 120, 0.85) + cloud(640, 75, 0.6))
    s.append(hill_ground(top=620))
    s.append(tree(85, 690, 0.95))
    s.append(g(jesus("open"), 500, 700, 1.05))
    s.append(g(child("girl", "open", "open"), 265, 760, 0.92))
    s.append(g(child("boy", "open", "open"), 740, 760, 0.92))
    s.append(g(lamb(True), 120, 790, 0.75))
    s.append(g(bunny(), 905, 790, 0.8))
    s.append(flower(380, 790, 0.8) + tulip(620, 792, 0.8) + flower(985, 690, 0.7) + tulip(30, 795, 0.6))
    s.append(grass(450, 798) + grass(560, 798) + grass(200, 798))
    return "".join(s)


def scene3():
    """O pão nosso de cada dia nos dai hoje."""
    s = []
    s.append(sun(140, 120, 0.8))
    s.append(cloud(820, 110, 0.9) + cloud(560, 60, 0.55))
    s.append(hill_ground(top=625))
    for x in (40, 75, 110):
        s.append(wheat(x, 720, 1.1, lean=8))
    for x in (890, 925, 960):
        s.append(wheat(x, 720, 1.1, lean=-8))
    s.append(g(jesus("hold", g(basket_with_bread(), 0, -205, 0.82)), 500, 700, 1.05))
    s.append(g(child("girl", "open", "open"), 255, 765, 0.95))
    s.append(g(child("boy", "open", "open"), 745, 765, 0.95))
    s.append(bread(168, 640, 0.55, -10) + bread(832, 640, 0.55, 10))
    s.append(flower(50, 795, 0.65) + flower(950, 795, 0.65))
    return "".join(s)


def scene4():
    """Perdoai as nossas ofensas — amizade e perdão, de mãos dadas."""
    s = []
    for (x, y, sc, r) in [(120, 120, 1.1, -12), (880, 130, 1.2, 14), (230, 300, 0.8, 8), (790, 320, 0.75, -10), (360, 70, 0.6, 0), (640, 70, 0.6, 0)]:
        s.append(heart(x, y, sc, r))
    s.append(hill_ground(top=640))
    s.append(g(jesus("open"), 500, 650, 1.0))
    s.append(g(child("girl", "hands", "closed"), 405, 785, 0.98))
    s.append(g(child("boy", "hands", "closed"), 595, 785, 0.98))
    s.append(heart(500, 702, 1.25))
    s.append(g(dove(False), 170, 520, 0.7, flip=False))
    s.append(tree(905, 700, 0.85))
    s.append(flower(110, 790, 0.85) + tulip(220, 795, 0.85) + flower(780, 790, 0.85) + tulip(690, 795, 0.7))
    s.append(grass(320, 798) + grass(980, 798))
    return "".join(s)


def scene5():
    """E livrai-nos do mal. Amém — o Bom Pastor protege."""
    s = []
    s.append(moon(880, 110, 0.9))
    for (x, y, r) in [(720, 60, 16), (960, 260, 14), (60, 300, 16), (300, 190, 12), (700, 230, 12), (80, 70, 14)]:
        s.append(star(x, y, r))
    s.append(bubble_text("AMÉM", 230, 160, 130))
    s.append(hill_ground(top=630))
    s.append(g(jesus("hold", g(lamb(True), -14, -168, 0.85)), 500, 700, 1.05))
    s.append(g(child("girl", "pray", "closed"), 215, 770, 0.95))
    s.append(g(child("boy", "pray", "closed"), 790, 770, 0.95))
    s.append(g(lamb(True), 660, 800, 0.5))
    s.append(g(lamb(False), 930, 700, 0.5))
    s.append(flower(60, 790, 0.75) + tulip(380, 795, 0.7) + flower(960, 795, 0.7))
    s.append(grass(130, 798) + grass(980, 798))
    return "".join(s)


SCENES = [scene1, scene2, scene3, scene4, scene5]
