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
EN={'下一題':'Next','不加':'None','不計時':'No timer','中文提示':'Chinese hint','作答中':'Answering','全選':'Select all','全部':'All',
'再玩一次':'Play again','冠軍':'Champion','出題':'Mode','加一點':'Some','取消':'Cancel','單字':'Words','字彙選擇':'Meaning','幾組':'Teams',
'怎麼拼':'How do you spell it','愛心':'Hearts','找出單字':'found the word','換這組':'Pick','是什麼意思':'What does it mean','更多設定':'More settings',
'氣球飛光了':'All the balloons flew away','決賽':'Final','沒有':'No','直接玩第二關':'Start at Round 2','看結果':'See results',
'看英文或聽發音':'Read or listen to the English word','看題':'Read','確定':'OK','秒':'s','第一關':'Round 1','第二關':'Round 2',
'第二關出題':'Round 2 mode','答對':'Right','答對了':'Correct','答錯':'Wrong','答錯了':'Wrong','組名':'Team names','繼續猜':'keep guessing',
'聖誕':'Xmas','聖誕單字':'Xmas words','聽':'Listen','聽題':'Listen','胡志明市臺灣學校':'Taipei School in Ho Chi Minh City',
'至少選兩組':'Pick at least two teams','要重新開始嗎':'Start over','計時':'Timer','誰進決賽':'Who goes to the final','請先選單字範圍':'Choose a word group first',
'跳過':'Skip','輪到':'Turn:','進入決賽':'Go to the final','進入第二關':'Go to Round 2','選出正確的中文意思':'then pick the right Chinese meaning',
'選決賽隊伍':'Choose the finalists','重新開始':'Restart','開始比賽':'Start','開始決賽':'Start the final','開始第二關':'Start Round 2','隱藏':'Hide',
'音效開':'Sound on','音效關':'Sound off','題':'questions','顯示':'Show',
'自訂單字':'My words','貼上單字':'Paste words','國小300單字':'300 core words','單字範圍':'Word groups','請先貼上自訂單字':'Paste your own words first',
'儲存並使用':'Save and use','清除':'Clear','全螢幕':'Fullscreen','離開全螢幕':'Exit fullscreen'}
def both(zh_html, en): return '<span class="tz">'+zh_html+'</span><span class="te">'+en+'</span>'
d['cats']=[[e,both(ruby(z),e)] for e,z in d['cats']]
t=open('template2.html',encoding='utf8').read()
seen=[]
def rep(m):
    s=m.group(1); seen.append(s)
    for c,z in zip(s,zy(s)): chars.setdefault(c,z)
    return both(ruby(s), EN[s])
t=re.sub(r'\{\{([\u4e00-\u9fff0-9]+)\}\}',rep,t)
# zhuyin for ~5,400 common traditional characters (Big5 level 1)
from pypinyin import pinyin, Style
big={}
for hi in range(0xA4,0xC7):
    for lo in list(range(0x40,0x7F))+list(range(0xA1,0xFF)):
        try: c=bytes([hi,lo]).decode('big5')
        except: continue
        if '\u4e00'<=c<='\u9fff' and c not in chars:
            z=zy(c)[0]
            if z: big[c]=z
t=t.replace('__ZY__',json.dumps(big,ensure_ascii=False,separators=(',',':')))
print('big5 chars',len(big))
for s in ['第一二三四五六組隊班年級甲乙丙丁','忠孝仁愛信義和平','老虎','獅子','熊貓','小貓','大象','兔子','星星','月亮','太陽','彩虹','超級','無敵','勇士','天使','王子','公主','紅橙黃綠藍紫白黑金銀','龍鳳鷹鯊魚','閃電','火箭','冠軍','必勝','加油','快樂','聰明','可愛','英雄','戰士','蜜蜂']:
    for c,z in zip(s,zy(s)): chars.setdefault(c,z)
for s in sorted(set(seen)): print(s,' '.join(zy(s)))
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
t=t.replace('__DATA__',json.dumps(d,ensure_ascii=False,separators=(',',':'))).replace('__CHARS__',json.dumps(chars,ensure_ascii=False,separators=(',',':'))).replace('__CAT__',b('cat.png')).replace('__STELE__',b('stele.png'))
assert '{{' not in t.split('<script>')[1].split('const DATA')[0]
open('index.html','w',encoding='utf8').write(t); print(len(t), len(chars))
