#!/usr/bin/env python3
"""Generator druga paczka itemów (20 nowych): tekstury 16x16 (rysowane prymitywami z pix.py), item.json i scalenie items/index.json.
Nie nadpisuje build.py – bezpieczne scalanie: czyta index.json tuż przed zapisem, podmienia tylko własne id, zapis atomowy.
Użycie: python3 content-repo/tools/build2.py [id …]   (wymaga Pillow)
Nowe akcje mocy (hak, miotła, tymczasowe bloki, leczenie obszarowe, żniwa, kopanie żył, zwój powrotu, kompas portali):
plugin/…/items/ItemActions2.java."""
import json, os, sys, re, datetime, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pix import Cv

ROOT = os.path.join(os.path.dirname(HERE), 'items')
AUTHOR = 'evilesp'
TRIG = {'right_click': 'PPM', 'swap_hand': 'F', 'sneak_x3': 'Kucnij 3×', 'fall': 'Spadek', 'jump': 'Skok', 'hit_entity': 'Uderzenie',
        'damaged': 'Gdy dostajesz obrażenia', 'passive': 'Pasywnie', 'block_break': 'Ścinanie', 'shoot_bow': 'Strzał', 'projectile_land': 'Trafienie pocisku',
        'kill_entity': 'Zabójstwo', 'sneak': 'Kucnięcie', 'item_held': 'Wzięcie do ręki'}


def A(trigger, name, desc, actions, slot=None, cooldown=0, cost=None, conditions=None, cancel=False, message=None, interval=None):
    a = {'name': name, 'desc': desc, 'trigger': trigger}
    if slot: a['slot'] = slot
    if cooldown: a['cooldown'] = cooldown
    if interval: a['interval'] = interval
    if conditions: a['conditions'] = conditions
    if cost: a['cost'] = cost
    if cancel: a['cancel'] = True
    if message: a['message'] = message
    a['actions'] = actions
    return a


def P(particle, count=20, spread=0.4, speed=0.05, **kw): return dict({'type': 'particle', 'particle': particle, 'count': count, 'spread': spread, 'speed': speed}, **kw)
def SND(s, v=1.0, p=1.0, **kw): return dict({'type': 'sound', 'sound': s, 'volume': v, 'pitch': p}, **kw)


ITEMS = []
TEX = {}


def item(id, name, material, category, desc, lore, abilities, **kw):
    ITEMS.append(dict(id=id, name=name, material=material, category=category, desc=desc, lore=lore, abilities=abilities, **kw))


def tex(id):
    def deco(fn):
        TEX[id] = fn
        return fn
    return deco


# ============================================================ itemy

item('miecz_plomieni', '<gradient:#ff7a1a:#ff2d2d>Miecz płomieni</gradient>', 'DIAMOND_SWORD', 'walka',
     'Ostrze, które podpala wrogów. Ognista fala wokół Ciebie pali wszystkich w pobliżu.',
     ['<gray>Trafiony wróg płonie przez kilka sekund.', '<gray>PPM: ognista fala (obszar 4 bloki).'],
     [A('hit_entity', 'Płomień', 'Podpala trafionego potwora na 5 s', [{'type': 'set_fire', 'target': 'target', 'seconds': 5}, P('flame', 15, 0.3, 0.02, at='target', offset_y=1), SND('item.firecharge.use', 0.6, 1.2, at='target')]),
      A('right_click', 'Ognista fala', 'Rani i podpala potwory w promieniu 4 bloków (gracze bezpieczni)',
        [{'type': 'damage', 'target': 'area', 'radius': 4, 'amount': 6, 'at': 'self'}, {'type': 'set_fire', 'target': 'area', 'radius': 4, 'seconds': 6, 'at': 'self'},
         P('flame', 80, 1.4, 0.08, at='eye'), SND('entity.blaze.shoot', 0.9, 0.8)],
        cooldown=10, cost={'hunger': 2}, cancel=True, message='<gold>🔥 Ognista fala!')],
     model_type='handheld', glint=True, max_stack=1, attributes=[{'attribute': 'attack_damage', 'amount': 1, 'operation': 'add_value', 'slot': 'mainhand'}])

