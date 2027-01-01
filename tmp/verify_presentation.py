from pathlib import Path
import math
import re

root = Path(__file__).resolve().parent.parent
s = (root / 'prezentacja_nasdaq100.tex').read_text(encoding='utf-8')
frames = re.findall(r'\\begin\{frame\}.*?\\end\{frame\}', s, re.S)
assert len(frames) == 29
assert len(re.findall(r'\\note\{', s)) == 29
assert 'Poisson' not in s
for frame in frames[3:-1]:
    assert r'\wniosek{' in frame
    assert r'\ozn{' in frame
    assert r'\zrodla{' in frame
    keys = re.findall(r'\\odn\{(\w+)\}',frame)
    footnotes = re.findall(r'\\przypis\{(\w+)\}',frame)
    assert set(keys) <= set(footnotes), (keys,footnotes)
definitions = re.findall(r'\{Definicja (\d+)\.',s)
assert [int(x) for x in definitions] == list(range(1,16)),definitions
assert re.findall(r'\{Twierdzenie (\d+)\.',s) == ['1','2','3','4']
assert re.findall(r'\{Lemat (\d+)\.',s) == ['1','2']
assert len(re.findall(r'\\wniosek\{',s)) == 25
assert 'Pytania do dyskusji' in frames[-1]
assert math.isclose((1.01**2*0.9-1)*100,-8.191)
assert math.isclose(100*30/(30+10),75)
prices = [20000,20200,20100,20500]
logs = [math.log(b/a) for a,b in zip(prices,prices[1:])]
assert math.isclose(sum(logs), math.log(prices[-1]/prices[0]),abs_tol=1e-14)
for g,h,lam in [(2,.3,1),(-5,2,0),(0,1,7)]:
    w = -g/(h+lam)
    q = lambda x:g*x+.5*(h+lam)*x*x
    assert q(w) < q(w+.1) and q(w) < q(w-.1)
for B in [2,3,100]:
    for rho in [0,.2,.8]:
        assert math.isclose((B*2+B*(B-1)*rho*2)/B**2,2*(rho+(1-rho)/B))
print('Sprawdzono numerację, odsyłacze, kompletność 29 slajdów i przykłady rachunkowe.')
