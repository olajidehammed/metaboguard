"""Offline browser smoke test. Requires Playwright and Chromium."""
from pathlib import Path
import json, sys, shutil, math
from playwright.sync_api import sync_playwright
app = Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).parent).resolve()
cases = json.loads((app/'synthetic_test_vectors.json').read_text())
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name); print('PASS | '+name)
with sync_playwright() as p:
    exe=shutil.which('chromium') or shutil.which('google-chrome')
    browser=p.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else p.chromium.launch()
    print('Browser version:',browser.version)
    ctx=browser.new_context(offline=True,viewport={'width':1280,'height':900})
    page=ctx.new_page(); errors=[]; requests=[]
    page.set_default_timeout(5000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    html=(app/'index.html').read_text(encoding='utf-8')
    page.set_content(html,wait_until='load')
    check('HTML loads in offline browser via injected content',page.title()=='MetaboGuard | Research workspace')
    check('Default route M3','route: M3' in page.locator('#result').inner_text())
    # Actual DOM output, against Python reference vectors at displayed precision.
    labels=['Complete_input_only','Mean_imputation','Shared_fallback','Guarded_fallback']
    for c in cases:
        x=c['input']
        page.locator('#age').fill(str(x['age'])); page.locator('#sex').select_option(str(x['sex']))
        for k in ('bmi','waist'):page.locator('#'+k).fill('' if x[k] is None else str(x[k]))
        page.locator('#run').click()
        assert 'route: '+c['route'] in page.locator('#result').inner_text(),c
        vals=page.locator('#result tbody tr td:nth-child(2)').all_inner_texts()
        assert len(vals)==4
        for label,val in zip(labels,vals):
            exp=c['expected'][label]
            if exp is None:assert val=='Withheld',(c,label,val)
            else: assert abs(float(val.rstrip('%'))-100*exp)<=.0050000001,(c,label,val,exp)
    check('30 DOM routing cases / 120 displayed policy estimates',True)
    page.locator('#bmi').fill('-1');page.locator('#run').click();check('Invalid anthropometry rejected',page.locator('#result .error').count()==1)
    page.locator('#age').fill('');page.locator('#run').click();check('Missing age rejected',page.locator('#result .error').count()==1)
    page.locator('#reset').click();check('Reset restores valid example',page.locator('#result .error').count()==0 and 'route: M3' in page.locator('#result').inner_text())
    page.locator('#bmi').fill('1000');page.locator('#run').click();check('Extrapolation warning displayed','Outside observed' in page.locator('#result').inner_text())
    page.locator('#tab-lab').click();check('Measurement lab opens',page.locator('#lab').is_visible() and not page.locator('#engine').is_visible())
    for k in ('ew','eh','ec'):page.locator('#'+k).fill('0')
    page.locator('#simulate').click();check('Zero-error scenario leaves all displayed estimates unchanged',all(float(x)==0 for x in page.locator('#labresult tbody tr td:nth-child(4)').all_inner_texts()))
    page.locator('#ec').fill('6');page.locator('#simulate').click();delta=[float(x) for x in page.locator('#labresult tbody tr td:nth-child(4)').all_inner_texts()];check('Waist perturbation negative controls',delta[0]==delta[1]==0 and delta[2]>0 and delta[3]>0)
    page.locator('#lh').fill('0');page.locator('#simulate').click();check('Impossible height rejected',page.locator('#labresult .error').count()==1)
    page.locator('#tab-evidence').click();check('All six evidence tables rendered',[page.locator('#tables table').nth(i).locator('tbody tr').count() for i in range(6)]==[8,4,24,12,18,9])
    check('Inconclusive primary result disclosed','inconclusive' in page.locator('#evidence').inner_text().lower())
    page.locator('#tab-evidence').focus();page.keyboard.press('ArrowRight');check('Keyboard tab navigation',page.locator('#methods').is_visible())
    check('Geographic and clinical limits disclosed','not been validated for African populations' in page.locator('#methods').inner_text())
    page.locator('#tab-engine').click();page.locator('#age').fill('65');page.close();page=ctx.new_page();page.set_default_timeout(5000);page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r: requests.append(r.url));page.set_content(html,wait_until='load');check('Fresh page clears entered values',page.locator('#age').input_value()=='50' and page.locator('#result tbody tr').count()==4)
    check('No storage API calls in application source',not any(t in html for t in ['localStorage','sessionStorage','indexedDB','document.cookie']))
    page.set_viewport_size({'width':360,'height':800});page.locator('#tab-engine').click();check('Mobile page fits viewport',page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
    page.locator('#tab-evidence').click();check('Mobile evidence tables scroll within page',page.evaluate('document.documentElement.scrollWidth <= innerWidth') and page.locator('#tables .scroll').first.evaluate('(e)=>e.scrollWidth>e.clientWidth'))
    check('No HTTP(S) network requests',not any(u.startswith(('http:','https:')) for u in requests))
    check('No uncaught JavaScript errors',not errors)
    browser.close()
print(f'BROWSER VERDICT: {len(checks)}/{len(checks)} named checks passed; includes 30 DOM routing cases and 120 displayed estimates.')
