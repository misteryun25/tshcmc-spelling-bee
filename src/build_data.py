import re, json
from pypinyin import pinyin, Style
txt=open('/tmp/voc.txt',encoding='utf8').read()
ents={}
for m in re.finditer(r'(\d+)\.\s+(.+?)\s{2,}(\S+)', txt):
    ents[int(m.group(1))]=[m.group(2).strip(), m.group(3).strip()]
en_fix={30:'I',31:'you',32:'we',33:'they',34:'he',35:'she',36:'it',44:'mother',45:'father',68:'foot',141:'bike',209:'have'}
zh_fix={31:'你、你們',34:'他',35:'她',36:'它、牠',38:'你的、你們的',39:'他的',40:'她的',42:'奶奶、外婆',43:'爺爺、外公',
 118:'電動遊戲',219:'畫（乾筆）',221:'畫（濕筆）',236:'坐',188:'浴室、廁所',282:'在（地點、時刻）',283:'在裡面',284:'在上面',285:'在下面',286:'在旁邊',287:'在旁邊',288:'在旁邊',289:'在前面',290:'在後面',
 250:'瘦的、薄的',245:'老的、舊的',190:'花園、菜園',298:'如何、怎麼',41:'它的、牠的',83:'兔子',89:'老虎',79:'熊',142:'車子',113:'燈光',158:'米飯',159:'麵條'}
drop={191}
cats=[(1,29,'Numbers','數字'),(30,59,'People','人們'),(60,68,'Body','身體'),(69,78,'Clothing','服飾'),(79,95,'Animals','動物'),(96,145,'Things','物品'),(146,175,'Food','食物'),(176,190,'Places','地方'),(191,204,'Time','時間'),(205,237,'Verbs','動詞'),(238,281,'Adjectives','形容詞'),(282,290,'Prepositions','介係詞'),(291,300,'Questions','疑問詞')]
zy_fix={'頭髮':'ㄊㄡˊ ㄈㄚˇ','長':'ㄔㄤˊ','耳朵':'ㄦˇ ˙ㄉㄨㄛ','嘴巴':'ㄗㄨㄟˇ ˙ㄅㄚ','眼睛':'ㄧㄢˇ ˙ㄐㄧㄥ','原子筆':'ㄩㄢˊ ㄗˇ ㄅㄧˇ','娃娃':'ㄨㄚˊ ˙ㄨㄚ','乾':'ㄍㄢ','期':'ㄑㄧˊ','微':'ㄨㄟˊ','擁':'ㄩㄥˇ','誰':'ㄕㄟˊ','姊':'ㄐㄧㄝˇ','奶奶':'ㄋㄞˇ ˙ㄋㄞ','爺爺':'ㄧㄝˊ ˙ㄧㄝ','媽媽':'ㄇㄚ ˙ㄇㄚ','爸爸':'ㄅㄚˋ ˙ㄅㄚ','早上':'ㄗㄠˇ ˙ㄕㄤ','晚上':'ㄨㄢˇ ˙ㄕㄤ','雪橇':'ㄒㄩㄝˇ ㄑㄧㄠ','鈴鐺':'ㄌㄧㄥˊ ˙ㄉㄤ','馴':'ㄒㄩㄣˊ','煙囪':'ㄧㄢ ㄘㄨㄥ','手套':'ㄕㄡˇ ㄊㄠˋ','圍巾':'ㄨㄟˊ ㄐㄧㄣ'}
def zy(s):
    out=[]
    for ch,p in zip(s, pinyin(s, style=Style.BOPOMOFO, errors=lambda x:[''for _ in x])):
        z=p[0] if '\u4e00'<=ch<='\u9fff' else ''
        if z.endswith('˙'): z='˙'+z[:-1]
        out.append(z)
    for k,v in zy_fix.items():
        i=s.find(k)
        while i>=0:
            out[i:i+len(k)]=v.split(' ')
            i=s.find(k,i+1)
    return out
words=[]
for n in sorted(ents):
    if n in drop: continue
    en,zh=ents[n]
    en=en_fix.get(n,en); zh=zh_fix.get(n,zh)
    c=next(i for i,(a,b,_,_) in enumerate(cats) if a<=n<=b)
    words.append({'en':en,'zh':zh,'zy':zy(zh),'c':c})

XMAS=[('Christmas','聖誕節'),('Merry Christmas','聖誕快樂'),('Christmas Eve','平安夜'),('Christmas tree','聖誕樹'),
 ('Santa Claus','聖誕老人'),('reindeer','馴鹿'),('sleigh','雪橇'),('elf','小精靈'),('snowman','雪人'),('snowflake','雪花'),
 ('gift','禮物'),('stocking','聖誕襪'),('bell','鈴鐺'),('star','星星'),('candy cane','拐杖糖'),('gingerbread man','薑餅人'),
 ('candle','蠟燭'),('angel','天使'),('wreath','聖誕花圈'),('chimney','煙囪'),('Christmas card','聖誕卡片'),('carol','聖誕歌'),
 ('winter','冬天'),('scarf','圍巾'),('gloves','手套')]
cats.append((0,0,'Christmas','聖誕節'))
for en,zh in XMAS:
    words.append({'en':en,'zh':zh,'zy':zy(zh),'c':len(cats)-1})
json.dump({'cats':[[e,z] for _,_,e,z in cats],'words':words},open('data.json','w',encoding='utf8'),ensure_ascii=False)
for w in words: print(w['en'],'|',' '.join(f"{a}{b}" for a,b in zip(w['zh'],w['zy'])))
print(len(words))
