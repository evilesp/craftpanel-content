from pix import *

S = {}
def sprite(name):
    def deco(f): S[name] = f; return f
    return deco

@sprite('hydroklatka')
def _():
    c = Cv()
    pal = {'s':'#aab4c4','S':'#7d8799','b':'#2f8fe6','B':'#8fd8ff','w':'#ffffff'}
    rows = [
    "................",
    "......ssss......",
    "....ss....ss....",
    "...s........s...",
    "..ss........ss..",
    ".ssssssssssssss.",
    ".sBBBBwBBBBBBbs.",
    "..ssssssssssss..",
    "..sssssbsssssS..",
    "..ssssbBbssssS..",
    "..sssbBBBbsssS..",
    "...sssbBwbssS...",
    "...sssbbBbssS...",
    "...ssssbbbsSS...",
    "....sssssSSS....",
    "................"]
    c.ascii(rows, pal); return c

@sprite('buty_doskoki')
def _():
    c = Cv()
    pal = {'r':'#d63a3a','c':'#f2f2f2','S':'#4a4f5c','W':'#ffffff','w':'#9fd2ff','y':'#ffd23f'}
    rows = [
    "................",
    ".....cccc.......",
    ".WW..cccc.......",
    "WwWW.rrrr.......",
    "WWwWWrrrr.......",
    ".WWwWrrrr.......",
    "..WWWrrrr.......",
    "...W.rrrr.......",
    ".....rrrrr......",
    ".....rrrrrrr....",
    ".....rryrrrrrr..",
    ".....rrrrrrrrrr.",
    ".....SSSSSSSSSS.",
    ".....SSSSSSSSSS.",
    "................",
    "................"]
    c.ascii(rows, pal); return c

@sprite('laska_blyskawic')
def _():
    c = Cv()
    c.line(2,14,9,7,'#8a5a2b',1)
    c.line(3,14,10,7,'#6b4220',1)
    c.line(3,12,5,14,'#d9a21b',1)  # złota opaska
    c.ell(11,4.5,3.8,3.8,'#f6c92d')
    for (x,y) in [(11,1),(10,2),(11,3),(10,4),(12,4),(11,5),(11,6)]: c.px(x,y,'#ffffff',True)
    c.px(12,2,'#fff7a8',True); c.px(9,5,'#fff7a8',True)
    return c

@sprite('kilof_rudoszukacz')
def _():
    c = Cv()
    pal = {'h':'#c9d1dc','w':'#8a5a2b','c':'#35e0ff','W':'#ffffff'}
    rows = [
    "................",
    "....hhhhh.......",
    "..hhhhhhhhh.....",
    ".hhh....hhhh....",
    ".hc.....whhhh...",
    "........ww.hh...",
    ".......ww...hh..",
    "......ww....hh..",
    ".....ww.....h...",
    "....ww..........",
    "...ww...........",
    "..ww............",
    ".ww.............",
    ".w..............",
    "................",
    "................"]
    c.ascii(rows, pal)
    c.px(5,2,'#35e0ff'); c.px(7,2,'#35e0ff'); c.px(11,4,'#35e0ff'); 
    for (x,y) in [(13,1),(13,3),(12,2),(14,2)]: c.px(x,y,'#ffffff',True)
    c.px(13,2,'#35e0ff',True)
    return c

@sprite('miecz_wampira')
def _():
    c = Cv()
    c.line(14,1,7,8,'#b3162e',2)
    c.line(14,2,8,8,'#7a0c1e',1)
    c.line(13,1,7,7,'#ff6b7d',1)
    c.line(4,6,8,10,'#3b3f4c',1); c.line(5,6,9,10,'#6a7183',1)
    c.line(5,9,2,12,'#4a2b1c',1); c.line(6,9,3,12,'#5e3a26',1)
    c.px(1,13,'#e0243f',True); c.px(2,13,'#9c1530'); c.px(1,12,'#9c1530')
    c.px(12,5,'#ffffff',True)
    c.px(14,6,'#e0243f',True); c.px(14,7,'#e0243f',True); c.px(14,8,'#b3162e',True)
    return c