item('luk_wybuchowy', '<gradient:#ffb020:#c81e1e>Łuk wybuchowy</gradient>', 'BOW', 'walka',
     'Strzały wybuchają w miejscu trafienia. Ranią potwory, ale nie niszczą bloków ani nie krzywdzą graczy.',
     ['<gray>Każda strzała wybucha przy trafieniu.', '<gray>Wybuch nie niszczy terenu.'],
     [A('projectile_land', 'Wybuch strzały', 'Wybuch o promieniu 3 bloków – tylko obrażenia, bez niszczenia bloków',
        [{'type': 'explosion', 'radius': 3, 'amount': 8, 'knockback': 1.2}, P('explosion', 2, 0.3, 0.0, at='hit'), SND('entity.generic.explode', 0.7, 1.3, at='hit')])],
     model_type='handheld', glint=True, max_stack=1)

item('rozdzka_teleportacji', '<gradient:#c084fc:#60a5fa>Różdżka teleportacji</gradient>', 'END_ROD', 'magia',
     'Skok w miejsce, na które patrzysz. Zwykły PPM – daleki skok, kucnięcie + PPM – krótki.',
     ['<gray>PPM: teleport na 12 bloków w kierunku wzroku.', '<gray>Kucnij + PPM: krótki skok (5 bloków).'],
     [A('right_click', 'Teleport', 'Teleport do 12 bloków w kierunku wzroku (przez powietrze, nie przez ściany)', [{'type': 'teleport_forward', 'distance': 12}],
        cooldown=4, cost={'hunger': 1}, conditions={'sneaking': False}, cancel=True),
      A('right_click', 'Krótki skok', 'Teleport na 5 bloków', [{'type': 'teleport_forward', 'distance': 5}],
        cooldown=1.5, conditions={'sneaking': True}, cancel=True)],
     glint=True, max_stack=1)

item('hak_linowy', '<gradient:#d6d3d1:#78716c>Hak linowy</gradient>', 'FISHING_ROD', 'mobilność',
     'Hak zaczepia się o ścianę lub stwora i ciągnie Cię ku niemu. Zwiedzanie jaskiń bez schodów.',
     ['<gray>PPM: wystrzel hak (do 24 bloków).', '<gray>Trafiony stwór zostaje przyciągnięty do Ciebie.'],
     [A('right_click', 'Hak', 'Haczyk do 24 bloków: ciągnie gracza do bloku lub stwora do gracza', [{'type': 'grapple', 'range': 24, 'speed': 1.5}, P('crit', 10, 0.2, 0.1, at='eye')],
        cooldown=1.5, cost={'durability': 1}, cancel=True)],
     max_stack=1)

item('buty_nieba', '<gradient:#7dd3fc:#e0f2fe>Buty nieba</gradient>', 'LEATHER_BOOTS', 'mobilność',
     'Lekkie buty z lotnymi skrzydełkami: w powietrzu kucnij, by odbić się w górę. Upadki z wysoka nie bolą.',
     ['<gray>W powietrzu kucnij – podskok nieba.', '<gray>Chronią przed obrażeniami od upadku.'],
     [A('sneak', 'Podskok nieba', 'W powietrzu: odbicie w górę i lekko do przodu', [{'type': 'velocity', 'up': 0.85, 'forward': 0.3, 'flat': True, 'mode': 'set'}, P('cloud', 14, 0.3, 0.03, at='feet'), SND('entity.bat.takeoff', 0.7, 1.5)],
        slot='armor', cooldown=2.5, cost={'hunger': 1}, conditions={'in_air': True}),
      A('damaged', 'Miękkie lądowanie', 'Brak obrażeń od upadku', [{'type': 'cancel_damage', 'percent': 100}, P('cloud', 10, 0.3, 0.02, at='feet')],
        slot='armor', conditions={'damage_cause': ['FALL']})],
     unbreakable=True, glint=True, hide=['attributes', 'unbreakable'])

