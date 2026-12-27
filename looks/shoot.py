import sys,os,json,base64
sys.path.insert(0,'skills/handmade/scripts'); sys.argv=[sys.argv[0]]
import render_check as rc
pages,srv=rc.pages_for('looks/site','1/index.html,2/index.html,3/index.html','/')
b=rc.Browser(rc.find_browser(None),[])
ACT={'1':"document.querySelector('.cmp input').value=0;document.querySelector('.cmp input').dispatchEvent(new Event('input'))",'2':"document.querySelector('#all').click()",'3':"document.querySelector('#go').click()"}
def shot(n,w,act,full):
    t=b.call('Target.createTarget',{'url':'about:blank'})['targetId']; s=b.call('Target.attachToTarget',{'targetId':t,'flatten':True})['sessionId']; ph=w<500
    b.call('Page.enable',{},s); b.call('Emulation.setDeviceMetricsOverride',{'width':w,'height':844 if ph else 800,'deviceScaleFactor':2 if ph else 1,'mobile':ph},s)
    b.call('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-color-scheme','value':'light'}]},s)
    b.call('Page.navigate',{'url':pages[int(n)-1][1]},s); b.wait('Page.loadEventFired',s,20)
    ev=lambda js:b.call('Runtime.evaluate',{'expression':js,'awaitPromise':True,'returnByValue':True},s)
    ev('document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,300)))')
    if act: ev(ACT[n]); ev('new Promise(r=>setTimeout(r,300))')
    p={'format':'webp','quality':78}
    if full:
        h=b.call('Page.getLayoutMetrics',{},s)['cssContentSize']['height']; p.update(captureBeyondViewport=True,clip={'x':0,'y':0,'width':w,'height':min(h,7000),'scale':1})
    d=b.call('Page.captureScreenshot',p,s)['data']; print(f"IMG look{n}-{'phone' if ph else 'desktop'}-{'full' if full else 'screen'}{'-fixed' if act else ''}",d,flush=True)
for n in '123':
    for w in (1280,390): shot(n,w,False,True); shot(n,w,True,False)
b.close(); srv.shutdown()
