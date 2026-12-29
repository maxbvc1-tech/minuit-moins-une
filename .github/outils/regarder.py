# regarder.py : dit au robot s'il y a quelque chose à publier.
# - une demande ouverte par la page « Publier » : on publie le dernier code
# - sinon (toutes les 5 minutes) : on cherche, depuis le dernier code publié, un envoi dont la phrase commence par « Publier »
import json,os,re,subprocess,sys
E=os.environ;SITE=E['GITHUB_REPOSITORY'];CODE='maxbvc1-tech/rouages-code'
def api(jeton,*a):
 r=subprocess.run(['gh','api',*a],env={**E,'GH_TOKEN':jeton},capture_output=True,text=True)
 if r.returncode:sys.exit('ÉCHEC '+' '.join(a[:3])+' : '+r.stderr[:300])
 return json.loads(r.stdout or 'null')
def choisir(commits,deja):
 """le plus récent envoi « Publier », ou rien s'il a déjà été essayé"""
 for c in reversed(commits):
  l=c['commit']['message'].split('\n')[0].strip()
  if re.match(r'publier\b',l,re.I):return None if c['sha'][:7] in deja else (c['sha'],l,(c.get('author') or {}).get('login') or c['commit']['author']['name'])
 return None
def sortir(**k):
 with open(E['GITHUB_OUTPUT'],'a') as f:
  for a,b in k.items():f.write(a+'='+' '.join(str(b).split())+'\n')
def main():
 if E['EVENEMENT']=='issues':
  sha=api(E['CODE'],f'repos/{CODE}/commits/main')['sha'];return sortir(oui='oui',ref=sha,quoi=E['TITRE'],qui=E['QUI'],num=E['NUM'])
 pub=open('site/code.txt').read().strip();t=api(E['CODE'],f'repos/{CODE}/compare/{pub}...main')
 L=api(E['GITHUB_TOKEN'],f'repos/{SITE}/issues?state=all&per_page=100&creator=github-actions%5Bbot%5D')
 deja={m for i in L for m in re.findall(r'\(([0-9a-f]{7})\)',i['title'])}
 r=choisir(t['commits'],deja)
 if not r:print('Rien à publier.');return sortir(oui='non')
 sha,l,qui=r;n=api(E['GITHUB_TOKEN'],'-X','POST',f'repos/{SITE}/issues','-f',f'title={l[:180]} ({sha[:7]})','-f','body=Demandé par un envoi dans le code. Le robot construit le jeu et y joue.')
 print('À publier :',l);sortir(oui='oui',ref=sha,quoi=l,qui=qui,num=n['number'])
if __name__=='__main__':main()
