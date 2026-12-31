"""Build an independent factual reference from H&S game-data documentation.
No upstream artwork, HTML layout, prose or scripts are included."""
import csv, json, re, sys, argparse, pathlib, urllib.request, concurrent.futures
from lxml import html
from collections import Counter
from functools import lru_cache
ROOT=pathlib.Path(__file__).resolve().parents[1]
BASE='https://raw.githubusercontent.com/PokemonHnS-Development/pokehns-expansion-documentation/main/'
NAMES='https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/'
PAGES=['pokedex','encounters','statics','items','trainers','moves','abilities','typechart','pokeblocks','shinies','walkthrough','breeding','features','faq','completion','credits','download']
DICTS=['pokemon_species','move','ability','item','location','type']
def fetch(url,path):
    if path.exists(): return
    with urllib.request.urlopen(url,timeout=90) as r: path.write_bytes(r.read())
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def tx(x): return ' '.join(x.text_content().split()) if x is not None else ''
def cls(c): return "contains(concat(' ',normalize-space(@class),' '),' "+c+" ')"
def nodes(x,c): return x.xpath('.//*['+cls(c)+']')
def first(x,p): return next(iter(x.xpath(p)),None)
def text(x,p): return tx(first(x,p))
def ntext(x,c): return tx(next(iter(nodes(x,c)),None))
def cards(raw):
    m=re.search(r'<script[^>]*id="cards"[^>]*>(.*?)</script>',raw,re.S)
    if m: return [html.fromstring(c[1]) for c in json.loads(m[1])]
    return html.fromstring(raw).xpath('//main//section')
