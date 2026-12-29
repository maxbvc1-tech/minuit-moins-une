# python3 outils/robot.py index.html GRAINE TOURS : ouvre le jeu et joue tout seul, 40 actions par tour. S'arrête en erreur (code 1) si le jeu ne démarre pas ou s'il y a une erreur.
# robot de partie : vraies touches et vrais clics, dans tous les écrans d'une partie, avec de vrais combats
import asyncio,sys,json,random
from playwright.async_api import async_playwright
HTML=sys.argv[1];SEED=int(sys.argv[2]);NB=int(sys.argv[3])
JS=r'''(o)=>{const {J,P,U,X,D,CM}=T;T.manuel=true;T.nr=true;let s=o.seed;const rnd=()=>{s=(s*16807)%2147483647;return s/2147483647};const inc=[],vu=window.__vu=window.__vu||{},jr=window.__jr=window.__jr||[];let t=window.__t||performance.now();
const note=(k,x='')=>{if((vu[k]=(vu[k]||0)+1)>2)return;inc.push(k+' '+x+' <= '+jr.slice(-9).join(' > '))};const log=x=>{jr.push(x);if(jr.length>40)jr.shift()};
const cv=document.querySelector('canvas');const pe=(ty,x,y,b=0,bs=0)=>window.dispatchEvent(new PointerEvent(ty,{clientX:x,clientY:y,button:b,buttons:bs,pointerId:1,bubbles:true,cancelable:true}));
const ke=(ty,c)=>window.dispatchEvent(new KeyboardEvent(ty,{code:c,key:c,bubbles:true,cancelable:true}));
const st=window.__st=window.__st||{ec:'',n:0};
const fin=(k,v)=>{if(typeof v==='number'&&!Number.isFinite(v))note('PAS UN NOMBRE '+k,J.ec)};
const verif=()=>{const R=J.R,p=J.p,S=J.S;if(!p||!S)return;for(const k of ['x','z','hp','max','ult','press','sort','ch','sh','vx','vz'])fin('p.'+k,p[k]);for(const e of J.E||[]){for(const k of ['x','z','hp','max'])if(!Number.isFinite(e[k])){note('PAS UN NOMBRE ennemi '+e.k+'.'+k,J.ec);e[k]=k==='hp'?0:0}}
 if(R){for(const k of ['or','hp','t','rel','m','et'])fin('R.'+k,R[k]);if(R.or<0)note('OR NEGATIF',R.or);const M=R.M;if(M){const pl=X.places(M);if(M.g.length>pl&&!R.essai)note('TROP DE ROUAGES',M.g.length+'/'+pl);const L=[...M.mot,...M.g];for(const q of M.g){if(!Number.isFinite(q.x)||!Number.isFinite(q.y)||!Number.isFinite(q.l))note('ROUAGE NaN',q.k);if(q.l<1||q.l>5)note('NIVEAU '+q.l,q.k);if(!D.def(q.k))note('ROUAGE INCONNU',q.k);if(Math.hypot(q.x,q.y)+q.r>M.R+2)note('HORS PLATEAU',q.k+' '+J.ec);for(const w of L)if(w!==q&&Math.hypot(w.x-q.x,w.y-q.y)<w.r+q.r-6)note('ROUAGES SUPERPOSES',q.k+' '+(w.k||w.m)+' '+J.ec)}
   if(new Set([...M.g,...M.tray].map(q=>q.id)).size!==M.g.length+M.tray.length)note('ROUAGE EN DOUBLE',J.ec)}}
 if(J.ec==='jeu'&&!J.pause&&J.H&&!J.H.r.visible&&!p.cache&&p.a!=='tombe'){window.__hid=(window.__hid||0)+1;if(window.__hid>40)note('INVISIBLE','a='+p.a+' mode='+S.mode)}else window.__hid=0};
const ticn=n=>{for(let q=0;q<n;q++){t+=16.7;T.tic(t);verif()}};
const KS=['KeyR','Escape','KeyC','Tab','KeyQ','Digit1','Digit2','Digit3','Enter','Space','KeyF'];
for(let i=0;i<o.n;i++){
 if(!J.R||J.menu||J.ec==='fin'&&rnd()<.5||['titre','village','heros','salon','depart','nouv'].includes(J.ec)){if(J.ec==='salon')J.CO&&J.CO.quitte&&J.CO.quitte();const H=(o.hs||Object.keys(D.HEROS)),k=H[Math.floor(rnd()*H.length)];P.sv.st.parties=9;P.sv.vnew=99;P.hero(k).xp=60000;P.hero(k).ar=Math.floor(rnd()*4);P.hero(k).so=Math.floor(rnd()*4);P.hero(k).ul=Math.floor(rnd()*4);J.pause=false;J.conf=0;P.commence(k,1+Math.floor(rnd()*4),rnd()<.12?{tour:1}:{});if(rnd()<.5&&J.R.m===0&&!J.R.tour&&!J.R.tw){J.R.m=Math.floor(rnd()*4);J.R.M.num=J.R.m;X.zones(J.R.M,J.R.m);P.genere()}J.R.or=60+Math.floor(rnd()*300);log('[NOUVELLE '+k+' m'+J.R.m+']');st.n=0;ticn(3);continue}
 const ec=J.ec;{const c=window.__co=window.__co||{};c[ec+(J.pause?'*':'')]=(c[ec+(J.pause?'*':'')]||0)+1}if(ec!==st.ec){st.ec=ec;st.n=0}else st.n++;
 if(ec==='jeu'&&!J.pause){const S=J.S;const C=['KeyW','KeyA','KeyS','KeyD'],on=C.filter(()=>rnd()<.4);for(const c of on)ke('keydown',c);const x=rnd()*1280,y=rnd()*720;pe('pointermove',x,y);const b=rnd()<.6?0:2;pe('pointerdown',x,y,b,b===2?2:1);if(rnd()<.4)ke('keydown','Space');if(rnd()<.3)ke('keydown','KeyE');if(rnd()<.2)ke('keydown','KeyQ');J.p.inv=Math.max(J.p.inv||0,rnd()<.5?1:0);const n=8+Math.floor(rnd()*50);ticn(n);pe('pointerup',x,y,b,0);for(const c of [...on,'Space','KeyE','KeyQ'])ke('keyup',c);ticn(3);
  if(J.p.hp<J.p.max*.35&&rnd()<.9)J.p.hp=J.p.max;if(S.mode==='jeu'&&st.n>1&&rnd()<.6)for(const e of [...J.E]){if(e.st!=='chute'){e.hp=Math.min(e.hp,e.T.boss&&!e.ph2?e.max*.43:1);e.feu=2;e.feud=99;e.feus='braise'}}if(S.prot&&S.obj==='escorte'&&rnd()<.4)S.prot.x+=4;if(S.gens&&rnd()<.3)S.chrono=179;if(['zone','pieces','survie'].includes(S.obj)&&rnd()<.3)S.chrono=Math.max(S.chrono,179),S.pr=Math.max(S.pr||0,(S.max||9)-1);
  if(S.mode==='jeu'&&st.n>60&&S.vague>=S.waves&&rnd()<.3)for(const e of [...J.E])e.hp=Math.min(e.hp,1);if(st.n>420){note('COMBAT SANS FIN',S.obj+' '+S.type+' '+J.E.map(e=>e.k+':'+e.st).join(',')+' mode '+S.mode);J.R=null;continue}
  if(rnd()<.05){const k=KS[Math.floor(rnd()*4)];ke('keydown',k);ke('keyup',k);log(ec+' touche '+k);ticn(2)}continue}
 if(st.n>90){note('BLOQUE','ec='+ec+' '+(J.R.choix?'choix':'')+' file '+JSON.stringify(J.R.file||[]).slice(0,120)+' pause '+J.pause+' conf '+J.conf);log('[RAZ]');J.R=null;J.pause=false;st.n=0;continue}
 const r=rnd();
 if(r<.14){const k=KS[Math.floor(rnd()*KS.length)];ke('keydown',k);ticn(1);ke('keyup',k);log(ec+' touche '+k)}
 else if(ec==='machine'&&r<.62){const M=J.R.M,V=U.V,ec_=(x,y)=>[V.ox+x*V.s,V.oy+y*V.s],src=rnd()<.6&&M.tray.length?(()=>{const i=Math.floor(rnd()*M.tray.length);return ec_(752+(i%7)*70,554+Math.floor(i/7)*58)})():M.g.length?(()=>{const q=M.g[Math.floor(rnd()*M.g.length)];return ec_(372+q.x,384+q.y)})():ec_(rnd()*1280,rnd()*720);const z=rnd();const a=rnd()*6.283,rr=Math.sqrt(rnd())*M.R,dst=z<.75?ec_(372+Math.cos(a)*rr,384+Math.sin(a)*rr):z<.85?ec_(829,667):ec_(rnd()*1280,rnd()*720);const bt=rnd()<.1?2:0;pe('pointermove',...src);ticn(1);pe('pointerdown',...src,bt,bt?2:1);ticn(1);for(let k=1;k<=4;k++){pe('pointermove',src[0]+(dst[0]-src[0])*k/4,src[1]+(dst[1]-src[1])*k/4,-1,bt?2:1);ticn(1)}pe('pointerup',...dst,bt,0);ticn(1);log('glisse')}
 else{let x,y;for(let z=0;z<30;z++){x=rnd()*1280;y=rnd()*720;J.sou.px=x;J.sou.py=y;if(U.surBouton())break}pe('pointermove',x,y);ticn(1);const b=rnd()<.06?2:0;pe('pointerdown',x,y,b,b?2:1);ticn(1);pe('pointerup',x,y,b,0);ticn(1);log(ec+(J.pause?'(pause)':'')+' '+Math.round(x)+','+Math.round(y)+(J.ec!==ec?'→'+J.ec:''))}
 ticn(1+Math.floor(rnd()*5))}
window.__t=t;const co=window.__co=window.__co||{};return {inc,ec:J.ec}}'''
def adresse(html):
 # une petite adresse web locale, pour que les images et les modèles se chargent comme sur le site
 import os,threading,functools
 from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
 class H(SimpleHTTPRequestHandler):
  def log_message(self,*a): pass
 d,f=os.path.split(os.path.abspath(html));s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=s.serve_forever,daemon=True).start()
 return f'http://127.0.0.1:{s.server_port}/{f}'
