"""Mini-biblioteka pixel-artu 16x16: prymitywy + automatyczne cieniowanie i obrys."""
from PIL import Image
import math

def hexc(h):
    h = h.lstrip('#'); return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16))
def mix(c, t, f):  # f 0..1 w kierunku t
    return tuple(int(round(c[i]*(1-f)+t[i]*f)) for i in range(3))
def lighten(c, f=0.28): return mix(c, (255,255,255), f)
def darken(c, f=0.30): return mix(c, (0,0,0), f)

class Cv:
    def __init__(self): self.p = {}  # (x,y) -> (rgb, fixed)
    def px(self, x, y, c, fixed=False):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < 16 and 0 <= y < 16: self.p[(x,y)] = (hexc(c) if isinstance(c,str) else c, fixed)
    def erase(self, x, y): self.p.pop((int(x),int(y)), None)
    def rect(self, x0,y0,x1,y1,c,fixed=False):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): self.px(x,y,c,fixed)
    def line(self, x0,y0,x1,y1,c,w=1,fixed=False):
        n = max(abs(x1-x0),abs(y1-y0),1)
        for i in range(n+1):
            x = x0+(x1-x0)*i/n; y = y0+(y1-y0)*i/n
            for k in range(w): self.px(x+k,y,c,fixed)
    def ell(self, cx,cy,rx,ry,c,fixed=False,ring=None):
        for y in range(16):
            for x in range(16):
                d = ((x-cx)/rx)**2+((y-cy)/ry)**2
                if d <= 1.0 and (ring is None or d >= ring): self.px(x,y,c,fixed)
    def arc(self, cx,cy,r,a0,a1,c,fixed=False):
        steps = 80
        for i in range(steps+1):
            a = math.radians(a0+(a1-a0)*i/steps)
            self.px(cx+r*math.cos(a), cy+r*math.sin(a), c, fixed)
    def poly(self, pts, c, fixed=False):
        for y in range(16):
            for x in range(16):
                inside=False; j=len(pts)-1
                for i in range(len(pts)):
                    xi,yi=pts[i]; xj,yj=pts[j]
                    if ((yi>y+0.01)!=(yj>y+0.01)) and (x < (xj-xi)*(y+0.01-yi)/(yj-yi)+xi): inside = not inside
                    j=i
                if inside: self.px(x,y,c,fixed)
    def ascii(self, rows, pal, ox=0, oy=0):
        for y,row in enumerate(rows):
            for x,ch in enumerate(row):
                if ch == '.' or ch == ' ': continue
                v = pal[ch]
                fixed = ch.isupper() and isinstance(v, tuple) and v[0] == '!'
                if isinstance(v, tuple): v = v[1]
                self.px(x+ox,y+oy,v,fixed)

    def render(self, shade=True, outline=True):
        img = Image.new('RGBA',(16,16),(0,0,0,0))
        o = img.load()
        opaque = lambda x,y: (x,y) in self.p
        for (x,y),(c,fixed) in self.p.items():
            col = c
            if shade and not fixed:
                l = not opaque(x-1,y) or not opaque(x,y-1)
                d = not opaque(x+1,y) or not opaque(x,y+1)
                if l and not d: col = lighten(c, 0.30)
                elif d and not l: col = darken(c, 0.22)
            o[x,y] = col+(255,)
        if outline:
            for y in range(16):
                for x in range(16):
                    if (x,y) in self.p: continue
                    ns = [self.p[(x+dx,y+dy)][0] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if (x+dx,y+dy) in self.p]
                    if ns:
                        avg = tuple(sum(n[i] for n in ns)//len(ns) for i in range(3))
                        o[x,y] = darken(avg, 0.62)+(255,)
        return img
