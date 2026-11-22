#!/usr/bin/env python3
"""Generator treści repozytorium craftpanel-content: tekstury 16x16 (sprites.py), item.json i items/index.json.
Użycie: python3 content-repo/tools/build.py   (wymaga Pillow)"""
import json, os, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sprites import S
import sprites2  # noqa: F401 – przerysowane tekstury v2 (nadpisują sprites.py)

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
def item(id, name, material, category, desc, lore, abilities, **kw):
    ITEMS.append(dict(id=id, name=name, material=material, category=category, desc=desc, lore=lore, abilities=abilities, **kw))

item('wiadro_ratunku', '<gradient:#38bdf8:#2563eb>Wiadro ratunku</gradient>', 'WATER_BUCKET', 'przetrwanie',
     'Ratunkowe wiaderko: samo stawia wodę pod spadającym graczem i zaraz ją zbiera.',
     ['<gray>Trzymaj w ręce – gdy spadasz z wysokości,', '<gray>wiaderko stawia wodę tuż przed ziemią', '<gray>i zbiera ją po chwili.'],
     [A('fall', 'Wiadro ratunku', 'Woda pod spadającym graczem (od 4 bloków upadku)', [{'type': 'place_water_clutch', 'reach': 3.5, 'duration': 2.5}, P('splash', 30, 0.5, 0.1, at='feet', offset_y=0.5), SND('item.bucket.empty', 1.0, 1.1)],
        slot='hands', cooldown=6, conditions={'fall_distance_min': 4, 'ground_within': 3.5}, message='<aqua>💧 Wiadro ratunku zamortyzowało upadek!'),
      A('right_click', 'Zabezpieczenie', 'Wiaderko nie wylewa się samo', [], slot='hands', cancel=True)],
     glint=True, max_stack=1,
     recipe={'type': 'shaped', 'pattern': ['I I', 'IWI', ' I '], 'ingredients': {'I': 'IRON_INGOT', 'W': 'WATER_BUCKET'}})

item('buty_doskoki', '<gradient:#ff5a5a:#ffd23f>Buty doskoki</gradient>', 'IRON_BOOTS', 'mobilność',
     'Skrzydlate buty: skok w biegu rzuca Cię do przodu, a upadki nic nie kosztują.',
     ['<gray>Biegnij i skacz, aby wykonać doskok.', '<gray>Chronią przed obrażeniami od upadku.'],
     [A('jump', 'Doskok', 'Skok w biegu = szybki dash w przód', [{'type': 'dash', 'power': 1.15, 'up': 0.55}, P('cloud', 12, 0.25, 0.02, at='feet', offset_y=0.1), SND('entity.bat.takeoff', 0.7, 1.4)],
        slot='armor', cooldown=2.5, cost={'hunger': 1}, conditions={'sprinting': True}),
      A('damaged', 'Miękkie lądowanie', 'Brak obrażeń od upadku', [{'type': 'cancel_damage', 'percent': 100}, P('cloud', 10, 0.3, 0.02, at='feet', offset_y=0.1)],
        slot='armor', conditions={'damage_cause': ['FALL']})],
     unbreakable=True, glint=True, hide=['attributes', 'unbreakable'])

item('laska_blyskawic', '<gradient:#fff25e:#f59e0b>Laska błyskawic</gradient>', 'BLAZE_ROD', 'magia',
     'Wskaż cel, a z nieba uderzy piorun. Rani potwory, nie podpala terenu.',
     ['<gray>PPM: piorun w miejsce, na które patrzysz.'],
     [A('right_click', 'Piorun', 'Błyskawica w wskazanym miejscu (do 40 bloków)', [{'type': 'lightning', 'at': 'look', 'range': 40, 'radius': 3, 'amount': 10}, P('electric_spark', 25, 0.4, 0.3, at='look', range=40, offset_y=0.5), SND('item.trident.thunder', 0.5, 1.4, at='eye')],
        cooldown=8, cost={'hunger': 2}, cancel=True, message='<yellow>⚡ Piorun!')],
     glint=True, max_stack=1)