@sprite('luk_echa')
def _():
    c = Cv()
    c.arc(12,8,8.5,128,232,'#2ea39a'); c.arc(11,8,8.5,128,232,'#1b6f6b')
    c.line(7,2,7,14,'#e9f7f5',1)
    c.px(5,8,'#7a4f26'); c.px(4,8,'#7a4f26'); c.px(4,7,'#7a4f26'); c.px(4,9,'#7a4f26')
    for r,col in ((4.5,'#6df0e4'),(7,'#34c7bd'),(9.5,'#1e8e86')):
        c.arc(7,8,r,-38,38,col,True)
    c.px(3,3,'#0e3f3d'); c.px(3,13,'#0e3f3d')
    return c

@sprite('pierscien_niewidki')
def _():
    c = Cv()
    for y in range(16):
        for x in range(16):
            d = ((x-8)/5.2)**2+((y-9.5)/4.6)**2
            if 0.45 <= d <= 1.0:
                if y > 9 and (x+y) % 3 == 0: continue   # „znikający” dół obrączki
                c.px(x,y,'#e8b923')
    c.poly([(8,2),(11,4.5),(8,7.5),(5,4.5)],'#b55cf0')
    c.px(7,4,'#f0d4ff',True); c.px(8,3,'#ffffff',True)
    c.px(13,2,'#ffffff',True); c.px(2,13,'#d9b3ff',True); c.px(14,13,'#d9b3ff',True)
    return c

@sprite('rekawica_grawitacji')
def _():
    c = Cv()
    pal = {'f':'#4b5a78','m':'#8a96ad','p':'#b45cf5','k':'#2a3248'}
    rows = [
    "................",
    ".......ff.......",
    "....ff.ff.ff....",
    "....ff.ff.ff....",
    "....ff.ff.ff....",
    "....ffkffkff....",
    "..f.ffffffff....",
    ".ff.ffffffff....",
    ".fffffffffff....",
    "..ffffffffff....",
    "...fffffffff....",
    "....mmmmmmmm....",
    "....mmppppmm....",
    "....mmppppmm....",
    "....mmmmmmmm....",
    "................"]
    c.ascii(rows, pal)
    for (x,y) in [(2,2),(13,3),(14,7),(1,10),(13,12)]: c.px(x,y,'#e0b8ff',True)
    for (x,y) in [(3,1),(14,5),(2,6)]: c.px(x,y,'#b45cf5',True)
    return c

@sprite('plecak_odrzutowy')
def _():
    c = Cv()
    c.rect(2,1,6,11,'#9aa5b8'); c.rect(9,1,13,11,'#9aa5b8')
    c.rect(2,3,6,4,'#d63a3a'); c.rect(9,3,13,4,'#d63a3a')
    c.rect(6,6,9,8,'#5b6578')
    c.rect(3,12,5,13,'#4a4f5c'); c.rect(10,12,12,13,'#4a4f5c')
    c.px(4,14,'#ff9a1f'); c.px(11,14,'#ff9a1f'); c.px(4,15,'#ffd23f',True); c.px(11,15,'#ffd23f',True)
    c.px(3,14,'#ff6a00'); c.px(5,14,'#ff6a00'); c.px(10,14,'#ff6a00'); c.px(12,14,'#ff6a00')
    c.px(3,6,'#ffffff',True); c.px(10,6,'#ffffff',True)
    c.rect(7,0,8,1,'#e8b923')
    return c

@sprite('mlot_sejsmiczny')
def _():
    c = Cv()
    c.line(3,14,9,7,'#8a5a2b',2)
    c.rect(6,1,14,6,'#7f8794')
    c.rect(6,1,14,2,'#a4adba')
    c.rect(6,5,14,6,'#5d6470')
    c.rect(5,2,5,5,'#4a505b'); c.rect(15,2,15,5,'#4a505b')
    for (x,y) in [(8,3),(9,4),(10,4),(11,3),(12,4),(12,5),(13,5)]: c.px(x,y,'#ffb02e',True)
    c.px(10,3,'#fff1b3',True)
    c.px(2,15,'#ffb02e',True); c.px(1,14,'#ffb02e',True)
    return c