item('kula_sniezna', '<gradient:#e0f2fe:#7dd3fc>Kula śnieżna</gradient>', 'SNOWBALL', 'walka',
     'Śnieżka, która rozpryskuje się w puch: trafia wszystko w małym obszarze.',
     ['<gray>PPM: rzuć śnieżką.', '<gray>Po trafieniu rani potwory wokół.'],
     [A('right_click', 'Rzut', 'Śnieżka – po trafieniu niewielki wybuch puchu', [{'type': 'summon_projectile', 'projectile': 'snowball', 'speed': 1.6, 'trail': 'snowflake',
        'on_land': [{'type': 'damage', 'target': 'area', 'radius': 2.5, 'amount': 3, 'at': 'hit'}, P('snowflake', 30, 0.8, 0.1, at='hit'), SND('entity.snow_golem.death', 0.6, 1.4, at='hit')]}],
        cooldown=1.5, cost={'hunger': 1}, cancel=True)],
     max_stack=16)

item('miotla', '<gradient:#a16207:#facc15>Miotła</gradient>', 'STICK', 'mobilność',
     'Stara miotła z bardzo dobrym wiatrem. Na chwilę pozwala latać.',
     ['<gray>PPM: wzbij się na 25 sekund.', '<gray>Lot kończy się sam; zawsze możesz spaść.'],
     [A('right_click', 'Lot na miotle', 'Lot przez 25 s (sterujesz jak w trybie lotu)', [{'type': 'broom', 'seconds': 25, 'speed': 0.08}],
        cooldown=30, cost={'hunger': 2}, cancel=True, message='<yellow>🧹 Wzbijasz się w powietrze!')],
     model_type='handheld', max_stack=1)

item('kosa_zniwiarza', '<gradient:#a3e635:#4d7c0f>Kosa żniwiarza</gradient>', 'IRON_HOE', 'narzędzia',
     'Szeroki zamach rani wszystko przed Tobą, a PPM zbiera dojrzałe rośliny z pola.',
     ['<gray>Uderzenie: zamach w promieniu 3 bloków.', '<gray>PPM: zbiór dojrzałych upraw (promień 3).'],
     [A('hit_entity', 'Zamach', 'Zamach w promieniu 3 bloków wokół Ciebie', [{'type': 'damage', 'target': 'area', 'radius': 3, 'amount': 3, 'at': 'self'}, P('sweep_attack', 1, 0.2, 0.0, at='self', offset_y=1)]),
      A('right_click', 'Żniwa', 'Zbiera i sadzi od nowa dojrzałe uprawy w promieniu 3 bloków', [{'type': 'harvest_crops', 'radius': 3}],
        cooldown=1, cancel=True)],
     model_type='handheld', glint=False, max_stack=1)

item('totem_zycia', '<gradient:#34d399:#eab308>Totem życia</gradient>', 'TOTEM_OF_UNDYING', 'przetrwanie',
     'Trzymany w drugiej ręce. Gdy zdrowie spada nisko, ratuje Cię leczeniem i regeneracją.',
     ['<gray>Trzymaj w drugiej ręce.', '<gray>Działa, gdy zdrowie spadnie poniżej 4 ❤.'],
     [A('damaged', 'Ratunek', 'Poniżej 4 ❤: leczenie 3 ❤ i regeneracja przez 6 s (co 90 s)',
        [{'type': 'heal', 'amount': 6}, {'type': 'potion_effect', 'effect': 'regeneration', 'seconds': 6, 'amplifier': 1},
         P('totem_of_undying', 40, 0.5, 0.2, at='self', offset_y=1), SND('item.totem.use', 0.8, 1.0)],
        slot='offhand', cooldown=90, conditions={'health_below': 8}, message='<green>✚ Totem życia ratuje Cię!')],
     glint=True, max_stack=1)

item('mur_lodu', '<gradient:#bae6fd:#38bdf8>Mur lodu</gradient>', 'BLUE_ICE', 'magia',
     'Stawia przed Tobą lodową ścianę, która po kilkunastu sekundach znika bez śladu.',
     ['<gray>PPM: lodowa ściana 5×3 przed Tobą.', '<gray>Stawia tylko w puste miejsca i sama znika.'],
     [A('right_click', 'Mur', 'Lodowa ściana (5×3, 12 s) w powietrze przed Tobą – znika sama', [{'type': 'temp_blocks', 'block': 'PACKED_ICE', 'width': 5, 'height': 3, 'distance': 3, 'seconds': 12},
        P('snowflake', 20, 0.5, 0.05, at='feet')],
        cooldown=10, cost={'hunger': 2}, cancel=True)],
     glint=True, max_stack=1)

