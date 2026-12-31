import json,pathlib
d=pathlib.Path(__file__).resolve().parents[1]/'site/data'
m=json.loads((d/'manifest.json').read_text())
for k in ['pokedex','encounters','items','moves','abilities','statics','trainers','pokeblocks','shinies','walkthrough']:
    idx=json.loads((d/(k+'.json')).read_text())
    assert len(idx)==m[k]['count'] and len(idx)>0,k
    chunks=[json.loads((d/(k+'-'+str(i)+'.json')).read_text()) for i in range(m[k]['chunks'])]
    assert sum(map(len,chunks))==len(idx)
    for r in idx: assert r[0] and r[1] and isinstance(chunks[r[3]][r[4]],list), (k,r[:5])
assert any(r[0]=='ピカチュウ' for r in json.loads((d/'pokedex.json').read_text()))
assert any(r[0]=='29ばんどうろ' for r in json.loads((d/'encounters.json').read_text()))
print('Dataset checks passed')