def dump(p,o): p.write_text(json.dumps(o,ensure_ascii=False,separators=(',',':')),encoding='utf8')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',type=pathlib.Path,default=ROOT/'.cache/source');ap.add_argument('--names',type=pathlib.Path,default=ROOT/'.cache/names');a=ap.parse_args()
    a.source.mkdir(parents=True,exist_ok=True);a.names.mkdir(parents=True,exist_ok=True)
    tasks=[(BASE+p+'.html',a.source/(p+'.html')) for p in PAGES]+[(NAMES+p+'_names.csv',a.names/(p+'_names.csv')) for p in DICTS]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex: list(ex.map(lambda t:fetch(*t),tasks))
    d={}
    for k in DICTS:
        entries={}
        with (a.names/(k+'_names.csv')).open() as f:
            for r in csv.DictReader(f):
                i=next(iter(r.values()));lang=r['local_language_id']
                if lang in ('1','9','11') and r['name']: entries.setdefault(i,{})[lang]=r['name']
        d[k]={norm(v['9']):v.get('11') or v.get('1') for v in entries.values() if '9' in v and norm(v['9']) and (v.get('11') or v.get('1'))}
    general={}
    for k in DICTS: general.update(d[k])
    manual=dict(x.split('|',1) for x in '''
Day|昼
Night|夜
Morning|朝
Land|草むら・地上
Water|なみのり
Surf|なみのり
Fishing|つり
Old Rod|ボロのつりざお
Good Rod|いいつりざお
Super Rod|すごいつりざお
Rock Smash / Headbutt|いわくだき・ずつき
Rock Smash|いわくだき
Headbutt|ずつき
Gift|贈り物
Static|固定シンボル
Legendary|伝説
Trade|交換
Egg|タマゴ
Starter|最初の3匹
Item|持ち物
Ability|特性
Badge|バッジ
Coins|コイン
Monster|かいじゅう
Grass|くさ
Field|りくじょう
Water 1|すいちゅう1
Water 2|すいちゅう2
Water 3|すいちゅう3
Human-Like|ひとがた
Mineral|こうぶつ
Amorphous|ふていけい
Fairy|ようせい
Flying|ひこう
Ditto|メタモン
Dragon|ドラゴン
Undiscovered|タマゴ未発見
Bug|むし
Where|場所
Makes Contact|接触技
Protect Affected|まもる有効
Mirror Move Affected|オウムがえし有効
King’s Rock Affected|おうじゃのしるし有効
Hit|通常攻撃
Post-Sinjoh|シントいせき後
South|南
North|北
East|東
West|西
New Bark Town|ワカバタウン
New Bark Town Lab|ワカバタウン 研究所
Cherrygrove City|ヨシノシティ
Violet City|キキョウシティ
Azalea Town|ヒワダタウン
Goldenrod City|コガネシティ
Ecruteak City|エンジュシティ
Olivine City|アサギシティ
Cianwood City|タンバシティ
Mahogany Town|チョウジタウン
Blackthorn City|フスベシティ
Pallet Town|マサラタウン
Viridian City|トキワシティ
Pewter City|ニビシティ
Cerulean City|ハナダシティ
Vermilion City|クチバシティ
Lavender Town|シオンタウン
Celadon City|タマムシシティ
Fuchsia City|セキチクシティ
Saffron City|ヤマブキシティ
Cinnabar Island|グレンじま
Mt. Silver|シロガネやま
Ruins of Alph|アルフのいせき
Dark Cave|くらやみのほらあな
Sprout Tower|マダツボミのとう
Union Cave|つながりのどうくつ
Slowpoke Well|ヤドンのいど
Ilex Forest|ウバメのもり
Lake of Rage|いかりのみずうみ
Ice Path|こおりのぬけみち
Victory Road|チャンピオンロード
Indigo Plateau|セキエイこうげん
Sinjoh Ruins|シントいせき
Faraway Island|さいはてのことう
Safari Zone|サファリゾーン
Gym|ジム
Game Corner|ゲームコーナー
Flower Shop|フラワーショップ
Shop|ショップ
Hidden Item|隠しアイテム
Item Ball|落ちている道具
Department Store|デパート
Battle Frontier|バトルフロンティア
Trainer Hill|トレーナーヒル
Falkner|ハヤト
Bugsy|ツクシ
Whitney|アカネ
Morty|マツバ
Chuck|シジマ
Jasmine|ミカン
Pryce|ヤナギ
Clair|イブキ
Brock|タケシ
Misty|カスミ
Lt. Surge|マチス
Erika|エリカ
Janine|アンズ
Sabrina|ナツメ
Blaine|カツラ
Blue|グリーン
Red|レッド
Lance|ワタル
Will|イツキ
Koga|キョウ
Bruno|シバ
Karen|カリン
Steven|ダイゴ
Rival|ライバル
Rematch|再戦
Leader|ジムリーダー
Johto Gym Leaders|ジョウトのジムリーダー
Kanto Gym Leaders|カントーのジムリーダー
Elite Four|四天王
Champion|チャンピオン
Physical|物理
Special|特殊
Status|変化
Power|威力
Accuracy|命中
Effect|効果
Flags|追加仕様
Level up|レベルアップ
TM / HM|わざマシン・ひでんマシン
Tutor|わざ教え
Egg moves|タマゴわざ
Base stats|種族値
Abilities|特性
Hidden ability|隠れ特性
EV yield|努力値
Catch rate|捕獲率
Exp yield|経験値
Growth rate|成長タイプ
Egg groups|タマゴグループ
Egg cycles|孵化サイクル
Gender|性別
Size|サイズ
Evolves into|進化先
Evolves from|進化前
In the wild|野生
Location|場所
How to get it|入手方法
Level|レベル
None|なし
Items|道具
Medicine|回復
Held items|持ち物
Regular ability of|通常特性
Hidden ability of|隠れ特性
Where to find it|入手場所
Learned by|習得ポケモン
Learnset (Gen 7)|習得技（第7世代）
Learnset (Gen 3)|習得技（第3世代）
Stats|基本情報
Evolution|進化
Locations|出現場所
HP|HP
Atk|攻撃
Def|防御
SpA|特攻
SpD|特防
Spe|素早さ
BST|合計
Medium Slow|やや遅い
Medium Fast|標準
Fast|早い
Slow|遅い
Female|メス
Male|オス
Blender|ブレンダー
Blend Master|ブレンド名人
Partners bring|相手のきのみ
Pokéblock|ポロック
Feel|なめらかさ
Fed to a Safari Zone feeder|サファリのエサ効果
Natures|性格
Perfect IVs|最高個体値
Purple|むらさき
Gold|金
Red|赤
Blue|青
Green|緑
Yellow|黄
Pink|ピンク
Brown|茶
Gray|灰
Indigo|藍
Olive|オリーブ
Attack|攻撃
Defense|防御
Speed|素早さ
Sp. Def|特防
Sp. Atk|特攻
'''.strip().splitlines())
    # Explicit location/label translations override ambiguous official names such as Blue/Red.
    @lru_cache(maxsize=200000)
    def tr(s,k=''):
        s=' '.join(s.split())
        if not s:return ''
        if k and norm(s) and s.isascii() and norm(s) in d.get(k,{}):return d[k][norm(s)]
        if s in manual:return manual[s]
        if norm(s) and s.isascii() and norm(s) in general:return general[norm(s)]
        for a,b in [('Alolan ','アローラのすがた'),('Galarian ','ガラルのすがた'),('Hisuian ','ヒスイのすがた'),('Paldean ','パルデアのすがた')]:
            if s.startswith(a):return tr(s[len(a):],'pokemon_species')+'（'+b+'）'
        # Preserve unknown words rather than invent translations.
        s=re.sub(r'\bRoute\s+(\d+)\b',r'\1ばんどうろ',s)
        for x,y in sorted(manual.items(),key=lambda p:-len(p[0])):
            if len(x)>=3: s=re.sub(r'(?<![\w])'+re.escape(x)+r'(?![\w])',lambda _:y,s,flags=re.I)
        return s
    def linktext(x):
        # Links identify factual game entities; translate them without copying markup.
        for e in x.xpath('.//a'):
            k={'pokedex':'pokemon_species','moves':'move','abilities':'ability','items':'item'}.get((e.get('href') or '').split('.')[0],'')
            val=tr(tx(e),k)
            if val:
                for child in list(e):e.remove(child)
                e.text=val
        for e in x.xpath('.//img'):
            if e.get('alt'): e.tail=e.get('alt')+' '+(e.tail or '')
        return tr(' '.join(' '.join(x.itertext()).split()))
    def field(label,values): return [tr(label),values if isinstance(values,list) else tr(values)]
    output=ROOT/'site/data';output.mkdir(parents=True,exist_ok=True)
    for old in output.glob('*.json'): old.unlink()
    manifest={}
    def write(k,rows):
        # Separate lightweight searchable index and detail files, loaded on demand.
        idx=[];chunk=[]; chunks=[]
        for i,r in enumerate(rows):
            name,en,cat,fields=r
            search=' '.join([name,en,cat]+[str(v) for _,v in fields])
            idx.append([name,en,cat,len(chunks),len(chunk),search[:8000]])
            chunk.append(fields)
            if len(chunk)>=25:
                chunks.append(chunk);chunk=[]
        if chunk:chunks.append(chunk)
        dump(output/(k+'.json'),idx)
        for i,c in enumerate(chunks):dump(output/(k+'-'+str(i)+'.json'),c)
        manifest[k]={'count':len(rows),'chunks':len(chunks)}
        print(k,len(rows),flush=True)
    for k in ['pokedex','encounters','statics','items','trainers','moves','abilities','pokeblocks','shinies']:
        rows=[];raw=(a.source/(k+'.html')).read_text()
        for c in cards(raw):
            h=first(c,'./h2')
            if h is None:continue
            fields=[];cat=''
            if k=='pokedex':
                forms=nodes(h,'formswap') or [h]
                for f in forms:
                    en=ntext(f,'mon-name') or tx(f)
                    if not en:continue
                    types=[tr(x.get('alt',''),'type') for x in f.xpath('.//img['+cls('typeicon')+']')]
                    cat=' / '.join(types);fields=[['全国図鑑番号',ntext(h,'card-num')],['タイプ',cat]]
                    ff=f.get('data-form','0')
                    for p in nodes(c,'panel'):
                        if p.get('data-form','0')!=ff:continue
                        pid=p.get('data-panel')
                        if pid in ('stats','evo'):
                            for r in nodes(p,'row'):
                                lbl=ntext(r,'row-label');v=next(iter(nodes(r,'row-value')),None)
                                if v is None:continue
                                if nodes(v,'statline'):
                                    vals=[tr(tx(z).replace(tx(first(z,'./b')),''))+' '+tx(first(z,'./b')) for z in v.xpath('.//span[b]')]
                                    fields.append(field(lbl,vals))
                                else:fields.append(field(lbl,linktext(v)))
                        elif pid in ('moves','moves3'):
                            for col in nodes(p,'movecol'):
                                label=('第3世代 ' if pid=='moves3' else '第7世代 ')+tr(text(col,'./h3'))
                                fields.append([label,[linktext(li) for li in col.xpath('.//li')]])
                        elif pid=='where':
                            for b in nodes(p,'block'):fields.append(field(text(b,'./h3'),[linktext(li) for li in b.xpath('.//li')]))
                    rows.append([tr(en,'pokemon_species'),en,cat,fields])
                continue
            if k=='encounters':
                en=tx(h)
                for block in nodes(c,'time-block'):
                    time=ntext(block,'time-label')
                    for method in nodes(block,'method'):
                        label=tr(time)+' / '+tr(text(method,'./h3'))
                        vals=[]
                        for li in method.xpath('.//li'):
                            mon=ntext(li,'mon')
                            vals.append(' | '.join([tr(mon,'pokemon_species'),ntext(li,'pct'),ntext(li,'lv')]))
                        if vals:fields.append([label,vals])
                if not fields:continue
                cat='出現場所'
                name=tr(en,'location')
            elif k=='trainers':
                en=' '.join(h.xpath('./text()')).strip();name=tr(en);cat=tr(ntext(h,'card-num'))
                buttons=nodes(c,'formpill')
                for p in nodes(c,'panel'):
                    form=p.get('data-form','0');label=next((tx(b) for b in buttons if b.get('data-form')==form),form)
                    vals=[]
                    for m in nodes(p,'mon-card'):
                        mon=tr(text(m,'.//h4'),'pokemon_species')
                        meta=next(iter(nodes(m,'meta')),None)
                        info=linktext(meta) if meta is not None else ''
                        moves=[linktext(li) for li in m.xpath('.//li')]
                        vals.append(' | '.join([mon,info]+moves))
                    if vals:fields.append([tr(label),vals])
            else:
                en=ntext(h,'mon-name') or text(h,'./a') or ' '.join(h.xpath('./text()')).strip() or tx(h)
                typ={'statics':'pokemon_species','items':'item','moves':'move','abilities':'ability','pokeblocks':'item','shinies':'pokemon_species'}[k];name=tr(en,typ)
                cat=' / '.join(tr(tx(b)) for b in nodes(h,'badge'))
                if k=='moves':
                    cat=' / '.join(tr(im.get('alt',''),'type') for im in h.xpath('.//img'))
                for dt in c.xpath('.//dt'):
                    dd=dt.getnext()
                    if dd is None or dd.tag!='dd':continue
                    links=dd.xpath('.//li')
                    fields.append(field(tx(dt),[linktext(li) for li in links] if links else linktext(dd)))
                for b in nodes(c,'block'):
                    lis=b.xpath('.//li')
                    if lis: fields.append(field(text(b,'./h3'),[linktext(li) for li in lis]))
                for t in c.xpath('.//table'):
                    headings=[tr(tx(th)) for th in t.xpath('.//thead//th')]
                    if headings:fields.append([' / '.join(headings),[' | '.join(linktext(td) for td in row.xpath('./td')) for row in t.xpath('.//tbody/tr')]])
                if k=='shinies': fields.append(['確認','色違いの差分は画像を掲載している原典で確認できます。'])
            if en:rows.append([name,en,cat,fields])
        write(k,rows)
    # Multipliers: numeric facts, not upstream imagery.
    t=html.parse(str(a.source/'typechart.html'));table=first(t,'//table')
    types=[tr(x.get('alt',''),'type') for x in table.xpath('.//thead//img')]
    chart=[[tr(r.xpath('./th/img/@alt')[0],'type')]+[float(td.get('title').rsplit('x',1)[1]) for td in r.xpath('./td')] for r in table.xpath('.//tbody/tr')]
    dump(output/'typechart.json',{'types':types,'rows':chart});manifest['typechart']={'count':len(chart)}
    # Article prose is not licensed for redistribution. Independently written notes live in the UI.
    for k in ['walkthrough','breeding','features','faq','completion','credits','download']:
        raw=(a.source/(k+'.html')).read_text();t=html.fromstring(raw)
        heads=[]
        if k=='walkthrough':
            for s in t.xpath('//main//section[@id]'):
                e=text(s,'./h2')
                if e:heads.append([tr(e),e,'攻略地点',[['原典', 'https://pokemonhns-development.github.io/pokehns-expansion-documentation/walkthrough.html#'+s.get('id')]]])
        write(k,heads)
    dump(output/'manifest.json',manifest)
if __name__=='__main__':main()