item('rozdzka_leczenia', '<gradient:#86efac:#f0fdf4>Różdżka leczenia</gradient>', 'AMETHYST_SHARD', 'przetrwanie',
     'Zielony krąg leczy Ciebie i graczy w pobliżu. Wrogowie zostają nietknięci.',
     ['<gray>PPM: krąg leczenia (promień 6 bloków).', '<gray>Leczy 2 ❤ i daje regenerację 5 s.'],
     [A('right_click', 'Krąg leczenia', 'Leczy graczy w promieniu 6 bloków (2 ❤ + regeneracja 5 s)', [{'type': 'heal_area', 'radius': 6, 'amount': 4, 'regeneration_seconds': 5}],
        cooldown=20, cost={'hunger': 2}, cancel=True, message='<green>✚ Krąg leczenia!')],
     glint=True, max_stack=1)

item('sztylet_cienia', '<gradient:#6b21a8:#1e1b4b>Sztylet cienia</gradient>', 'NETHERITE_SWORD', 'walka',
     'Cios z ukrycia zadaje dodatkowe obrażenia; kucnięcie + PPM rozpływa w cieniu na kilka sekund.',
     ['<gray>Kucnięty cios: dodatkowe obrażenia.', '<gray>Kucnij + PPM: cień i szybki wypad.'],
     [A('hit_entity', 'Cios z ukrycia', 'Kucnięty cios zadaje +5 obrażeń', [{'type': 'damage', 'target': 'target', 'amount': 5}, P('smoke', 12, 0.3, 0.02, at='target', offset_y=1)],
        conditions={'sneaking': True}),
      A('right_click', 'Cień', 'Niewidzialność na 6 s i szybki wypad w przód', [{'type': 'potion_effect', 'effect': 'invisibility', 'seconds': 6},
        {'type': 'velocity', 'forward': 1.2, 'up': 0.1, 'flat': True, 'mode': 'set'}, P('large_smoke', 30, 0.6, 0.05, at='feet'), SND('entity.enderman.teleport', 0.6, 1.6)],
        cooldown=14, cost={'hunger': 2}, conditions={'sneaking': True}, cancel=True)],
     model_type='handheld', glint=True, max_stack=1, hide=['attributes'])

item('laska_wiatru', '<gradient:#5eead4:#e0f2fe>Laska wiatru</gradient>', 'BREEZE_ROD', 'magia',
     'Wypuszcza ładunek wiatru, który odpycha i unosi cele. Idealna do strącania wrogów z klifów.',
     ['<gray>PPM: wystrzel ładunek wiatru.'],
     [A('right_click', 'Podmuch', 'Ładunek wiatru (odpycha przy trafieniu)', [{'type': 'summon_projectile', 'projectile': 'wind_charge', 'speed': 1.4, 'sound': 'entity.breeze.shoot'}],
        cooldown=3, cost={'hunger': 1}, cancel=True)],
     glint=True, max_stack=1)

item('kula_magmy', '<gradient:#fb923c:#7c2d12>Kula magmy</gradient>', 'MAGMA_CREAM', 'walka',
     'Rzucona kula magmy wybucha ogniem tam, gdzie upadnie. Ogień nie rozprzestrzenia się na bloki.',
     ['<gray>PPM: rzuć kulą magmy.', '<gray>Po upadku: ogień i obrażenia w promieniu 2,5 bloku.'],
     [A('right_click', 'Ognista kula', 'Mała kula ognia – po upadku pali i rani w małym obszarze', [{'type': 'summon_projectile', 'projectile': 'small_fireball', 'speed': 1.1,
        'on_land': [{'type': 'damage', 'target': 'area', 'radius': 2.5, 'amount': 4, 'at': 'hit'}, {'type': 'set_fire', 'target': 'area', 'radius': 2.5, 'seconds': 4, 'at': 'hit'},
                    P('flame', 30, 0.6, 0.05, at='hit'), SND('entity.generic.explode', 0.5, 1.4, at='hit')]}],
        cooldown=2.5, cost={'hunger': 1}, cancel=True)],
     max_stack=1)

