from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
TEAL=(8,79,74); TEAL2=(13,110,102); CREAM=(246,236,210); PAPER=(255,250,235)
INK=(24,32,30); RED=(196,48,38); ORANGE=(232,126,34); GOLD=(240,180,60)
SKY=(150,205,200); SAND=(232,201,140); GREY=(96,108,104); WHITE=(255,255,255)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(s,b=True): return ImageFont.truetype(FB if b else FR,s)
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img,"RGBA")
def rr(x,y,x2,y2,r,fill,outline=None,w=1): d.rounded_rectangle([x,y,x2,y2],r,fill=fill,outline=outline,width=w)
def wrap(t,font,mw):
    words=t.split(); lines=[]; cur=""
    for wd in words:
        s=(cur+" "+wd).strip()
        if d.textlength(s,font=font)<=mw: cur=s
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,mw=None,lh=None,maxl=99):
    lines=wrap(t,font,mw) if mw else [t]
    lh=lh or int(font.size*1.18)
    for i,ln in enumerate(lines[:maxl]): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(lines),maxl)*lh
def chip(x,y,t,fill):
    w=d.textlength(t,font=f(11))+16; rr(x,y,x+w,y+20,10,fill); d.text((x+8,y+4),t,font=f(11),fill=WHITE); return x+w
# header
d.rectangle([0,0,W,78],fill=TEAL)
d.rectangle([0,78,W,84],fill=GOLD)
text(18,10,"WORLD IN ONE PAGE",f(34),CREAM)
text(20,50,"31 verified stories  •  heroes, scenes, map & also-rans",f(13,False),SKY)
text(700,12,"FRIDAY",f(26),GOLD); text(700,44,"4 DECEMBER 2026",f(19),WHITE)
# ticker
d.rectangle([0,84,W,110],fill=RED)
text(14,90,"DATE CHECK:",f(14),WHITE)
text(118,91,"Friday 4 Dec 2026 — Thursday items labelled Thu  •  Hormuz = CLAIM, unverified  •  Gaza tent figure announced Thu",f(13,False),WHITE)
# ---- MAP LEFT ----
mx,my,mx2,my2=12,118,296,552
rr(mx,my,mx2,my2,14,TEAL2)
text(mx+14,my+10,"MAP — WHERE IT HAPPENED",f(14),GOLD)
# graticule
for i in range(1,6):
    gx=mx+12+i*44; d.line([gx,my+42,gx,my2-118],fill=(255,255,255,55),width=1)
for i in range(1,5):
    gy=my+42+i*58; d.line([mx+12,gy,mx2-12,gy],fill=(255,255,255,55),width=1)
# stylised continents (cream blobs)
cont=[[(28,190),(70,168),(104,182),(96,214),(72,238),(52,226),(34,214)],
[(72,252),(98,246),(108,282),(92,322),(76,306),(66,276)],
[(132,176),(168,164),(182,190),(166,214),(140,208),(128,192)],
[(140,222),(176,216),(188,258),(168,300),(148,282),(136,248)],
[(182,168),(252,156),(278,182),(258,214),(214,220),(188,198)],
[(224,238),(262,232),(280,262),(254,286),(228,272)],
[(238,306),(276,300),(286,326),(252,338),(236,324)]]
for poly in cont: d.polygon(poly,fill=(238,220,170,235),outline=(8,79,74,255))
pins={1:(262,318),2:(196,176),3:(188,186),4:(172,224),5:(204,232),6:(152,182),
7:(62,198),8:(222,238),9:(84,222),10:(48,214),11:(252,206),12:(258,196),13:(192,240)}
for n,(px,py) in pins.items():
    d.ellipse([px-10,py-10,px+10,py+10],fill=RED,outline=WHITE,width=2)
    t=str(n); d.text((px-d.textlength(t,font=f(10))/2,py-6),t,font=f(10),fill=WHITE)
