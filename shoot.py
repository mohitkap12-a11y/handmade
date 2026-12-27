import sys,os,json
sys.argv=[sys.argv[0]]
import render_check as rc
pages,srv=rc.pages_for('page',os.environ.get('PAGE','index.html'),'/')
b=rc.Browser(rc.find_browser(None),[])
def shot(name,w,h,full,act=None,scheme='light'):
    ph=w<500
    t=b.call('Target.createTarget',{'url':'about:blank'})['targetId']; s=b.call('Target.attachToTarget',{'targetId':t,'flatten':True})['sessionId']
    b.call('Page.enable',{},s); b.call('Emulation.setDeviceMetricsOverride',{'width':w,'height':h,'deviceScaleFactor':2 if ph else 1,'mobile':ph},s)
    b.call('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-color-scheme','value':scheme}]},s)
    b.call('Page.navigate',{'url':pages[0][1]},s); b.wait('Page.loadEventFired',s,30)
    ev=lambda js:b.call('Runtime.evaluate',{'expression':js,'awaitPromise':True,'returnByValue':True},s)
    ev('document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,900)))')
    H=b.call('Page.getLayoutMetrics',{},s)['cssContentSize']['height']
    if full:
        ev("(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0);await new Promise(r=>setTimeout(r,300))})()")
    if act: r=ev(act); ev('new Promise(r=>setTimeout(r,700))')
    p={'format':'webp','quality':80}
    if full:
        top=0; n=0
        while top<H and n<6:
            q=dict(p,captureBeyondViewport=True,clip={'x':0,'y':top,'width':w,'height':min(2400 if not ph else 2600,H-top),'scale':1})
            print(f"IMG {name}-part{n+1}",b.call('Page.captureScreenshot',q,s)['data'],flush=True); top+=q['clip']['height']; n+=1
    else: print(f"IMG {name}",b.call('Page.captureScreenshot',p,s)['data'],flush=True)
    b.call('Target.closeTarget',{'targetId':t})
shot('desktop-first',1280,800,False); shot('desktop',1280,800,True); shot('phone-first',390,844,False); shot('phone',390,844,True)
if os.path.exists('states.json'):
    for n,(w,act) in json.load(open('states.json')).items(): shot('state-'+n,w,844 if w<500 else 800,False,act)
b.close(); srv.shutdown()
