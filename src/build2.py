import re,json,base64,importlib.util
spec=importlib.util.spec_from_file_location('bd','build_data.py')
import io,contextlib
bd=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bd)
bd.zy_fix.update({'重新':'ㄔㄨㄥˊ ㄒㄧㄣ','臺':'ㄊㄞˊ','一關':'ㄧ ㄍㄨㄢ','了':'˙ㄌㄜ','冠軍':'ㄍㄨㄢˋ ㄐㄩㄣ'})
zy=bd.zy
def mk(ch,z):
    if not z: return ch
    light=z.startswith('˙'); body=re.sub('[˙ˊˇˋ]','',z); m=re.search('[ˊˇˋ]',z)
    tone="<b>%s</b>"%m.group(0) if m else ""
    lt='<b class="l">˙</b>' if light else ""
    return '<span class="zc">'+ch+'<span class="zy">'+body+tone+lt+'</span></span>'
def ruby(s): return ''.join(mk(c,z) for c,z in zip(s,zy(s)))
d=json.load(open('data.json',encoding='utf8'))
chars={}
for w in d['words']:
    w['zy']=zy(w['zh'])
    for c,z in zip(w['zh'],w['zy']):
        if z: chars.setdefault(c,z)
d['cats']=[[e,ruby(z)] for e,z in d['cats']]
t=open('template2.html',encoding='utf8').read()
seen=[]
def rep(m):
    s=m.group(1); seen.append(s)
    for c,z in zip(s,zy(s)): chars.setdefault(c,z)
    return ruby(s)
t=re.sub(r'\{\{([\u4e00-\u9fff]+)\}\}',rep,t)
for s in ['第一二三四五六組隊班年級甲乙丙丁','忠孝仁愛信義和平','老虎','獅子','熊貓','小貓','大象','兔子','星星','月亮','太陽','彩虹','超級','無敵','勇士','天使','王子','公主','紅橙黃綠藍紫白黑金銀','龍鳳鷹鯊魚','閃電','火箭','冠軍','必勝','加油','快樂','聰明','可愛','英雄','戰士','蜜蜂']:
    for c,z in zip(s,zy(s)): chars.setdefault(c,z)
for s in sorted(set(seen)): print(s,' '.join(zy(s)))
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
t=t.replace('__DATA__',json.dumps(d,ensure_ascii=False,separators=(',',':'))).replace('__CHARS__',json.dumps(chars,ensure_ascii=False,separators=(',',':'))).replace('__CAT__',b('cat.png')).replace('__STELE__',b('stele.png'))
assert '{{' not in t.split('<script>')[1].split('const DATA')[0]
open('index.html','w',encoding='utf8').write(t); print(len(t), len(chars))
