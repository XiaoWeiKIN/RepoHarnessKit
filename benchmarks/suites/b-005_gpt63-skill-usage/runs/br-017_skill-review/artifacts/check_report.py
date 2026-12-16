from pathlib import Path
import sys,csv
from playwright.sync_api import sync_playwright
v=Path(sys.argv[1])
assert len(list(csv.reader(open(v/'skill-review.csv',encoding='utf-8-sig'))))==49
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True)
 for width in [1280,390]:
    p=b.new_page(viewport={'width':width,'height':950})
    errs=[]
    p.on('pageerror',lambda e:errs.append(str(e)))
    p.goto((v/'skill-review.html').as_uri())
    assert not errs,errs
    assert p.evaluate('document.documentElement.scrollWidth')<=width
    p.screenshot(path=f'checked-{width}.png')
    assert p.locator('tr').count()==9
    for key in ['first','later','tokens']:
        p.locator('button[value='+key+']').click()
        assert p.locator('.bar').count()==4
    seen=set()
    for task in ['arch','kit','docs','research','design','ep','case','bench']:
        p.select_option('#task',task)
        for arm in 'ABCD':
            p.select_option('#arm',arm)
            assert p.locator('li').count()==6
            seen.add(p.locator('#meta').inner_text().split()[0])
    assert len(seen)==32 and not errs
    print(width,len(seen))
 b.close()