item('kilof_rudoszukacz', '<gradient:#35e0ff:#a5f3fc>Kilof rudoszukacz</gradient>', 'IRON_PICKAXE', 'narzędzia',
     'Kilof z kryształem: skanuje rudy w promieniu 24 bloków, podświetla je przez ściany i prowadzi do nich liniami (tylko Ty to widzisz).',
     ['<gray>PPM: skan rud w promieniu 24 bloków – podświetla je', '<gray>(także przez ściany) i rysuje linie do najbliższych.', '<gray>Kucnięcie + PPM: zmiana trybu (wszystkie / diament / …).'],
     [A('right_click', 'Skan rud', 'Skan rud w promieniu 24 bloków: obrysy przez ściany + linie do najbliższych', [{'type': 'ore_scan', 'radius': 24, 'seconds': 10, 'lines': 6, 'markers': 40}],
        cooldown=12, cost={'durability': 6}, conditions={'sneaking': False}, cancel=True),
      A('right_click', 'Tryb skanu', 'Kucnięcie + PPM przełącza filtr rudy', [{'type': 'ore_mode'}], conditions={'sneaking': True}, cancel=True)],
     model_type='handheld', enchants={'efficiency': 3, 'unbreaking': 2}, hide=['enchants'], max_stack=1)

item('miecz_wampira', '<gradient:#e11d48:#7f1d1d>Miecz wampira</gradient>', 'IRON_SWORD', 'walka',
     'Każde trafienie leczy właściciela – żywi się krwią przeciwników.',
     ['<gray>Uderzenie: leczy 25% zadanych obrażeń.', '<gray>Zabójstwo: dodatkowe 2 ❤.'],
     [A('hit_entity', 'Pragnienie krwi', 'Leczy 25% zadanych obrażeń', [{'type': 'lifesteal', 'percent': 25}, P('crimson_spore', 8, 0.3, 0.05, at='target', offset_y=1), SND('entity.player.attack.crit', 0.4, 0.6, at='target')]),
      A('kill_entity', 'Uczta', 'Zabójstwo leczy 2 ❤', [{'type': 'heal', 'amount': 4}, P('crimson_spore', 30, 0.5, 0.05, at='self', offset_y=1), P('heart', 4, 0.4, 0.0, at='self', offset_y=1.8), SND('entity.wither.ambient', 0.3, 1.8)])],
     model_type='handheld', enchants={'sharpness': 2}, hide=['enchants'], max_stack=1,
     attributes=[{'attribute': 'attack_damage', 'amount': 2, 'operation': 'add_value', 'slot': 'mainhand'}])

item('luk_echa', '<gradient:#34d399:#0e7490>Łuk echa</gradient>', 'BOW', 'walka',
     'Każda strzała ma dwa „echa” – lecą tuż za nią i trafiają to samo miejsce.',
     ['<gray>Strzał: dwie dodatkowe strzały z opóźnieniem.', '<gray>Echo-strzały nie da się podnieść.'],
     [A('shoot_bow', 'Echo', 'Dwa dodatkowe pociski z opóźnieniem 0,25 s', [{'type': 'multishot', 'count': 2, 'delay_ticks': 5, 'spread': 0.04}], cooldown=1),
      A('projectile_land', 'Fala echa', 'Dźwięk i cząsteczki w miejscu trafienia', [P('sculk_soul', 8, 0.3, 0.02, at='hit'), SND('block.sculk_sensor.clicking', 0.6, 1.3, at='hit')])],
     model_type='handheld', enchants={'power': 2, 'unbreaking': 2}, hide=['enchants'], max_stack=1)

item('pierscien_niewidki', '<gradient:#c084fc:#7e22ce>Pierścień niewidki</gradient>', 'AMETHYST_SHARD', 'magia',
     'Wystarczy go mieć w ekwipunku. Kucnij trzy razy z rzędu, a znikniesz na 25 sekund – razem ze zbroją i trzymanym przedmiotem.',
     ['<gray>Trzymany w ekwipunku. Kucnij 3× szybko,', '<gray>aby stać się niewidzialnym (25 s).', '<gray>Znika też zbroja i przedmiot w ręku (dla innych).'],
     [A('sneak_x3', 'Zniknięcie', 'Niewidzialność na 25 s (koszt 3 sytości)', [{'type': 'potion_effect', 'effect': 'invisibility', 'seconds': 25, 'amplifier': 0},
        P('portal', 40, 0.4, 0.3, offset_y=1), P('smoke', 20, 0.3, 0.02, offset_y=1), SND('entity.illusioner.cast_spell', 0.8, 1.3), SND('entity.enderman.teleport', 0.4, 1.8)],
        slot='inventory', cooldown=45, cost={'hunger': 3}, message='<dark_purple>Znikasz na 25 sekund…')],
     glint=True, max_stack=1)

