import sys,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
v=Path(sys.argv[1])
assert len(list(csv.reader(open(v/'dskit.csv',encoding='utf-8-sig'))))==37
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True)
 for w in [1280,390]:
    p=b.new_page(viewport={'width':w,'height':890})
    err=[];p.on('pageerror',lambda e:err.append(str(e)))
    p.goto((v/'dskit.html').as_uri())
    assert not err,err
    assert p.evaluate('document.documentElement.scrollWidth')<=w
    assert p.locator('#tot tr').count()==5
    p.screenshot(path='dskit-'+str(w)+'.png')
    for key in ['tokens','first','seconds','ok']:
        p.locator('button[value='+key+']').click()
        assert p.locator('#tasks tr').count()==7
    for key,n in [('diff',6),('all',36),('fail',2),('pass',28),('example',6)]:
        p.locator('#scope').select_option(key)
        assert p.locator('#checks tr').count()==n+1,(key,p.locator('#checks tr').count())
    p.locator('#task').select_option('limits')
    assert p.locator('#checks tr').count()==2
    p.locator('summary').nth(1).click()
    assert 'MaxInt' in p.locator('pre').nth(1).inner_text()
    assert not err,err
    print('verified',w)
 b.close()