@sprite('kompas_smierci')
def _():
    c = Cv()
    c.ell(8,8,6.6,6.6,'#c9ced8')
    c.ell(8,8,5.2,5.2,'#232a3c',True)
    c.ell(8,8,5.2,5.2,'#2b3350',True,ring=0.3)
    c.line(8,8,12,4,'#ff3b4e',1,True); c.px(11,5,'#ff7b88',True); c.px(12,4,'#ffb3bb',True)
    c.line(8,8,5,11,'#e8ecf5',1,True)
    # czaszka
    for (x,y) in [(7,7),(8,7),(9,7),(7,8),(9,8),(7,9),(8,9),(9,9)]: pass
    c.px(8,8,'#ffffff',True)
    c.px(8,1,'#e8b923'); c.px(8,14,'#6e7690'); c.px(1,8,'#6e7690'); c.px(14,8,'#6e7690')
    return c

@sprite('lampion_duchow')
def _():
    c = Cv()
    pal = {'k':'#59606f','g':'#8f98aa','f':'#6ff6ff','F':'#e6ffff','b':'#2c3a55'}
    rows = [
    "................",
    "......kkkk......",
    ".....k....k.....",
    ".....k....k.....",
    "....kkkkkkkk....",
    "....gbffffbg....",
    "....gbfFFfbg....",
    "....gfFFFFfg....",
    "....gfFbbFfg....",
    "....gbfFFfbg....",
    "....gbbffbbg....",
    "....kkkkkkkk....",
    ".....kkkkkk.....",
    "................",
    "................",
    "................"]
    c.ascii(rows, pal)
    for (x,y) in [(2,6),(13,5),(3,10),(12,10),(7,13),(9,14)]: c.px(x,y,'#9dfbff',True)
    c.px(7,8,'#1b2a40',True); c.px(9,8,'#1b2a40',True)
    return c

@sprite('topor_drwala')
def _():
    c = Cv()
    pal = {'h':'#c9d1dc','w':'#8a5a2b','d':'#6d7684'}
    rows = [
    "................",
    "......hhh.......",
    ".....hhhhh......",
    "....hhhhhhw.....",
    "...hhhhhhhww....",
    "...hhhhhhdww....",
    "....hhhhd.ww....",
    ".....hdd...ww...",
    ".........ww.....",
    "........ww......",
    ".......ww.......",
    "......ww........",
    ".....ww.........",
    "....ww..........",
    "...ww...........",
    "................"]
    c.ascii(rows, pal)
    c.line(4,5,7,2,'#ffffff',1,True)
    c.px(12,10,'#3fa34d'); c.px(13,9,'#3fa34d'); c.px(12,9,'#2b7a38')   # listek
    return c

@sprite('puszka_nurka')
def _():
    c = Cv()
    c.rect(5,3,10,13,'#2b9fd0'); c.ell(7.5,3.5,2.9,1.8,'#2b9fd0'); c.ell(7.5,13,2.9,1.8,'#2b9fd0')
    c.rect(5,6,10,7,'#e9f2f7'); c.rect(5,11,10,11,'#e9f2f7')
    c.rect(7,0,8,2,'#e8b923'); c.px(9,1,'#e8b923'); c.px(10,1,'#e8b923')
    c.px(6,9,'#ffffff',True); c.px(7,9,'#ffffff',True); c.px(8,9,'#ffffff',True); c.px(9,10,'#ffffff',True)
    for (x,y) in [(12,6),(13,4),(12,2),(14,8),(2,10)]: c.px(x,y,'#bfeaff',True)
    for (x,y) in [(13,4),(12,2)]: c.px(x+1,y,'#7fd0f5',True)
    return c

@sprite('rozdzka_lodu')
def _():
    c = Cv()
    c.line(2,14,9,7,'#9ad0f0',1)
    c.line(3,14,10,7,'#6fa6cc',1)
    c.poly([(11.5,0.5),(14.5,4),(11.5,7.5),(8.5,4)],'#bff3ff')
    c.line(11,2,11,6,'#ffffff',1,True); c.line(9,4,13,4,'#ffffff',1,True)
    c.px(14,0,'#ffffff',True); c.px(15,1,'#d9faff',True); c.px(6,5,'#d9faff',True); c.px(4,9,'#ffffff',True)
    return c