item('rekawica_grawitacji', '<gradient:#a78bfa:#4c1d95>Rękawica grawitacji</gradient>', 'LEATHER', 'magia',
     'PPM przyciąga pobliskie potwory i przedmioty (tylko moby), kucnięty PPM odpycha.',
     ['<gray>PPM: przyciąga potwory w promieniu 10 bloków.', '<gray>Kucnięty PPM: odpycha je.'],
     [A('right_click', 'Przyciąganie', 'Przyciąga potwory w promieniu 10 bloków', [{'type': 'pull_entities', 'radius': 10, 'strength': 1.0}, P('portal', 60, 0.8, 0.8, offset_y=1), P('reverse_portal', 30, 1.2, 0.2, offset_y=1), SND('entity.enderman.teleport', 0.6, 0.6)],
        cooldown=6, conditions={'sneaking': False}, cancel=True),
      A('right_click', 'Odpychanie', 'Kucnięty PPM odpycha potwory', [{'type': 'push_entities', 'radius': 8, 'strength': 1.4}, P('cloud', 40, 1.0, 0.25, offset_y=1), P('poof', 20, 0.8, 0.1, offset_y=1), SND('entity.breeze.wind_burst', 0.7, 1.0)],
        cooldown=6, conditions={'sneaking': True}, cancel=True)],
     glint=True, max_stack=1)

item('plecak_odrzutowy', '<gradient:#fb923c:#dc2626>Plecak odrzutowy</gradient>', 'IRON_CHESTPLATE', 'mobilność',
     'Krótki zryw w górę po naciśnięciu F. Zużywa węgiel i ma przerwę między zrywami – to nie latanie bez końca.',
     ['<gray>F (zamiana rąk): zryw w górę i do przodu.', '<gray>Paliwo: 1 węgiel na zryw. Odnowienie 1,2 s.', '<gray>Ogranicza obrażenia od upadku o 60%.'],
     [A('swap_hand', 'Zryw', 'Zryw w górę/przód, koszt: 1 węgiel, odnowienie 1,2 s',
        [{'type': 'velocity', 'forward': 0.55, 'up': 0.9, 'flat': True, 'mode': 'set'}, P('flame', 25, 0.2, 0.05, at='feet', offset_y=0.2), P('smoke', 12, 0.2, 0.03, at='feet', offset_y=0.2),
         SND('entity.firework_rocket.launch', 0.7, 1.2)],
        slot='armor', cooldown=1.2, cost={'items': [{'item': 'COAL', 'amount': 1}]}, cancel=True),
      A('damaged', 'Amortyzacja', 'Mniejsze obrażenia od upadku (−60%)', [{'type': 'cancel_damage', 'percent': 60}], slot='armor', conditions={'damage_cause': ['FALL']})],
     unbreakable=True, hide=['attributes', 'unbreakable'])

item('mlot_sejsmiczny', '<gradient:#9ca3af:#f59e0b>Młot sejsmiczny</gradient>', 'MACE', 'walka',
     'Uderz w ziemię: fala sejsmiczna podrzuca i rani pobliskie potwory (graczy omija).',
     ['<gray>PPM na ziemi: fala uderzeniowa w promieniu 6 bloków.'],
     [A('right_click', 'Wstrząs', 'Fala 7 ❤ w promieniu 6 bloków, podrzuca potwory', [{'type': 'ground_slam', 'radius': 6, 'amount': 7, 'up': 0.65}, P('explosion', 3, 2.0, 0.0, at='feet', offset_y=0.2), P('crit', 40, 2.5, 0.2, at='feet', offset_y=0.3), SND('entity.generic.explode', 0.7, 0.7), SND('block.anvil.land', 0.7, 0.6)],
        cooldown=8, cost={'durability': 4}, conditions={'on_ground': True}, cancel=True)],
     model_type='handheld', max_stack=1)

item('kompas_smierci', '<gradient:#facc15:#b91c1c>Kompas śmierci</gradient>', 'RECOVERY_COMPASS', 'przetrwanie',
     'Wskazuje drogę do miejsca Twojej ostatniej śmierci – strzałka, odległość i ścieżka cząsteczek.',
     ['<gray>PPM: pokazuje kierunek do ostatniej śmierci.'],
     [A('right_click', 'Wskazanie', 'Kierunek i odległość do ostatniej śmierci', [{'type': 'locate_death'}], cooldown=2, cancel=True)],
     max_stack=1, glint=True)