item('pierscien_szybkosci', '<gradient:#fde047:#facc15>Pierścień szybkości</gradient>', 'GOLD_NUGGET', 'mobilność',
     'Złoty pierścień w drugiej ręce. Daje krótką szybkość, dopóki go trzymasz.',
     ['<gray>Trzymaj w drugiej ręce.', '<gray>Szybkość I jest odświeżana co 2 s.'],
     [A('passive', 'Szybkość', 'Szybkość I, odświeżana co 2 s', [{'type': 'potion_effect', 'effect': 'speed', 'seconds': 3, 'amplifier': 0}],
        slot='offhand', interval=2)],
     glint=True, max_stack=1)

item('pierscien_zaru', '<gradient:#fb7185:#b91c1c>Pierścień żaru</gradient>', 'BLAZE_POWDER', 'przetrwanie',
     'Czerwony pierścień chroni przed ogniem i lawą. Trzymany w drugiej ręce.',
     ['<gray>Trzymaj w drugiej ręce.', '<gray>Odporność na ogień jest odświeżana co 2 s.'],
     [A('passive', 'Odporność na ogień', 'Odporność na ogień, odświeżana co 2 s', [{'type': 'potion_effect', 'effect': 'fire_resistance', 'seconds': 3, 'amplifier': 0}],
        slot='offhand', interval=2)],
     glint=True, max_stack=1)

item('kilof_zyly', '<gradient:#67e8f9:#0e7490>Kilof żyły</gradient>', 'DIAMOND_PICKAXE', 'narzędzia',
     'Wykopuje całą żyłę rudy naraz – do 16 bloków połączonych ze sobą.',
     ['<gray>Złamanie rudy wykopuje sąsiednie bloki tej samej rudy.', '<gray>Koszt: 1 wytrzymałość za wykopanie żyły.'],
     [A('block_break', 'Żyła', 'Wykopuje połączone bloki rudy (do 16)', [{'type': 'vein_mine', 'max': 16}, P('crit', 12, 0.5, 0.1, at='hit')],
        cost={'durability': 1}, conditions={'block_tag': 'ores'})],
     model_type='handheld', glint=False, max_stack=1)

item('zwoj_powrotu', '<gradient:#e9d5ff:#a855f7>Zwój powrotu</gradient>', 'PAPER', 'podróż',
     'Magiczny zwój przenosi Cię do punktu startu (łóżka, a bez niego – spawnu świata).',
     ['<gray>PPM: powrót do punktu startu.', '<gray>Koszt: 1 poziom doświadczenia.'],
     [A('right_click', 'Powrót', 'Teleport do punktu startu (łóżko lub spawn świata)', [{'type': 'recall', 'message': '<light_purple>Zwój przeniósł Cię do punktu startu.'}],
        cooldown=60, cost={'xp_levels': 1}, cancel=True)],
     glint=True, max_stack=1)

item('pioro_feniksa', '<gradient:#fdba74:#ef4444>Pióro feniksa</gradient>', 'FEATHER', 'mobilność',
     'Pióro, które wyrzuca w górę i chroni przed ogniem. Płonące ślady znikają tuż za Tobą.',
     ['<gray>PPM: wyskok w górę.', '<gray>Dodatkowo odporność na ogień na 5 s.'],
     [A('right_click', 'Lot feniksa', 'Wyskok w górę i do przodu, odporność na ogień 5 s', [{'type': 'velocity', 'up': 1.0, 'forward': 0.5, 'flat': True, 'mode': 'set'},
        {'type': 'potion_effect', 'effect': 'fire_resistance', 'seconds': 5, 'amplifier': 0}, P('flame', 40, 0.5, 0.05, at='feet'), SND('entity.phantom.flap', 0.8, 1.1)],
        cooldown=6, cost={'hunger': 2}, cancel=True)],
     glint=True, max_stack=1)

item('kompas_portali', '<gradient:#c4b5fd:#7c3aed>Kompas portali</gradient>', 'COMPASS', 'podróż',
     'Wskazuje najbliższy zrujnowany portal w pobliżu i pokazuje odległość oraz kierunek.',
     ['<gray>PPM: namierz portal w promieniu 32 chunków.', '<gray>Wynik widzisz na pasku akcji.'],
     [A('right_click', 'Namierz portal', 'Szuka najbliższego zrujnowanego portalu (promień 32 chunków)', [{'type': 'locate_portal', 'structure': 'ruined_portal', 'radius_chunks': 32}],
        cooldown=5, cancel=True)],
     glint=True, max_stack=1)