legend=["1 Papua  2 Sarov  3 Dzerzhinsk  4 Gaza","5 Hormuz  6 Moscow/Paris  7 USA jobs","8 India  9 Bitcoin  10 OpenAI  11 Seoul","12 N.Korea sub  13 Riyadh"]
ly=my2-108
rr(mx+10,ly-6,mx2-10,my2-10,8,(6,58,54,255))
for i,ln in enumerate(legend): text(mx+18,ly+i*20,ln,f(12,False),CREAM)
# ---- HEROES RIGHT ----
def hero(x,y,x2,y2,num,kicker,head,body,src,tag,tagcol,scene):
    rr(x,y,x2,y2,14,PAPER,TEAL,2)
    d.ellipse([x+12,y+12,x+48,y+48],fill=RED)
    t=str(num); d.text((x+30-d.textlength(t,font=f(17))/2,y+19),t,font=f(17),fill=WHITE)
    text(x+58,y+14,kicker,f(13),TEAL2)
    chip(x2-118,y+12,tag,tagcol)
    if x2-x>500:
        hy=text(x+16,y+54,head,f(27),INK,x2-x-250,30,2)
        text(x+16,hy+4,body,f(14,False),INK,x2-x-252,18,5)
        text(x+16,y2-24,src,f(11),GREY)
        scene(x2-218,y+52,x2-14,y2-14)
    else:
        hy=text(x+16,y+52,head,f(23),INK,x2-x-32,26,2)
        by=text(x+16,hy+2,body,f(13,False),INK,x2-x-32,16,4)
        scene(x+16,y2-88,x2-16,y2-28)
        text(x+16,y2-22,src,f(11),GREY)
def scene_papua(x,y,x2,y2):
    rr(x,y,x2,y2,10,SKY); d.ellipse([x2-52,y+12,x2-16,y+48],fill=GOLD)
    d.polygon([(x,y2),(x+58,y+52),(x+112,y2)],fill=(46,110,74))
    d.polygon([(x+70,y2),(x+138,y+34),(x2,y2)],fill=(24,84,58))
    d.polygon([(x+126,y+50),(x+138,y+34),(x+150,y+50)],fill=WHITE)
    for i in range(7):
        px=x+24+i*26; py=y2-34-(i%3)*8
        d.ellipse([px-5,py-16,px+5,py-6],fill=(120,74,44))
        d.line([px,py-6,px,py+12],fill=INK,width=4)
        d.line([px,py+12,px-7,py+24],fill=INK,width=3); d.line([px,py+12,px+7,py+24],fill=INK,width=3)
    d.rectangle([x,y2-12,x2,y2],fill=(90,60,36))
def scene_sarov(x,y,x2,y2):
    rr(x,y,x2,y2,10,(52,64,78))
    d.rectangle([x+16,y+24,x+150,y2-8],fill=(150,158,164))
    d.rectangle([x+160,y+12,x+180,y2-8],fill=(120,128,136))
    d.rectangle([x+190,y+20,x+240,y2-8],fill=(150,158,164))
    for i in range(4): d.rectangle([x+28+i*28,y+32,x+44+i*28,y+46],fill=GOLD)
    cx,cy=x+270,y+30
    for a in range(0,360,30):
        r1,r2=10,26; d.line([cx+r1*math.cos(math.radians(a)),cy+r1*math.sin(math.radians(a)),
        cx+r2*math.cos(math.radians(a)),cy+r2*math.sin(math.radians(a))],fill=ORANGE,width=4)
    d.ellipse([cx-14,cy-14,cx+14,cy+14],fill=GOLD); d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=RED)
    text(x+12,y+6,"ammo site",f(11),WHITE)
def scene_hormuz(x,y,x2,y2):
    rr(x,y,x2,y2,10,(24,96,120))
    for i in range(2):
        yy=y2-20+i*8
        for j in range(9): d.arc([x+8+j*34,yy,x+38+j*34,yy+14],0,180,fill=SKY,width=3)
    d.polygon([(x+70,y+34),(x+270,y+34),(x+248,y2-14),(x+92,y2-14)],fill=(40,44,50))
    d.rectangle([x+96,y+16,x+228,y+34],fill=RED)
    d.rectangle([x+228,y+8,x+252,y+34],fill=WHITE)
    for i in range(3):
        cx=x+112+i*56; cy=y+42
        d.ellipse([cx-11,cy-11,cx+11,cy+11],fill=ORANGE); d.ellipse([cx-5,cy-5,cx+5,cy+5],fill=GOLD)
    text(x+12,y+8,"CLAIM",f(12),WHITE)
hero(308,118,1012,318,1,"INDONESIA · PAPUA","PAPUA TOLL: 62 DEAD, 11,111 DISPLACED",
 "Police said Friday 62 people died in Papua plus 2 in Kendari (64 in the series), 69 injured. Wamena recorded 39 deaths. Main unrest was 1–2 Dec — not all deaths occurred Friday.",
 "Reuters · AP","OFFICIAL",TEAL2,scene_papua)
hero(308,326,656,552,2,"RUSSIA · SAROV","5 KILLED AT SAROV",
 "Thu-night blast revealed Fri: gunpowder charge self-detonated at conventional ammo site. Radiation normal.",
 "Reuters · AP","OFFICIAL",TEAL2,scene_sarov)