@sprite('trojzab_burzy')
def _():
    c = Cv()
    c.line(2,14,9,7,'#2a8f8a',1)
    c.line(3,14,10,7,'#1b6460',1)
    c.line(9,7,13,3,'#e8b923',1)
    c.line(8,5,11,2,'#e8b923',1)  # zęby
    c.line(10,9,14,6,'#e8b923',1)
    c.px(11,0,'#e8b923'); c.px(14,5,'#e8b923'); c.px(7,5,'#e8b923')
    c.poly([(13,0),(14.5,0),(12,3.5),(13.5,3.5),(10,8)],'#fff25e', True)
    c.px(2,12,'#fff25e',True); c.px(5,2,'#fff25e',True)
    return c

@sprite('tarcza_odbijajaca')
def _():
    c = Cv()
    widths = [12,12,12,12,12,12,12,11,10,8,6,4,2]
    for i,w in enumerate(widths):
        x0 = 8 - w//2
        c.rect(x0, 1+i, x0+w-1, 1+i, '#aeb8c8')
    c.ell(8,6,3.6,3.6,'#46c6ff'); 
    c.ell(8,6,3.6,3.6,'#46c6ff')
    c.px(7,5,'#ffffff',True); c.px(8,4,'#ffffff',True); c.px(6,6,'#d9f6ff',True)
    c.line(2,2,13,2,'#e8b923',1); c.line(2,2,2,7,'#e8b923',1); c.line(13,2,13,7,'#e8b923',1)
    c.px(12,10,'#ff5a5a',True); c.px(13,11,'#ff5a5a',True); c.px(14,12,'#ff5a5a',True)
    return c

@sprite('koszyk_zbieracz')
def _():
    c = Cv()
    c.arc(8,6,5.5,180,360,'#7a4f26')
    c.poly([(2,7),(14,7),(12,14),(4,14)],'#c78c4a')
    for y in (9,12):
        c.rect(3 if y==9 else 4, y, 12 if y==9 else 11, y, '#8b5a2b')
    for x in (5,8,11):
        c.line(x,7,x-1 if x<8 else x+1,14,'#8b5a2b',1)
    c.ell(6,6,2,2,'#e53935'); c.ell(10,6,2,2,'#7ecb3f'); c.px(8,5,'#f6c92d'); c.px(9,5,'#f6c92d')
    c.px(5,5,'#ffffff',True); c.px(9,5,'#e9ffd6',True)
    c.px(6,3,'#35e0ff',True); c.px(11,3,'#35e0ff',True); c.px(8,2,'#bff5ff',True)
    return c

@sprite('buty_wodne')
def _():
    c = Cv()
    pal = {'b':'#2f8fe6','c':'#e6f6ff','S':'#33415c','B':'#8fd8ff'}
    rows = [
    "................",
    "................",
    ".....cccc.......",
    ".....cccc.......",
    ".....bbbb.......",
    ".....bBBb.......",
    ".....bbbb.......",
    ".....bbbb.......",
    ".....bbbbb......",
    ".....bbbbbbb....",
    ".....bbbbbbbbb..",
    ".....bbbbbbbbbb.",
    ".....SSSSSSSSSS.",
    ".....SSSSSSSSSS.",
    "................",
    "................"]
    c.ascii(rows, pal)
    for (x,y) in [(1,14),(2,13),(3,14),(4,15),(6,15),(7,14),(9,15),(10,14),(12,15),(13,14),(14,15)]: c.px(x,y,'#8fd8ff',True)
    c.px(7,11,'#8fd8ff'); c.px(9,10,'#8fd8ff'); c.px(11,11,'#8fd8ff')
    return c

@sprite('dzwonek_przywolania')
def _():
    c = Cv()
    c.poly([(8,2),(11,4),(12,9),(14,12),(2,12),(4,9),(5,4)],'#f2c230')
    c.rect(3,12,13,13,'#c99a10')
    c.rect(7,0,8,2,'#b88a10')
    c.ell(8,14,1.6,1.4,'#7a5a10')
    c.line(6,4,5,10,'#fff2a8',1,True); c.px(6,3,'#ffffff',True)
    c.line(9,5,10,9,'#b7870d',1)
    for (x,y) in [(0,6),(1,8),(15,6),(14,8)]: c.px(x,y,'#ffffff',True)
    c.px(0,10,'#ffe58a',True); c.px(15,10,'#ffe58a',True)
    return c