# ============================================================ tekstury 16x16 (prymitywy pix.py; cieniowanie i obrys automatyczne)

@tex('miecz_plomieni')
def _():
    c = Cv()
    c.line(12, 2, 4, 10, '#ffb347', w=2)          # ostrze
    c.line(11, 3, 5, 9, '#ffe27a', w=1)           # jasny rdzeń
    c.px(13, 1, '#ff6a1f'); c.px(14, 3, '#ff4d1a'); c.px(12, 0, '#ffd23f'); c.px(15, 5, '#ff6a1f'); c.px(11, 1, '#ff4d1a')
    c.line(2, 9, 6, 13, '#c9a227', w=2)          # jelec
    c.line(4, 11, 2, 13, '#5b2e12', w=2)         # rękojeść
    c.px(1, 14, '#c9a227')
    return c


@tex('luk_wybuchowy')
def _():
    c = Cv()
    c.arc(10, 8, 7, 120, 240, '#8a5a2b')          # łuk
    c.arc(10, 8, 6.5, 125, 235, '#a8783c')
    c.line(6, 2, 6, 14, '#eeeeee')                 # cięciwa
    c.line(5, 8, 13, 8, '#d9c08a')                 # strzała
    c.poly([(12, 5), (15, 8), (12, 11)], '#ff4d1a')  # ładunek
    c.px(14, 6, '#ffd23f'); c.px(13, 4, '#ffd23f')  # iskra lontu
    return c


@tex('rozdzka_teleportacji')
def _():
    c = Cv()
    c.line(2, 13, 9, 6, '#e9d5ff', w=2)
    c.ell(12, 3, 2.6, 2.6, '#8b5cf6')
    c.ell(12, 3, 1.3, 1.3, '#dbeafe')
    c.px(4, 2, '#93c5fd'); c.px(14, 9, '#c4b5fd'); c.px(2, 6, '#93c5fd')
    return c


@tex('hak_linowy')
def _():
    c = Cv()
    c.line(2, 1, 10, 11, '#e8e0c8')                # lina
    c.arc(11, 12, 2.6, 0, 270, '#9aa6b8')          # hak
    c.arc(11, 12, 2.0, 0, 270, '#cfd8e3')
    c.line(1, 0, 2, 2, '#8a5a2b', w=2)            # uchwyt
    c.px(12, 9, '#9aa6b8')
    return c


@tex('buty_nieba')
def _():
    c = Cv()
    c.poly([(1, 4), (5, 2), (6, 8), (2, 9)], '#f8fbff')   # skrzydełko
    c.poly([(3, 5), (7, 4), (7, 7), (3, 8)], '#bfe9ff')
    c.rect(6, 4, 10, 11, '#5fb8ff')                        # cholewka
    c.rect(6, 11, 14, 13, '#5fb8ff')                       # stopa
    c.rect(6, 13, 14, 14, '#2b4a6b')                       # podeszwa
    c.px(8, 6, '#dff1ff'); c.px(9, 8, '#dff1ff')
    return c


@tex('kula_sniezna')
def _():
    c = Cv()
    c.ell(8, 8, 5.5, 5.5, '#ffffff')
    c.px(5, 5, '#cfe9ff'); c.px(10, 10, '#cfe9ff'); c.px(9, 4, '#cfe9ff'); c.px(6, 11, '#cfe9ff')
    c.px(11, 6, '#e6f4ff'); c.px(4, 9, '#e6f4ff')
    return c


@tex('miotla')
def _():
    c = Cv()
    c.line(14, 1, 6, 9, '#8a5a2b', w=2)          # trzonek
    c.poly([(1, 11), (7, 8), (9, 14), (3, 15)], '#e0b84a')   # witki
    c.line(4, 10, 8, 14, '#c0392b')               # opaska
    c.line(2, 12, 7, 9, '#b8912f')
    return c


@tex('kosa_zniwiarza')
def _():
    c = Cv()
    c.line(3, 15, 10, 4, '#8a5a2b', w=2)         # trzonek
    c.arc(12, 9, 7, 180, 270, '#cfd8e3')          # ostrze
    c.arc(12, 9, 6, 185, 265, '#9aa6b8')
    c.px(3, 15, '#5b2e12')
    return c