hero(664,326,1012,552,5,"IRAN · HORMUZ","3 TANKERS 'HIT MINES'",
 "IRGC claimed Fri: 3 tankers struck mines overnight, burned. 2 north of Khasab, 1 near Musandam. Unverified.",
 "AP · Arab News","CLAIM",RED,scene_hormuz)
# ---- 10 SCENE CARDS ----
def icon(kind,x,y):
    # 44x40 mini scene at x,y
    if kind=="factory":
        d.rectangle([x,y+16,x+34,y+38],fill=GREY); d.rectangle([x+26,y,x+34,y+38],fill=INK)
        d.ellipse([x+24,y-8,x+40,y+6],fill=ORANGE)
    elif kind=="tent":
        d.polygon([(x,y+38),(x+22,y+4),(x+44,y+38)],fill=ORANGE)
        d.polygon([(x+16,y+38),(x+22,y+22),(x+28,y+38)],fill=INK)
        d.rectangle([x,y+38,x+44,y+42],fill=(24,96,120))
    elif kind=="speech":
        rr(x,y+4,x+30,y+26,6,TEAL2); d.polygon([(x+8,y+26),(x+8,y+38),(x+20,y+26)],fill=TEAL2)
        rr(x+16,y+14,x+46,y+36,6,RED); d.polygon([(x+36,y+36),(x+36,y+44),(x+26,y+36)],fill=RED)
    elif kind=="chart":
        d.line([x,y+40,x+44,y+40],fill=INK,width=3); d.line([x,y,x,y+40],fill=INK,width=3)
        d.line([x+4,y+10,x+18,y+24,x+30,y+30,x+42,y+38],fill=RED,width=4)
    elif kind=="bank":
        d.polygon([(x,y+12),(x+22,y),(x+44,y+12)],fill=TEAL)
        for i in range(4): d.rectangle([x+4+i*11,y+16,x+9+i*11,y+36],fill=GOLD)
        d.rectangle([x,y+38,x+44,y+42],fill=TEAL)
    elif kind=="coin":
        d.ellipse([x+4,y,x+40,y+40],fill=GOLD,outline=ORANGE,width=3)
        text(x+15,y+8,"B",f(22),INK)
    elif kind=="chip":
        rr(x+8,y+6,x+38,y+38,4,INK)
        for i in range(4):
            d.line([x+12+i*8,y,x+12+i*8,y+6],fill=GREY,width=3)
            d.line([x,y+12+i*8,x+8,y+12+i*8],fill=GREY,width=3)
        text(x+14,y+14,"AI",f(13),GOLD)
    elif kind=="court":
        d.polygon([(x,y+10),(x+22,y),(x+44,y+10)],fill=(90,60,36))
        for i in range(3): d.rectangle([x+6+i*14,y+14,x+11+i*14,y+36],fill=WHITE,outline=GREY)
        d.rectangle([x,y+38,x+44,y+42],fill=(90,60,36))
    elif kind=="sub":
        d.ellipse([x,y+16,x+46,y+36],fill=(52,64,78))
        d.rectangle([x+18,y+6,x+30,y+18],fill=(52,64,78))
        d.polygon([(x+2,y+26),(x-2,y+16),(x-2,y+36)],fill=RED)
        for i in range(3): d.ellipse([x+12+i*11,y+23,x+18+i*11,y+29],fill=SKY)
    elif kind=="shield":
        d.polygon([(x+22,y),(x+42,y+8),(x+42,y+26),(x+22,y+44),(x+2,y+26),(x+2,y+8)],fill=TEAL2)
        d.line([x+12,y+22,x+20,y+31,x+34,y+13],fill=GOLD,width=5)
