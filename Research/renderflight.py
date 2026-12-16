from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,sys,math
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':1152,'height':648});p.on('pageerror',lambda err:print(err,flush=True))
 p.goto(Path('Waldorf/Flyaround.html').resolve().as_uri());p.wait_for_function('ready');p.evaluate("pause();angle=Math.PI;draw()");p.screenshot(path='flightcheck.jpg')
 p.select_option('#view',index=1);p.click('#north');p.screenshot(path='northcheck.jpg');p.click('#south');p.select_option('#view',index=0)
 p.evaluate("document.querySelector('#controls').style.display='none';dist=490")
 if len(sys.argv)>1:
  pr=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','fast','-movflags','+faststart','Waldorf/Waldorf-Orbit.mp4'],stdin=subprocess.PIPE)
  for i in range(720):
   p.evaluate('a=>{angle=a;draw()}',math.pi+2*math.pi*i/720)
   pr.stdin.write(p.screenshot(type='jpeg',quality=93))
   if i%100==0:print(i,flush=True)
  pr.stdin.close();assert pr.wait()==0
 b.close()
