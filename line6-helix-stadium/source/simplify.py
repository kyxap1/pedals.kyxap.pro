import re,sys,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.skip=0; s.stack=[]
    def handle_starttag(s,t,a):
        a=dict(a); c=a.get('class','')
        if t in('script','style','svg','button','nav'): s.skip+=1; s.stack.append(t); return
        s.stack.append(t)
        if s.skip: return
        if t in('h1','h2','h3','h4','h5'): s.out.append(f"\n\n{'#'*int(t[1])} [{a.get('id','')}] ")
        elif t=='p': s.out.append('\n\n')
        elif t=='li': s.out.append('\n1. ' if [x for x in s.stack[:-1] if x in('ol','ul')][-1:]==['ol'] else '\n- ')
        elif t=='tr': s.out.append('\n| ')
        elif t in('td','th'): s.out.append(' | ' if s.out and not s.out[-1].endswith('| ') else '')
        elif t=='br': s.out.append(' / ')
        elif t=='img': s.out.append(f" <IMG {a.get('src','').split('?')[0].split('/')[-2][2:10]}_{a.get('src','').split('?')[0].split('/')[-1]} {a.get('width')}x{a.get('height')} alt={a.get('alt','')!r}> ")
        elif t=='div' and ('panel' in c or 'expand' in c or 'confluence-information' in c or 'aui-message' in c): s.out.append(f"\n\n[[{c}]] ")
        elif t=='strong' or t=='b': s.out.append('**')
        elif t=='a' and a.get('href'): s.out.append('[')
        if t=='a': s.stack[-1]=('a',a.get('href'))
    def handle_endtag(s,t):
        if not s.stack: return
        top=s.stack.pop()
        if top in('script','style','svg','button','nav'): s.skip-=1; return
        if s.skip: return
        if t in('strong','b'): s.out.append('**')
        elif t=='a' and isinstance(top,tuple) and top[1]: s.out.append(f"]({top[1]})")
    def handle_data(s,d):
        if not s.skip: s.out.append(re.sub(r'\s+',' ',d))
src=open(sys.argv[1],encoding='utf-8').read()
m=re.search(r'<main.*?</main>',src,re.S).group(0)
p=P(); p.feed(m)
print(re.sub(r'\n{3,}','\n\n',''.join(p.out)))