cards=[
(3,"UKRAINE · WAR","factory","Explosives plant hit","Sverdlov plant, Dzerzhinsk, hit overnight to Fri; Arsenal No.53 targeted.","Reuters · Ukraine GS"),
(4,"GAZA · AID","tent","Disaster-zone camps","Move to higher ground, committee urges Fri. 22,500 tents hit (Thu figure).","Anadolu · ANTARA"),
(6,"RUSSIA · UK/FRANCE","speech","Transcript row grows","UK envoy Casey: transcript fake. Paris summons Russian official Fri.","Reuters · AP"),
(7,"UNITED STATES · JOBS","chart","Payrolls fall 6,000","Nov -6,000 vs +90,000 expected; jobless 4.1% to 4.0%. Oct +144,000.","Reuters · BLS"),
(8,"INDIA · RATES","bank","RBI hikes 50bp to 6.00%","Repo 5.50% to 6.00% Fri, MPC 5-1. Oct inflation 6.09%, above 6% cap.","RBI · Reuters"),
(9,"MARKETS · CRYPTO","coin","Bitcoin tests $50,000","~$51,100 Fri, lowest since Aug 2024. Spot ETFs -$715.6m Thu.","CoinDesk · Reuters"),
(10,"TECH · OPENAI","chip","Revenue flat near $50bn","WSJ: ~$50bn to end-Nov, flat 2 months, ~20% below Q4 target.","WSJ · Investopedia"),
(11,"SOUTH KOREA · COURTS","court","Yoon term cut to 23 yrs","Seoul court Fri: 30 to 23 yrs, N. Korea drone case. Kim 23, Yeo 10.","Reuters · Yonhap"),
(12,"NORTH KOREA · SUB","sub","8,700t sub nearing finish","Exterior in final stage, S. Korea intel says; reactor unclear.","Reuters · Yonhap"),
(13,"SAUDI · HOUTHI","shield","Missile intercepted","Houthi cruise missile toward Riyadh stopped Fri, 2nd night. Thu debris hurt 4.","Al Jazeera · SPA"),
]
cw,ch,gx,gy=196,120,8,558
for i,(num,kick,kind,head,body,src) in enumerate(cards):
    x=12+(i%5)*(cw+gx); y=gy+(i//5)*(ch+6)
    rr(x,y,x+cw,y+ch,10,PAPER,TEAL,1)
    d.ellipse([x+8,y+8,x+32,y+32],fill=TEAL)
    t=str(num); d.text((x+20-d.textlength(t,font=f(11))/2,y+13),t,font=f(11),fill=WHITE)
    text(x+38,y+11,kick,f(10),TEAL2,cw-44,12,2)
    icon(kind,x+cw-54,y+34)
    hy=text(x+10,y+34,head,f(15),INK,cw-68,17,2)
    text(x+10,y+70,body,f(10,False),INK,cw-20,12,3)
    text(x+10,y+ch-15,src,f(9),GREY)
# ---- ALSO STRIP 14-31 ----
ay=812
rr(12,ay,1012,986,12,TEAL)
text(24,ay+8,"ALSO TODAY  14–31",f(16),GOLD)
text(220,ay+11,"one line each · sources shown · all Friday 4 December developments",f(11,False),SKY)
also=[
"14 OECD: world growth 3.2% 2026, 3.3% 2027-28 — OECD·Reuters",
"15 EU duties: China tyres 23.89-24.01%, paper 28.8-70.5% — Reuters",
"16 Mercosur meets Montevideo amid Milei-Lula tension — Reuters·CNA",
"17 Abby Choi ex-husband + 2 ex-in-laws jailed for life — AP·BBC",
"18 Ethiopia amended constitution effective 8 Dec — Abay Times·EBC",
"19 Paris 'shadow fleet' talks, ~40 nations — Reuters·Le Monde",
"20 Estonia: would close Baltic if EU/NATO attacked — RND·DW",
"21 Kyiv mourning; power 700MW of 1,600MW needed — Reuters·SRN",
"22 4 Syrian officers' bodies reach Damascus, died Thu — SANA·MEE",
"23 Trump: Putin not expected at Florida G20 14-15 Dec — AP",
"24 Bolton sentencing Fri 09:30 EST; seek 5 yrs + $2.25m — Reuters",
"25 Japan weighs ¥70tn ($439bn) defence budget — Reuters",
"26 France to back EU Tesla assisted-driving approval — Reuters",
"27 Six EU banks plan €500m+ defence funds — Reuters·Euronext",
"28 Tesla sends assisted-driving upgrade, China models — Reuters",
"29 Kioxia US listing filing; buyback 25%, ¥2.2tn — Reuters",
"30 AirAsia carbon surcharge RM2-RM15 from 15 Jan — Reuters·AFP",
"31 Sensex +429.57 to 83,796.94; Nifty 25,698.90 — Hindu BL",
]
for i,t in enumerate(also):
    col=i//6; row=i%6; x=24+col*332; y=ay+38+row*23
    text(x,y,t,f(9,False),CREAM,322,11,1)
# footer
d.rectangle([0,992,W,1024],fill=(6,58,54))
text(14,1000,"DATE CHECK: Friday 4 December 2026  •  Thu 3 Dec items labelled  •  Hormuz claim unverified  •  Sources on every story",f(12),CREAM)
text(880,1000,"31 STORIES",f(13),GOLD)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size)
