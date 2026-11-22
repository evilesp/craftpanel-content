"""Przerysowane tekstury (v2) – nadpisują wpisy z sprites.py. Spójna paleta: stal #c9d1dc/#8791a3, drewno #8a5a2b, akcent per item;
jasny obrys od lewej-góry (auto), ciemny od prawej-dołu (auto), ciemny kontur (auto)."""
from pix import *
from sprites import S, sprite

def _ascii(rows, pal):
    for r in rows: assert len(r) == 16, (len(r), r)
    assert len(rows) == 16, len(rows)
    c = Cv(); c.ascii(rows, pal); return c

@sprite('wiadro_ratunku')
def _():
    pal = {'u':'#6f7b90','s':'#c9d1dc','t':'#9aa6b8','w':'#2f8fe6','W':'#a8e4ff','x':'#ffffff','r':'#e23b3b','R':'#ff8a8a','b':'#1d6fd1'}
    return _ascii([
    "................",
    ".....uuuuuu.....",
    "...uu......uu...",
    "..u..........u..",
    "..u..........u..",
    ".ssssssssssssss.",
    ".sWWWxWWWWbbWws.",
    "..tswwwwwwwwsu..",
    "..tsrrrxxrrrsu..",
    "..tsrxxxxxxrsu..",
    "..tsrrrxxrrrsu..",
    "..tssssssssssu..",
    "...tssssssssu...",
    "...tssssssssu...",
    "....uuuuuuuu....",
    "................"], pal)

@sprite('plecak_odrzutowy')
def _():
    pal = {'t':'#b8c2d0','w':'#eef3fa','R':'#d9382f','k':'#3b3f4a','c':'#5b616f','o':'#ff8a1f','y':'#ffd84a','Y':'#fff3a8','h':'#ffcf3a'}
    return _ascii([
    "................",
    "..RRRRR..RRRRR..",
    "..RRRRR..RRRRR..",
    "..wtttt..wtttt..",
    "..wtttt..wtttt..",
    ".cccccccccccccc.",
    "..wtttt..wtttt..",
    "..wtttt..wtttt..",
    "..hhhhh..hhhhh..",
    "..wtttt..wtttt..",
    "..wtttt..wtttt..",
    "...kkk....kkk...",
    "...ooo....ooo...",
    "...oYo....oYo...",
    "....y......y....",
    ".....y....y....."], pal)

@sprite('lampion_duchow')
def _():
    pal = {'k':'#59627a','d':'#434b60','g':'#2aa3bd','G':'#9be9fb','w':'#7ae8ff','W':'#ffffff','c':'#9ff3ff'}
    c = _ascii([
    "................",
    "......kkkk......",
    ".....k....k.....",
    "....dddddddd....",
    "...dddddddddd...",
    "....gGGGGGGg....",
    "....gGGwwGGg....",
    "....gGwWWwGg....",
    "....gGwWWwGg....",
    "....gGGwwGGg....",
    "....gGGGGGGg....",
    "...dddddddddd...",
    "....dddddddd....",
    ".....d....d.....",
    "................",
    "................"], pal)
    for x, y in ((1,6),(14,8),(2,12),(13,4),(12,13)): c.px(x, y, '#9ff3ff', True)
    return c

@sprite('tarcza_odbijajaca')
def _():
    pal = {'e':'#d7dde8','B':'#3b82f6','w':'#a9ccff','g':'#f5c542','G':'#fff0a0','W':'#ffffff','d':'#1e4fb8'}
    return _ascii([
    "................",
    "..eeeeeeeeeeee..",
    "..eBBBBBBBBBBe..",
    "..eBwWBBBBBBBe..",
    "..eBwBBBggBBBe..",
    "..eBBBBgGgBBBe..",
    "..eBBBBBggBBde..",
    "..eBBBBBBBBBde..",
    "...eBBBBBBBde...",
    "...eBBBBBBdde...",
    "....eBBBBdde....",
    "....eeBBdeee....",
    ".....eeddee.....",
    "......eeee......",
    ".......ee.......",
    "................"], pal)