@tex('totem_zycia')
def _():
    c = Cv()
    c.ell(8, 9, 4, 5.5, '#d4a017')                # tułów
    c.ell(8, 4, 3, 3, '#e6c200')                  # głowa
    c.rect(2, 7, 4, 10, '#2f9e44')                 # ramiona
    c.rect(12, 7, 14, 10, '#2f9e44')
    c.line(5, 9, 11, 9, '#2f9e44')
    c.px(8, 4, '#2f9e44'); c.px(8, 12, '#2f9e44')
    return c


@tex('mur_lodu')
def _():
    c = Cv()
    c.poly([(8, 1), (13, 6), (10, 14), (4, 14), (2, 7)], '#9fe3ff')   # kryształ
    c.line(8, 2, 8, 13, '#e0f7ff')                 # facet
    c.line(3, 7, 12, 7, '#7cc9f0')
    c.px(6, 4, '#ffffff'); c.px(10, 10, '#ffffff')
    return c


@tex('rozdzka_leczenia')
def _():
    c = Cv()
    c.line(3, 14, 9, 8, '#8a5a2b', w=2)
    c.ell(11, 5, 3.6, 3.6, '#4ade80')
    c.rect(10, 2, 12, 8, '#f0fdf4')                # krzyż
    c.rect(8, 4, 14, 6, '#f0fdf4')
    c.px(4, 2, '#bbf7d0')
    return c


@tex('sztylet_cienia')
def _():
    c = Cv()
    c.line(3, 12, 11, 4, '#4a4f5c', w=2)        # ostrze
    c.line(4, 11, 11, 5, '#9aa0ac')              # krawędź
    c.line(2, 9, 5, 12, '#2a2540', w=2)          # jelec
    c.line(2, 13, 4, 11, '#3b1d5c', w=2)         # rękojeść
    c.px(12, 3, '#a78bfa'); c.px(13, 2, '#7c3aed')
    return c


@tex('laska_wiatru')
def _():
    c = Cv()
    c.line(3, 13, 10, 6, '#a8f0e0', w=2)
    c.arc(11, 5, 3.5, 200, 380, '#e0fff8')
    c.arc(11, 5, 6, 220, 330, '#7fdbc8')
    c.px(13, 2, '#e0fff8')
    return c


@tex('kula_magmy')
def _():
    c = Cv()
    c.ell(8, 8, 5.5, 5.5, '#ff7a1a')
    c.px(6, 6, '#ffd23f'); c.px(9, 9, '#ffd23f'); c.px(10, 6, '#ffb347'); c.px(5, 10, '#ffb347')
    c.px(9, 4, '#7a2a00'); c.px(6, 11, '#7a2a00')
    return c


@tex('pierscien_szybkosci')
def _():
    c = Cv()
    c.ell(8, 9, 6, 6, '#d4a017', ring=0.35)
    c.poly([(6, 1), (10, 1), (8, 4)], '#7fe7ff')    # oczko
    c.px(7, 2, '#ffffff')
    return c


@tex('pierscien_zaru')
def _():
    c = Cv()
    c.ell(8, 9, 6, 6, '#b91c1c', ring=0.35)
    c.poly([(6, 1), (10, 1), (8, 4)], '#ff5a1f')    # żar
    c.px(7, 2, '#ffd23f')
    return c


@tex('kilof_zyly')
def _():
    c = Cv()
    c.line(7, 9, 13, 15, '#8a5a2b', w=2)         # trzonek
    c.arc(8, 8, 7, 185, 355, '#9ff0ff')           # głowica
    c.arc(8, 8, 6, 190, 350, '#55c7dd')
    c.px(4, 4, '#ffffff'); c.px(11, 3, '#ffffff')
    return c


@tex('zwoj_powrotu')
def _():
    c = Cv()
    c.rect(3, 3, 12, 12, '#f3e3b5')                # papier
    c.rect(2, 2, 13, 3, '#c9a86a')                 # zwoje
    c.rect(2, 12, 13, 13, '#c9a86a')
    c.line(6, 6, 9, 9, '#7b2fbf')                 # wstążka
    c.ell(8, 8, 1.5, 1.5, '#8b3fd9')              # pieczęć
    c.px(8, 5, '#5b2e12')
    return c