item('lampion_duchow', '<gradient:#67e8f9:#1e3a8a>Lampion duchów</gradient>', 'GHAST_TEAR', 'pomocnicze',
     'Duchowe światło ujawnia (podświetla) wrogie potwory w pobliżu, także za ścianami.',
     ['<gray>Trzymany w ręku: wrogie moby w promieniu 20 bloków', '<gray>dostają podświetlenie.'],
     [A('passive', 'Duchowy blask', 'Podświetla wrogie potwory w promieniu 20 bloków', [{'type': 'glow_mobs', 'radius': 20, 'seconds': 3, 'hostile_only': True},
        P('soul', 2, 0.3, 0.01, offset_y=1.2)], slot='hands', interval=2)],
     glint=True, max_stack=1)

item('topor_drwala', '<gradient:#a16207:#65a30d>Topór drwala</gradient>', 'IRON_AXE', 'narzędzia',
     'Ścina całe drzewo za jednym zamachem. Każdy pień zużywa wytrzymałość.',
     ['<gray>Złam pień drzewa – spadną wszystkie połączone pnie.', '<gray>Nie rusza domów z kłód (wymaga liści).'],
     [A('block_break', 'Drwal', 'Ścina całe drzewo (do 120 pni)', [{'type': 'tree_fell', 'max_blocks': 120, 'durability_per_block': 1, 'require_leaves': True}],
        conditions={'block_tag': 'logs'})],
     model_type='handheld', enchants={'efficiency': 2, 'unbreaking': 1}, hide=['enchants'], max_stack=1)

item('puszka_nurka', '<gradient:#38bdf8:#0e7490>Puszka nurka</gradient>', 'HEART_OF_THE_SEA', 'przetrwanie',
     'Butla z powietrzem: pod wodą nie brakuje Ci tchu, dopóki trzymasz ją w dłoni.',
     ['<gray>Trzymana w ręku: uzupełnia powietrze pod wodą.'],
     [A('passive', 'Oddychanie', 'Pod wodą stale uzupełnia powietrze', [{'type': 'restore_air'}, {'type': 'potion_effect', 'effect': 'water_breathing', 'seconds': 3}, P('bubble', 3, 0.3, 0.02, offset_y=1.6)],
        slot='hands', interval=0.5, conditions={'in_water': True})],
     max_stack=1)

item('rozdzka_lodu', '<gradient:#a5f3fc:#3b82f6>Różdżka lodu</gradient>', 'BREEZE_ROD', 'magia',
     'Wystrzeliwuje lodowy pocisk, który mrozi i spowalnia potwory w miejscu trafienia.',
     ['<gray>PPM: lodowy pocisk – obszarowe zamrożenie wrogów.'],
     [A('right_click', 'Lodowy pocisk', 'Mrozi i spowalnia potwory (promień 4) na 5 s',
        [{'type': 'summon_projectile', 'projectile': 'snowball', 'speed': 2.2, 'trail': 'snowflake', 'on_land': [{'type': 'freeze_area', 'radius': 4, 'seconds': 5, 'amount': 2}]}],
        cooldown=3, cost={'hunger': 1}, cancel=True, message='<aqua>❄ Lodowy pocisk!')],
     glint=True, max_stack=1)

item('trojzab_burzy', '<gradient:#22d3ee:#fde047>Trójząb burzy</gradient>', 'TRIDENT', 'walka',
     'Uderzenie lub rzut przyzywa piorun na trafiony cel. Piorun nie podpala terenu.',
     ['<gray>Uderzenie i rzut: piorun na celu.'],
     [A('hit_entity', 'Gromowładny cios', 'Piorun na trafionym przeciwniku', [{'type': 'lightning', 'at': 'target', 'radius': 2.5, 'amount': 6}], cooldown=6),
      A('projectile_land', 'Gromowy rzut', 'Piorun w miejscu trafienia rzuconego trójzęba', [{'type': 'lightning', 'at': 'hit', 'radius': 3, 'amount': 8}])],
     model_type='handheld', glint=True, enchants={'loyalty': 3}, hide=['enchants'], max_stack=1)

item('tarcza_odbijajaca', '<gradient:#7dd3fc:#e5e7eb>Tarcza odbijająca</gradient>', 'SHIELD', 'walka',
     'Zasłoń się tarczą, a strzały polecą z powrotem do strzelca.',
     ['<gray>Blokując, odbijasz pociski (strzały, kule).'],
     [A('damaged', 'Odbicie', 'Pociski trafiające w blokującego wracają do nadawcy', [{'type': 'reflect_projectile'}, P('crit', 14, 0.3, 0.3, offset_y=1.2), P('end_rod', 6, 0.3, 0.1, offset_y=1.2), SND('item.shield.block', 0.8, 1.5)],
        slot='hands', cooldown=0.3, conditions={'projectile': True, 'blocking': True}, message='<aqua>🛡 Odbito pocisk!')],
     glint=True, max_stack=1)

