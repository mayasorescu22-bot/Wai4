import asyncio,json,base64,pathlib
INDEX=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()
HERE=pathlib.Path(__file__).resolve().parent
from playwright.async_api import async_playwright
PNG=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==')
R=[]
def ok(c,m):R.append(('PASS' if c else 'FAIL')+' '+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':1366,'height':860})
    await ctx.add_init_script(path=str(HERE/'mock.js'))
    pg=await ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    U=INDEX
    await pg.goto(U);await pg.wait_for_timeout(1500)
    ev=pg.evaluate
    ok(await ev("!!document.querySelector('#pg-overview.on .hero')"),'overview renders')
    ok(await ev("document.querySelectorAll('#pg-overview tbody tr').length===5"),'5 slots')
    # sidebar
    await pg.click('#tog');await pg.wait_for_timeout(450);ok(not await ev("document.getElementById('sb').classList.contains('open')"),'sidebar collapses')
    await pg.hover('#sb a[href="#verify"]');await pg.wait_for_timeout(200);ok(await ev("document.getElementById('tip').classList.contains('on')"),'tooltip on rail')
    await pg.click('#tog');await pg.wait_for_timeout(450);ok(await ev("document.getElementById('sb').classList.contains('open')"),'sidebar expands')
    await pg.click('#lgrp');ok(await ev("document.querySelector('#sb .sub').hidden"),'lessons group collapses');await pg.click('#lgrp')
    await pg.click('#lng');ok('Overview' in await pg.inner_text('#sb'),'UI switches to EN');await pg.click('#lng');ok('Prezentare' in await pg.inner_text('#sb'),'UI back to RO')
    th0=await ev("document.documentElement.dataset.theme||''");await pg.click('#swn');th1=await ev("document.documentElement.dataset.theme");ok(th1 in('dark','light') and th1!=th0,'night mode toggles '+th0+'->'+th1);await pg.click('#swn')
    await pg.keyboard.press('Control+k');await pg.wait_for_timeout(200);ok(await ev("document.activeElement&&document.activeElement.id==='gsq'"),'Ctrl+K focuses search')
    await pg.keyboard.type('nucleu');await pg.keyboard.press('Enter');await pg.wait_for_timeout(400)
    ok(await ev("location.hash==='#source'"),'search goes to source');ok('potriviri' in await pg.inner_text('#scount'),'search counts matches: '+await pg.inner_text('#scount'))
    await pg.click('.sn.cit');await pg.wait_for_timeout(300);ok(await ev("document.getElementById('panel').classList.contains('on')"),'cited sentence opens panel')
    await pg.keyboard.press('Escape');await pg.wait_for_timeout(300);ok(not await ev("document.getElementById('panel').classList.contains('on')"),'Escape closes panel')
    # create with files
    await ev("location.hash='create'");await pg.wait_for_timeout(300)
    await pg.set_input_files('#fin',[str(HERE/'foto.txt')]);await pg.wait_for_timeout(300)
    await pg.set_input_files('#fin',files=[{'name':'pagina.png','mimeType':'image/png','buffer':PNG}]);await pg.wait_for_timeout(300)
    ok(await ev("document.querySelectorAll('#flist .fi').length===2"),'2 files listed')
    await pg.click('[data-fd="0"]');ok('pagina' in await ev("document.querySelector('#flist .fi .fn b').textContent"),'reorder works')
    await pg.fill('#paste','Telefon 0722 123 456. Stomatele sunt pori mici de pe suprafața frunzei. Prin stomate intră dioxidul de carbon necesar fotosintezei.')
    await ev("window.__vtype='timeline'")
    await pg.click('#gen');await pg.wait_for_timeout(2500)
    ok(await ev("location.hash==='#watch'"),'generate -> watch')
    st=await ev("JSON.parse(localStorage.getItem('l60.v2'))");L=st['lessons'][st['cur']]
    ok(L['mode']=='ai','mode ai');ok(any('Text transcris' in s['text'] for s in L['sents']),'OCR text used')
    ok(not any('0722' in s['text'] for s in L['sents']),'phone redacted')
    bad=[c for c in L['claims'].values() if 'S999' in c['src']];ok(bad and bad[0]['status']=='unsupported','fabricated citation -> unsupported')
    ok(L['visual']['type']=='timeline','timeline type');ok(all(l['state']=='done' for l in L['log']),'all stages done')
    # watch
    await pg.click('#cplay');await pg.wait_for_timeout(1500);t1=await ev("document.getElementById('ctm').textContent");ok(not t1.startswith('0:00'),'playback advances '+t1)
    ok(await ev("window.__spoken.length>0"),'tts spoke');
    await pg.click('#cplay');t2=await ev("document.getElementById('ctm').textContent");await pg.wait_for_timeout(600);ok(t2==await ev("document.getElementById('ctm').textContent"),'pause holds')
    await pg.click('#cdots button:nth-child(3)');await pg.wait_for_timeout(200);ok(await ev("document.getElementById('scn').textContent.startsWith('3/')"),'scene dot jump')
    await pg.click('#cplay');await pg.wait_for_timeout(300)
    await ev("document.querySelector('#psvg .hs').dispatchEvent(new MouseEvent('click',{bubbles:true}))");await pg.wait_for_timeout(300)
    ok(await ev("document.getElementById('panel').classList.contains('on')"),'hotspot opens panel');ok(not await ev("P_playing_probe=0"),'')
    await pg.click('#pnB .chip');await pg.wait_for_timeout(200)   # navigate to related node inside panel
    await pg.click('#pnX');await pg.wait_for_timeout(500);t3=await ev("document.getElementById('ctm').textContent");await pg.wait_for_timeout(700)
    ok(t3!=await ev("document.getElementById('ctm').textContent"),'resumes after nested panel close')
    await pg.click('#cplay')
    await pg.click('.cl');await pg.wait_for_timeout(200);ok(await ev("document.getElementById('panel').classList.contains('on')"),'subtitle claim opens panel');await pg.click('#pnX')
    await pg.focus('#stage');await pg.keyboard.press('ArrowRight');await pg.wait_for_timeout(100)
    await pg.select_option('#cvsel','claude:airy');ok((await ev("JSON.parse(localStorage.getItem('l60.v2')).vsel_ro"))=='claude:airy','voice select saved')
    await pg.click('#cfs');await pg.wait_for_timeout(200)
    # infographic each type
    for ty in ['cell','cycle','process','formula','chart','map','conceptmap']:
      await ev(f"window.__vtype='{ty}'");await ev("location.hash='create'");await pg.wait_for_timeout(200);await pg.click('#gen');await pg.wait_for_timeout(1800)
      await ev("location.hash='infographic'");await pg.wait_for_timeout(300)
      n=await ev("document.querySelectorAll('#igsvg .hs').length");ok(n>=3,f'infographic {ty}: {n} hotspots')
    await ev("document.querySelector('#igsvg .hs').dispatchEvent(new MouseEvent('click',{bubbles:true}))");await pg.wait_for_timeout(200);ok(await ev("document.getElementById('panel').classList.contains('on')"),'infographic hotspot panel');await pg.click('#pnX')
    # verify
    await ev("location.hash='verify'");await pg.wait_for_timeout(300)
    for f in ['verified','review','unsupported','removed','error','all']:
      await pg.click(f'[data-vf={f}]');await pg.wait_for_timeout(80)
    await ev("document.querySelector('.vr').open=true")
    for a in ['ok','err','restore','rm','restore']:
      await pg.click(f'.vr[open] [data-act={a}]');await pg.wait_for_timeout(150);await ev("document.querySelector('.vr').open=true")
    await pg.click('#vfail');await pg.wait_for_timeout(1500);ok(await ev("!!document.querySelector('.fbx')"),'failure case shows box')
    n=await ev("document.querySelectorAll('.fbx li').length");ok(n==3,f'failure items {n}')
    await pg.click('#vfail');await pg.wait_for_timeout(400);ok(not await ev("!!document.querySelector('.fbx')"),'failure undo')
    await pg.click('#vre');await pg.wait_for_timeout(800)
    await pg.click('#vdl');await pg.wait_for_timeout(300);ok(await ev("window.__saved.length>0"),'report download')
    # EN translation
    await ev("location.hash='watch'");await pg.wait_for_timeout(300);await pg.click('[data-cl=en]');await pg.wait_for_timeout(800)
    ok((await pg.inner_text('#pg-watch h1')).startswith('EN '),'EN translation applied')
    await pg.click('[data-cl=src]');await pg.wait_for_timeout(300)
    # test
    await ev("location.hash='test'");await pg.wait_for_timeout(300)
    for i in range(3): await pg.click(f'.op[data-pre=i][data-q="{i}"][data-o="0"]');await pg.wait_for_timeout(80)
    ok(await ev("!!document.querySelector('.score')"),'quiz summary');await pg.click('[data-goscene]');await pg.wait_for_timeout(400);ok(await ev("location.hash==='#watch'"),'revisit scene from quiz')
    await ev("location.hash='test'");await pg.wait_for_timeout(300);await pg.click('#qre');await pg.click('[data-tm=ret]')
    for s in range(5):
      await pg.click(f'[data-rs="{s}"]');await pg.wait_for_timeout(80)
      for i in range(3): await pg.click(f'.op[data-pre=r][data-q="{i}"][data-o="{s%2}"]');await pg.wait_for_timeout(50)
    ok('5/5' in await pg.inner_text('#tbody'),'5 students recorded')
    # bibliography + credits
    await ev("location.hash='source'");await pg.wait_for_timeout(300);ok(await ev("document.querySelectorAll('#bibcard .bib li').length>=1"),'bibliography on source page')
    await ev("location.hash='watch'");await pg.wait_for_timeout(300);ok(await ev("document.querySelectorAll('#pg-watch aside .bib li').length>=1"),'sources in watch sidebar')
    await ev("document.getElementById('cscr').value=1000;document.getElementById('cscr').dispatchEvent(new Event('input'))");await pg.wait_for_timeout(200)
    ok(not await ev("document.getElementById('cred').hidden"),'end credits show sources')
    await pg.click('#credr');await pg.wait_for_timeout(300);ok(await ev("document.getElementById('cred').hidden"),'replay from credits');await pg.click('#cplay')
    # evaluate
    await ev("location.hash='evaluate'");await pg.wait_for_timeout(400);ok('77%' in await pg.inner_text('#pg-evaluate'),'eval local 77%')
    await pg.click('#erun');await pg.wait_for_timeout(1000);txt=await pg.inner_text('#pg-evaluate .ev2');ok(txt.count('%')>4,'eval AI column')
    await pg.fill('#gclaim','Afirmație de test');await pg.click('#gadd');await pg.wait_for_timeout(200);ok(await ev("document.querySelectorAll('.gt tbody tr').length===31"),'custom case added')
    await ev("document.querySelector('.gt').closest('details').open=true");await pg.click('[data-gdel]');await pg.wait_for_timeout(200);ok(await ev("document.querySelectorAll('.gt tbody tr').length===30"),'custom case deleted')
    # pitch persistence
    await ev("location.hash='pitch'");await pg.wait_for_timeout(300);await pg.fill('#u-who','profesoară de biologie');await pg.wait_for_timeout(700)
    await pg.reload();await pg.wait_for_timeout(1200);await ev("location.hash='pitch'");await pg.wait_for_timeout(300)
    ok(await pg.input_value('#u-who')=='profesoară de biologie','pitch field persists after reload')
    # role
    await pg.click('#prof');await ev("location.hash='verify'");await pg.wait_for_timeout(300);ok(not await ev("!!document.querySelector('[data-act]')"),'student role hides review tools');await pg.click('#prof')
    # mobile
    m=await b.new_context(viewport={'width':375,'height':760});await m.add_init_script(path=str(HERE/'mock.js'));mp=await m.new_page();mp.on('pageerror',lambda e:errs.append('M '+str(e)))
    for h in ['overview','create','watch','infographic','source','verify','test','evaluate','pitch']:
      await mp.goto(U+'#'+h);await mp.wait_for_timeout(700)
      w=await mp.evaluate("document.documentElement.scrollWidth");ok(w<=376,f'mobile {h} no overflow ({w})')
    await mp.click('#mopen');await mp.wait_for_timeout(450);ok(await mp.evaluate("document.getElementById('sb').classList.contains('open')"),'mobile drawer opens')
    await mp.click('#gsq');await mp.set_viewport_size({'width':375,'height':500});await mp.wait_for_timeout(300)
    ok(await mp.evaluate("document.activeElement&&document.activeElement.id==='gsq'"),'mobile search keeps focus when keyboard resizes')
    print('ERRORS:',errs or 'none')
    await b.close()
try:
  asyncio.run(main())
except Exception as e:print('EXC',str(e)[:400])
print('\n'.join(R))