async def main():
 async with async_playwright() as pw:
  b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  p=await b.new_page(viewport={'width':1280,'height':720});E=[];p.on('console',lambda m:E.append(m.text[:300]+' '+str((m.location or {}).get('url',''))[:120]) if m.type=='error' and 'favicon' not in str(m.location) and not ('Failed to load resource' in m.text and '127.0.0.1' not in str((m.location or {}).get('url',''))) else None);p.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[:500]))
  await p.goto(adresse(HTML));await p.wait_for_function('window.T',timeout=60000);await asyncio.sleep(3)
  await p.evaluate("(()=>{const {P,J}=T;P.sv.st.parties=9;P.sv.st.boss=5;P.sv.vnew=99;P.sv.opt.qual='basse';J.rideau=f=>f();P.sv.aide=new Proxy({},{get:()=>9,set:()=>true});T.trace=()=>{}})();0")
  ne=0;ecs={};EX=0
  for i in range(NB):
   r=await p.evaluate('(()=>{try{return ('+JS+')('+json.dumps({'seed':SEED*1000+i+1,'n':40,**({'hs':__import__('os').environ['HS'].split(',')} if __import__('os').environ.get('HS') else {})})+')}catch(e){return {inc:["EXCEPTION "+e.message+" "+(e.stack||"").slice(0,500)+" <= "+(window.__jr||[]).slice(-9).join(" > ")],ec:""}}})()');ecs[r['ec']]=ecs.get(r['ec'],0)+1
   for x in r['inc']:
    print(x[:700],flush=True)
    if x.startswith(('EXCEPTION','PAS UN NOMBRE')): EX+=1
   for x in E[ne:ne+3]: print('ERREUR',x[:500],'<=',(await p.evaluate("(window.__jr||[]).slice(-8).join(' > ')"))[:400],flush=True)
   ne=len(E)
  co=json.loads(await p.evaluate('JSON.stringify(window.__co||{})'));await b.close()
  print('écrans vus :',co)
  if E or EX: print('ÉCHEC :',len(E)+EX,'erreur(s). Rien ne sera publié.');sys.exit(1)
  if not co.get('jeu'): print("ÉCHEC : le robot n'a jamais réussi à entrer dans un combat.");sys.exit(1)
  print('RÉUSSI :',NB*40,'actions, aucune erreur.')
asyncio.run(main())