@tex('pioro_feniksa')
def _():
    c = Cv()
    c.poly([(13, 2), (8, 4), (3, 10), (6, 14), (12, 8)], '#ff8a1f')   # chorągiewka
    c.poly([(12, 4), (9, 6), (6, 11), (9, 10)], '#ffd23f')
    c.line(13, 2, 4, 14, '#f5f5f5', w=1)          # trzon
    c.px(3, 15, '#f5f5f5')
    return c


@tex('kompas_portali')
def _():
    c = Cv()
    c.ell(8, 8, 6.5, 6.5, '#c9a227')              # obudowa
    c.ell(8, 8, 5, 5, '#2a1f4a')                  # tarcza
    c.poly([(8, 3), (10, 8), (8, 13), (6, 8)], '#ff4d6d')   # igła
    c.poly([(8, 8), (10, 8), (8, 13), (6, 8)], '#f5f5f5')
    c.px(3, 3, '#8b5cf6'); c.px(13, 12, '#8b5cf6')
    return c


# ============================================================ zapis

def lore_for(it):
    L = list(it['lore']) + ['']
    for a in it['abilities']:
        if a.get('desc') and a['actions']:
            L.append('<dark_gray>▸ <yellow>%s<gray>: <white>%s' % (TRIG.get(a['trigger'], a['trigger']), a['name']))
    L.append('<dark_gray>CraftPanel · Itemy')
    return L


def merge_index(entries):
    """Scal wpisy do items/index.json: czytaj tuż przed zapisem, podmień tylko własne id, zapis atomowy."""
    p = os.path.join(ROOT, 'index.json')
    try:
        with open(p, encoding='utf-8') as f:
            data = json.load(f)
    except Exception:
        data = {'schema': 1, 'items': []}
    mine = {e['id'] for e in entries}
    data['schema'] = 1
    data['updated'] = datetime.date.today().isoformat()
    data['items'] = [e for e in data.get('items', []) if e['id'] not in mine] + entries
    fd, tmp = tempfile.mkstemp(dir=ROOT, suffix='.tmp')
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2); f.write('\n')
    os.replace(tmp, p)


def main(argv=None):
    only = list(sys.argv[1:] if argv is None else argv)
    index = []
    for it in ITEMS:
        if only and it['id'] not in only:
            continue
        assert ITEMS.count(it) == 1 and it['id'] in TEX, it['id']
        assert re.fullmatch(r'[a-z0-9_]{2,40}', it['id']), it['id']
        d = os.path.join(ROOT, it['id']); os.makedirs(d, exist_ok=True)
        img = TEX[it['id']]().render()
        assert img.size == (16, 16), (it['id'], img.size)
        img.save(os.path.join(d, 'texture.png'))
        j = {'schema': 1, 'id': it['id'], 'name': it['name'], 'description': it['desc'], 'category': it['category'], 'version': 1, 'author': AUTHOR,
             'material': it['material'], 'model_type': it.get('model_type', 'generated')}
        for k in ('glint', 'unbreakable', 'max_stack', 'enchants', 'attributes', 'hide', 'recipe'):
            if k in it: j[k] = it[k]
        j['lore'] = lore_for(it)
        j['abilities'] = it['abilities']
        path = os.path.join(d, 'item.json')
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(j, f, ensure_ascii=False, indent=2); f.write('\n')
        plain = re.sub(r'<[^>]+>', '', it['name'])
        size = os.path.getsize(path) + os.path.getsize(os.path.join(d, 'texture.png'))
        index.append({'id': it['id'], 'name': plain, 'description': it['desc'], 'category': it['category'], 'version': 1, 'author': AUTHOR,
                      'icon': 'items/%s/texture.png' % it['id'], 'material': it['material'],
                      'abilities': ['%s: %s' % (TRIG.get(a['trigger'], a['trigger']), a['name']) for a in it['abilities'] if a['actions']],
                      'size': size})
    if index:
        merge_index(index)
    print(len(index), 'itemów zapisanych (scalenie z', os.path.join(ROOT, 'index.json') + ')')


if __name__ == '__main__':
    main()
