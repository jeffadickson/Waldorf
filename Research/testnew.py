from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 t=b.new_page(viewport={'width':390,'height':820},has_touch=True,is_mobile=True);errs=[]
 t.on('pageerror',lambda e:errs.append(str(e)));t.goto(Path('Waldorf-Time-Machine.html').resolve().as_uri())
 t.wait_for_function('get(L.value).naturalWidth && get(R.value).naturalWidth')
 t.screenshot(path='mobile.jpg')
 t.tap('#trail');t.wait_for_function('get(R.value).naturalWidth>0')
 assert t.evaluate("R.value=='1' && !$('lot').checked")
 bb=t.locator('#view').bounding_box();sx=bb['x']+bb['width']/2;sy=bb['y']+150
 client=t.context.new_cdp_session(t)
 for k,j in [('touchStart',0),('touchMove',90),('touchEnd',0)]:
  client.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':sx+j,'y':sy}] if k!='touchEnd' else []})
 t.wait_for_function('split.value>650',timeout=2000)
 for i in range(15):
  t.select_option('#right',str(i));t.wait_for_function('get(R.value).naturalWidth>0')
 t.tap('#home');t.tap('#swap');t.tap('#more');t.tap('#less');t.tap('#reset');t.tap('#fade');t.tap('#fade');t.tap('#wide')
 t.set_viewport_size({'width':1280,'height':850});t.tap('#trail');t.screenshot(path='desktop.jpg')
 print('OK',t.evaluate('cache.size'),errs)
