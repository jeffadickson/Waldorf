from playwright.sync_api import sync_playwright
import pathlib
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 t=b.new_page(viewport={'width':390,'height':810});t.on('pageerror',lambda e:print(e));t.goto(pathlib.Path('Waldorf.html').resolve().as_uri());t.screenshot(path='phone.png');t.select_option('select',index=1);print(t.evaluate('[air.style.opacity,streets.style.opacity,...Array.from(document.images,i=>i.naturalWidth)]'));t.get_by_text('Overview').click()
