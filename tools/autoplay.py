# Plays the whole game in headless Chromium through the ?test hook: the full trip (one flight with the
# turbo held down to check the overshoot), the quiz, and a short trip to every planet. Saves a screenshot
# when each page opens and when it is finished, and fails if a page gets stuck or the page throws.
# Usage: python tools/autoplay.py [WIDTH] [OUTDIR] [CHROME]   (height is 390, a phone held sideways)
import asyncio,sys,os,math,time as T
from playwright.async_api import async_playwright
W=int(sys.argv[1]) if len(sys.argv)>1 else 844;H=390
OUT=sys.argv[2] if len(sys.argv)>2 else 'shots';os.makedirs(OUT,exist_ok=True)
CHROME=sys.argv[3] if len(sys.argv)>3 else None
URL='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))+'?test'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':CHROME} if CHROME else {}),args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':W,'height':H});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(URL);await pg.wait_for_timeout(800);m=pg.mouse;n=[0];log=[]
        ev=lambda js:pg.evaluate(js)
        async def S(): return await ev("(()=>{var s=__pianeti.S();return {t:s.t,pl:s.pl,done:s.done,n:s.n,jumps:s.jumps,tok:s.tok,spin:s.spin,got:s.got,hot:s.hot,cold:s.cold,marks:s.marks&&s.marks.map(x=>x.done),qi:s.qi,right:s.right,over:s.over,rev:s.rev,loops:s.loops,a:s.a,b:s.b,si:__pianeti.si()}})()")
        async def shot(tag):
            n[0]+=1;await pg.screenshot(path=f'{OUT}/{W}_{n[0]:03d}_{tag}.png')
        async def tap(x,y):
            await m.move(x,y);await m.down();await pg.wait_for_timeout(90);await m.up();await pg.wait_for_timeout(60)
        async def until(cond,timeout,step=150):
            t0=T.time()
            while T.time()-t0<timeout:
                s=await S()
                if cond(s): return s
                await pg.wait_for_timeout(step)
            raise RuntimeError('stuck: '+str(await S()))
        async def wait_new(prev_si,prev_t,timeout=30):
            return await until(lambda s:(s['si'],s['t'])!=(prev_si,prev_t),timeout)
        async def play_page(s,turbo=False):
            t=s['t']
            if t=='rock':
                g=await ev("__pianeti.rockG()");rk=await ev("__pianeti.rockRocket()")
                if s['pl']==0:
                    await m.move(g['x']-g['r']-80,g['y']);await m.down();await until(lambda s:s['hot'],12);await m.up()
                    await m.move(g['x']+g['r']+80,g['y']);await m.down();await until(lambda s:s['cold'],12);await m.up()
                if s['pl']==3:
                    for k,ang in enumerate((-1.3,1.3)):
                        await m.move(g['x']+math.sin(ang)*(g['r']+80),g['y']-math.cos(ang)*(g['r']+80));await m.down()
                        await until(lambda s,k=k:s['marks'][k],12);await m.up()
                await shot(f"rock{s['pl']}_fatto");await pg.wait_for_timeout(600);await tap(rk['x'],rk['y'])
            elif t=='fly':
                if turbo:
                    await m.move(W-100,H-96);await m.down();await until(lambda s:s['t']!='fly' or (s['over'] or 0)>0.3,40);await shot('volo_sorpasso')
                    await until(lambda s:s['t']!='fly' or s['rev'],20);await shot('volo_ritorno');await until(lambda s:s['t']!='fly',40);await m.up()
                else:
                    await m.move(220,140);await m.down();await pg.wait_for_timeout(2500);await shot('volo')
                    await until(lambda s:s['t']!='fly',45);await m.up()
                return
            elif t=='moon':
                for x in (0.6,0.85,0.5):
                    await tap(W*x,250);await pg.wait_for_timeout(1100)
                    if x==0.85: await shot('luna_salto')
                    await pg.wait_for_timeout(1200)
                await until(lambda s:s['jumps']==3,8);await shot('luna_fatto')
            elif t=='line':
                await pg.wait_for_timeout(600)
                while (await S())['n']<7:
                    await tap(W*0.5,H*0.8);await pg.wait_for_timeout(520)
                await pg.wait_for_timeout(900);await shot('fila_fatta');r=await ev("__pianeti.lineRocket()");await tap(r['x'],r['y'])
            elif t=='map':
                await shot('mappa');return
            elif t=='ven':
                c=await ev("__pianeti.venC()");await m.move(c['x']-c['r'],c['y']-c['r']);await m.down()
                for row in range(-6,7):
                    y=c['y']+row*c['r']/6.5
                    await m.move(c['x']-c['r'],y,steps=4);await m.move(c['x']+c['r'],y,steps=14)
                    if (await S())['done']: break
                await m.up();await until(lambda s:s['done'],8);await pg.wait_for_timeout(1800);await shot('venere_fatto');r=await ev("__pianeti.jupRocket()");await tap(r['x'],r['y'])
            elif t=='sun':
                await pg.wait_for_timeout(1500)
                for x in (0.36,0.56,0.76): await tap(W*x,250);await pg.wait_for_timeout(600)
                await pg.wait_for_timeout(900);await shot('sole_fatto');await tap(86,92)
            elif t=='jup':
                a=await ev("__pianeti.jupTok(0)");bb=await ev("__pianeti.jupTok(1)")
                await m.move(a['x'],a['y']+40);await m.down();await until(lambda s:s['tok'][0],15);await m.up()
                await m.move(bb['x'],bb['y']+40);await m.down();await until(lambda s:(s['spin'] or 0)>0,15);await m.up();await pg.wait_for_timeout(1200);await shot(f"gas{s['pl']}_macchia")
                await until(lambda s:s['tok'][1],8);await pg.wait_for_timeout(500);await tap(86,92)
            elif t=='sat':
                gt=await ev("__pianeti.satGate()");await m.move(100,230);await m.down()
                while (await S())['got']<12:
                    for y in (150,172,194,238,260,282):
                        await m.move(W-70,y,steps=30);await m.move(100,y,steps=30)
                        if (await S())['got']>=12: break
                await shot('saturno_anelli');await m.move(gt['x'],gt['y'],steps=25);await pg.wait_for_timeout(900);await m.up()
            elif t=='ura':
                L=await ev("__pianeti.uraLim()");await m.down()
                while not (await S())['done']:
                    await m.move(L['lo'],H*0.52,steps=20);await pg.wait_for_timeout(500);await m.move(L['hi'],H*0.52,steps=20);await pg.wait_for_timeout(500)
                await m.up();await pg.wait_for_timeout(800);await shot('urano_fatto');r=await ev("__pianeti.jupRocket()");await tap(r['x'],r['y'])
            elif t=='quiz':
                await pg.wait_for_timeout(600)
                while not (await S())['done']:
                    q=await ev("(()=>{var s=__pianeti.S();return {a:s.list[s.qi].a,o:s.order,qi:s.qi}})()")
                    wrong=[j for j in range(3) if q['o'][j]!=q['a']][0];right=q['o'].index(q['a'])
                    pw=await ev(f"__pianeti.quizPos({wrong})");pr=await ev(f"__pianeti.quizPos({right})")
                    await tap(pw['x'],pw['y']);await pg.wait_for_timeout(500)
                    if q['qi']==0: await shot('quiz_sbagliato')
                    await tap(pr['x'],pr['y']);await pg.wait_for_timeout(700)
                    if q['qi']==0: await shot('quiz_giusto')
                    await until(lambda s,qi=q['qi']:s['done'] or s['qi']!=qi,6)
                await pg.wait_for_timeout(900);await shot('quiz_fatto');h=await ev("__pianeti.quizHome()");await tap(h['x'],h['y'])
            elif t=='end':
                await pg.wait_for_timeout(1500);await tap(W*0.5,200)
            elif t=='home': return
        async def run_plan(start_tap,label,turbo_on=None):
            await pg.wait_for_timeout(1300);await start_tap();s=await wait_new(-1,'home',10);count=0
            while s['t']!='home':
                count+=1;log.append((label,s['t'],s.get('pl'),s.get('b')))
                await pg.wait_for_timeout(700);await shot(f"{label}_{s['t']}{'' if s.get('pl') is None else s['pl']}")
                prev=(s['si'],s['t'])
                await play_page(s,turbo=(turbo_on is not None and s['t']=='fly' and s.get('b')==turbo_on))
                s=await until(lambda x:(x['si'],x['t'])!=prev,60)
            return count
        async def tap_home(k):
            L=await ev("__pianeti.homeLayout()");pt=[x for x in L if x['k']==k][0];await tap(pt['x'],pt['y'])
        r=await ev("__pianeti.homeRocket()")
        if not os.environ.get('SKIP_GIRO'):
            c=await run_plan(lambda:tap(r['x'],r['y']),'giro',turbo_on=0);print('giro completo: pagine',c,flush=True)
        await pg.wait_for_timeout(1200);await shot('home_dopo_giro')
        qz=await ev("__pianeti.homeQuiz()");c=await run_plan(lambda:tap(qz['x'],qz['y']),'quiz');print('quiz: pagine',c,flush=True)
        for k in (1,3,6,7,9,4):
            c=await run_plan(lambda k=k:tap_home(k),f'solo{k}');print('gita',k,'pagine',c,flush=True)
        await pg.wait_for_timeout(800);await shot('home_fine')
        print('sequenza:',' > '.join(f"{t}{'' if pl is None else pl}" for l,t,pl,bb in log if l=='giro'))
        print('errori:',errs);await b.close()
        if errs: sys.exit(1)
asyncio.run(main())