@sprite('rekawica_grawitacji')
def _():
    pal = {'g':'#6d5fb8','G':'#8f84dd','d':'#4a3f8c','p':'#c084fc','P':'#f0d4ff','k':'#2d2a55','y':'#ffd84a'}
    c = _ascii([
    "................",
    "..gg.gg.gg.gg...",
    "..gG.gG.gG.gG...",
    "..gG.gG.gG.gG...",
    "..ggggggggggg...",
    ".ggGGGGGGGGGgg..",
    "gggGGGGGGGGGgg..",
    "gGgGGGppGGGGgg..",
    "ggggGpPPpGGggg..",
    ".gggGpPPpGGgg...",
    "..ggGGppGGGgg...",
    "..gggggggggg....",
    "...kkkkkkkkk....",
    "...kkkkkkkkk....",
    "...kkkkkkkkk....",
    "................"], pal)
    for x, y in ((14,3),(1,2),(14,9),(0,12),(12,0)): c.px(x, y, '#d8b4fe', True)
    return c

@sprite('luk_echa')
def _():
    c = Cv()
    # echo: dwie jasne strzały-duchy (krótsze, wyżej i niżej)
    c.line(2, 5, 9, 5, '#7ff0dc', 1, True); c.line(2, 11, 9, 11, '#7ff0dc', 1, True)
    c.px(1, 5, '#ffffff', True); c.px(1, 11, '#ffffff', True)
    # łuk "(" wypukły w lewo + cięciwa
    c.arc(14, 8, 7.5, 95, 265, '#1f9d8b')
    c.arc(14, 8, 6.5, 100, 260, '#34d1ba')
    c.line(13, 1, 13, 15, '#e8f1f0', 1, True)
    # strzała główna (grot po lewej)
    c.line(3, 8, 13, 8, '#a37b4a', 1)
    c.px(1, 8, '#e8edf5'); c.px(2, 8, '#e8edf5'); c.px(2, 7, '#c9d1dc'); c.px(2, 9, '#c9d1dc'); c.px(0, 8, '#ffffff', True)
    c.px(13, 7, '#f5c542'); c.px(14, 7, '#f5c542'); c.px(14, 9, '#f5c542'); c.px(13, 9, '#f5c542')
    return c

@sprite('miecz_wampira')
def _():
    c = Cv()
    c.line(14, 1, 6, 9, '#b3122e', 2)
    c.line(14, 2, 7, 9, '#ff5c78', 1, True)
    c.px(15, 0, '#ffd0d8'); c.px(15, 1, '#ff5c78')
    # jelec
    c.line(4, 7, 9, 12, '#3a0d17', 1); c.line(5, 7, 10, 12, '#6e1427', 1)
    c.px(3, 6, '#2a0a12'); c.px(10, 13, '#2a0a12')
    # rękojeść i głowica
    c.line(4, 10, 2, 12, '#5a3b24', 1); c.line(5, 10, 3, 12, '#3f2917', 1)
    c.px(1, 13, '#e11d48'); c.px(1, 14, '#e11d48'); c.px(2, 13, '#ff5c78'); c.px(0, 14, '#9b1230')
    # kropla krwi
    c.px(10, 11, '#e11d48', True); c.px(10, 12, '#9b1230', True)
    return c

@sprite('trojzab_burzy')
def _():
    c = Cv()
    c.line(1, 15, 9, 7, '#2a8f9e', 1); c.line(2, 15, 10, 7, '#1b6674', 1)
    c.line(6, 4, 12, 10, '#d9c23a', 1); c.line(7, 4, 13, 10, '#b8a12a', 1)
    c.line(6, 4, 9, 1, '#fff27a', 1); c.line(9, 7, 14, 2, '#fff27a', 1); c.line(12, 10, 15, 7, '#fff27a', 1)
    c.px(9, 0, '#ffffff'); c.px(15, 1, '#ffffff'); c.px(15, 6, '#ffffff')
    # błyskawica
    for x, y in ((2,1),(3,2),(2,3),(3,4),(4,5)): c.px(x, y, '#7df3ff', True)
    c.px(1, 8, '#7df3ff', True); c.px(2, 9, '#ffffff', True); c.px(14, 13, '#7df3ff', True); c.px(13, 14, '#ffffff', True)
    return c

@sprite('topor_drwala')
def _():
    c = Cv()
    c.line(2, 14, 10, 6, '#8a5a2b', 1); c.line(3, 14, 11, 6, '#6b4220', 1)
    c.line(3, 11, 5, 13, '#d9a21b', 1)  # opaska
    # głowica (ostrze po prawej-dole od osadzenia)
    c.poly([(8,3),(12,1),(15,4),(15,9),(12,11),(9,8)], '#8f9bb0')
    c.poly([(9,3),(12,2),(14,4),(13,5),(10,6)], '#c9d1dc')
    c.line(13, 5, 14, 9, '#5d6a80', 1, True)
    c.px(13, 3, '#ffffff', True); c.px(12, 2, '#ffffff', True); c.px(14, 6, '#e6ecf5', True)
    return c