item('koszyk_zbieracz', '<gradient:#d97706:#84cc16>Koszyk zbieracz</gradient>', 'ARMADILLO_SCUTE', 'pomocnicze',
     'Wciąga leżące w pobliżu przedmioty prosto do ekwipunku.',
     ['<gray>Trzymany w ręku: zbiera przedmioty w promieniu 5 bloków.'],
     [A('passive', 'Zbieranie', 'Zbiera przedmioty w promieniu 5 bloków', [{'type': 'collect_items', 'radius': 5, 'max': 8}], slot='hands', interval=0.5)],
     max_stack=1)

item('buty_wodne', '<gradient:#38bdf8:#1d4ed8>Buty wodne</gradient>', 'LEATHER_BOOTS', 'mobilność',
     'Chodzenie po wodzie. Kucnij, aby zanurkować.',
     ['<gray>Noszone: pozwalają chodzić po powierzchni wody.', '<gray>Kucnięcie wyłącza efekt.'],
     [A('passive', 'Chód po wodzie', 'Bezpieczne chodzenie po tafli wody', [{'type': 'water_walk', 'radius': 2}], slot='armor', interval=0.1)],
     unbreakable=True, hide=['attributes', 'unbreakable'])

item('dzwonek_przywolania', '<gradient:#fde047:#d97706>Dzwonek przywołania</gradient>', 'GOLD_NUGGET', 'pomocnicze',
     'Jedno uderzenie dzwonka i wszystkie Twoje oswojone zwierzęta zjawiają się obok Ciebie.',
     ['<gray>PPM: teleportuje Twoich oswojonych pupili do Ciebie.', '<gray>Siedzące zwierzęta zostają na miejscu.'],
     [A('right_click', 'Przywołanie', 'Teleportuje oswojone zwierzęta do właściciela', [{'type': 'summon_pets', 'max_distance': 256}, P('note', 12, 0.6, 1.0, offset_y=1.6), SND('block.bell.use', 0.9, 1.4)],
        cooldown=30, cost={'hunger': 2}, cancel=True)],
     glint=True, max_stack=1)

def lore_for(it):
    L = list(it['lore']) + ['']
    for a in it['abilities']:
        if a.get('desc') and a['actions']:
            L.append('<dark_gray>▸ <yellow>%s<gray>: <white>%s' % (TRIG.get(a['trigger'], a['trigger']), a['name']))
    L.append('<dark_gray>CraftPanel · Itemy')
    return L

def main():
    from PIL import Image
    index = []
    for it in ITEMS:
        d = os.path.join(ROOT, it['id']); os.makedirs(d, exist_ok=True)
        S[it['id']]().render().save(os.path.join(d, 'texture.png'))
        j = {'schema': 1, 'id': it['id'], 'name': it['name'], 'description': it['desc'], 'category': it['category'], 'version': 1, 'author': AUTHOR,
             'material': it['material'], 'model_type': it.get('model_type', 'generated')}
        for k in ('glint', 'unbreakable', 'max_stack', 'enchants', 'attributes', 'hide', 'recipe'):
            if k in it: j[k] = it[k]
        j['lore'] = lore_for(it)
        j['abilities'] = it['abilities']
        path = os.path.join(d, 'item.json')
        with open(path, 'w', encoding='utf-8') as f: json.dump(j, f, ensure_ascii=False, indent=2); f.write('\n')
        import re
        plain = re.sub(r'<[^>]+>', '', it['name'])
        size = os.path.getsize(path) + os.path.getsize(os.path.join(d, 'texture.png'))
        index.append({'id': it['id'], 'name': plain, 'description': it['desc'], 'category': it['category'], 'version': 1, 'author': AUTHOR,
                      'icon': 'items/%s/texture.png' % it['id'], 'material': it['material'],
                      'abilities': ['%s: %s' % (TRIG.get(a['trigger'], a['trigger']), a['name']) for a in it['abilities'] if a['actions']],
                      'size': size})
    with open(os.path.join(ROOT, 'index.json'), 'w', encoding='utf-8') as f:
        json.dump({'schema': 1, 'updated': datetime.date.today().isoformat(), 'items': index}, f, ensure_ascii=False, indent=2); f.write('\n')
    print(len(index), 'itemów zapisanych w', ROOT)

if __name__ == '__main__': main()
