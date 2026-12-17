#!/usr/bin/env python3
"""Draws one original SVG illustration per menu item into source-images/.
Usage (from the project root): python3 scripts/make_illustrations.py
Then run: npm run images"""
import json, math, os, random, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG={'Beverages':'#E7F0F3','Mocktails':'#E8F2EA','Soups':'#F7ECD8','Fries':'#FCF0CC','Pasta':'#FAE5DC','Chinese Appetizers':'#F2E8D4','Rice':'#F7F0D3','Noodles':'#F4E7D0','Gravy Favourites':'#F3DED3','Desserts':'#F4E2E7'}
def ell(x,y,rx,ry,f,s='none',w=0,e=''): return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}" {e}/>'
def rect(x,y,w,h,f,r=0,s='none',sw=0,a=0): return f'<rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
def circ(x,y,r,f,s='none',w=0): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def path(d,f='none',s='none',w=0,e=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def pts(r,n,cx,cy,rx,ry,d):
    o=[]
    for _ in range(600):
        if len(o)>=n: break
        a=r.random()*6.283; k=r.random()**.5; x=cx+rx*k*math.cos(a); y=cy+ry*k*math.sin(a)
        if all((x-u)**2+(y-v)**2>d*d for u,v in o): o.append((x,y))
    return o
def leaf(x,y,a,c='#4E9F3D'): return ell(x,y,34,15,c,'#3A7D2E',3,f'transform="rotate({a} {x:.0f} {y:.0f})"')
def chick(x,y,a): return rect(x,y,50,36,'#D89B58',12,'#A9692E',4,a)
def cube(x,y,a,c='#FFF4DA',s='#E4CD96'): return rect(x,y,46,46,c,7,s,4,a)
def steam(x=400,y=250): return ''.join(path(f'M{x+d} {y} q-22 -30 0 -60 q22 -30 0 -60','none','#fff',10,'opacity=".7"') for d in (-70,0,70))
def plate(): return ell(400,700,270,26,'rgba(0,0,0,.08)')+ell(400,470,310,215,'#fff','#E3DDCF',6)+ell(400,470,255,172,'#FFFDF8','#EEE8DA',3)
def bowl(c):
    return ell(400,700,240,26,'rgba(0,0,0,.08)')+path('M140 400 Q140 660 400 672 Q660 660 660 400 Z','#fff','#E3DDCF',6)+ell(400,400,260,78,'#fff','#E3DDCF',6)+ell(400,405,236,60,c)
def spr(x,y,c='#8A5A2E'): return circ(x,y,4,c)
def slice_(x,y,r,o,i,seed=True):
    g=circ(x,y,r,o,'#00000022',3)+circ(x,y,r-9,i)
    for k in range(8):
        a=k*0.785; g+=path(f'M{x} {y} L{x+(r-10)*math.cos(a):.0f} {y+(r-10)*math.sin(a):.0f}','none',o,3)
    return g
# ---------- drinks
def glass(slug,top,bot,garn=None,straw='#E85D75',ice=True,foam=None):
    gid='g'+re.sub('[^a-z]','',slug)
    s=f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
    s+=ell(400,712,150,20,'rgba(0,0,0,.09)')
    if straw: s+=path('M440 110 L408 560','none',straw,16)
    s+=path('M270 200 L530 200 L500 660 Q498 692 466 692 L334 692 Q302 692 300 660 Z','#ffffff55','#B8C9CC',6)
    s+=path('M284 270 L516 270 L492 656 Q490 678 466 678 L334 678 Q310 678 308 656 Z',f'url(#{gid})')
    if foam: s+=ell(400,270,116,14,foam)
    if ice:
        s+=rect(350,360,60,60,'#ffffff88',10,'#ffffffcc',3,-14)+rect(440,430,58,58,'#ffffff80',10,'#ffffffcc',3,18)+rect(370,520,56,56,'#ffffff80',10,'#ffffffcc',3,8)
    s+=path('M270 200 L530 200','none','#B8C9CC',8)
    if garn=='mint': s+=leaf(350,188,-30)+leaf(405,170,-90,'#5DB04A')+leaf(455,188,30)
    if garn=='lime': s+=slice_(532,214,52,'#8DB63A','#D3EB7F')+leaf(400,180,-20)
    if garn=='orange': s+=slice_(532,214,52,'#F29A2E','#FFC24D')
    if garn=='kiwi': s+=slice_(532,214,52,'#7DB343','#CBE79A')+''.join(circ(532+13*math.cos(k*1.05),214+13*math.sin(k*1.05),3,'#222') for k in range(6))
    if garn=='apple': s+=path('M500 200 Q535 140 575 205 Q540 185 500 200Z','#CDEB8B','#7FB03A',4)+leaf(380,185,-20)
    if garn=='berry': s+=circ(520,196,34,'#D62C4B','#A31E37',3)+leaf(520,160,0)+''.join(circ(520+dx,196+dy,3,'#FFD6DD') for dx,dy in((-10,-4),(8,-8),(0,8),(-12,10),(12,6)))
    if garn=='melon': s+=path('M490 205 L585 150 L575 235 Z','#F0566B','#3E9D3F',8)+''.join(circ(x,y,3,'#222') for x,y in((535,195),(550,200),(525,210)))+leaf(380,185,-20)
    if garn=='pine': s+=path('M490 205 L580 160 L565 235 Z','#FFD84A','#E0B21B',5)+leaf(560,150,-60)+leaf(580,140,-20)+circ(350,200,22,'#D3162E')
    if garn=='flower': s+=''.join(ell(530+30*math.cos(a),200+30*math.sin(a),28,14,'#D5203F','#9E1228',3,f'transform="rotate({a*57.3:.0f} {530+30*math.cos(a):.0f} {200+30*math.sin(a):.0f})"') for a in [k*1.256 for k in range(5)])+circ(530,200,9,'#FFD34D')
    if garn=='blue': s+=''.join(circ(x,y,17,'#3F51B5','#283593',3) for x,y in((360,262),(405,256),(450,264)))
    if garn=='berries': s+=''.join(circ(x,y,16,c,'#00000030',3) for x,y,c in((355,258,'#8E1B4E'),(400,252,'#C2185B'),(448,260,'#5E35B1')))
    if garn=='curry': s+=leaf(360,255,20,'#3E8E41')+leaf(420,250,-30,'#3E8E41')+leaf(470,258,10,'#5DB04A')
    return s
def shots(c1,c2,chilli=False):
    s=ell(400,700,260,20,'rgba(0,0,0,.09)')
    for x,c in ((235,c1),(400,c2),(565,c1)):
        s+=path(f'M{x-70} 400 L{x+70} 400 L{x+52} 640 Q{x+50} 668 {x+22} 668 L{x-22} 668 Q{x-50} 668 {x-52} 640Z','#ffffff66','#B8C9CC',6)+path(f'M{x-62} 450 L{x+62} 450 L{x+48} 636 Q{x+46} 654 {x+20} 654 L{x-20} 654 Q{x-46} 654 {x-48} 636Z',c)
    if chilli: s+=path('M360 330 Q420 300 470 350','none','#D32F2F',20)+path('M470 350 q14 8 20 22','none','#3E8E41',10)
    else: s+=slice_(400,350,40,'#8DB63A','#D3EB7F')
    return s
def bottle():
    return ell(400,712,110,18,'rgba(0,0,0,.09)')+path('M360 150 L440 150 L440 210 Q520 260 520 340 L520 660 Q520 696 484 696 L316 696 Q280 696 280 660 L280 340 Q280 260 360 210Z','#CFE9F7cc','#8FBFD8',6)+path('M290 400 L510 400 L510 560 L290 560Z','#fff')+path('M290 440 L510 440','none','#4FA6D6',14)+rect(400,128,92,40,'#2D8FD0',8)+path('M300 600 Q400 570 500 600','none','#ffffff99',8)
def can(body,band):
    return ell(400,716,140,18,'rgba(0,0,0,.09)')+rect(400,430,240,520,body,34,'#00000025',5)+path('M280 190 Q400 150 520 190','none','#ffffff88',10)+rect(400,430,240,150,band,0,'none',0,-8)+rect(400,430,240,40,'#ffffff55',0,'none',0,-8)+ell(400,172,120,18,'#D9DEE2','#aab',4)+ell(400,172,44,8,'#B7BEC4')
DRINKS={
'mineral-water':lambda s:bottle(),
'soft-drink-masala':lambda s:glass(s,'#4B2616','#2A130B','lime','#F4F4F4'),
'butter-milk':lambda s:glass(s,'#FBF7EA','#EFE5C9','curry','#7BBF6A',False),
'red-bull':lambda s:can('#B9C7D3','#1F4E9C'),
'coolbarg':lambda s:can('#35A99A','#F2C230'),
'virgin-mojito':lambda s:glass(s,'#E3F4D6','#B9E19B','mint','#4FA84A'),
'watermelon-mojito':lambda s:glass(s,'#FF9DAA','#EE5A72','melon','#E85D75'),
'strawberry-mojito':lambda s:glass(s,'#FFC1CC','#F0617E','berry','#E85D75'),
'kiwi-cooler':lambda s:glass(s,'#C9E88D','#8CC63F','kiwi','#7DB343'),
'green-apple-cooler':lambda s:glass(s,'#E2F6A8','#A8D84E','apple','#8BC34A'),
'hibiscus-cooler':lambda s:glass(s,'#F0586F','#B01535','flower','#D5203F'),
'berry-punch':lambda s:glass(s,'#B05AA8','#6A1F6B','berries','#8E1B4E'),
'blueberry-cooler':lambda s:glass(s,'#8A9CF0','#3F51B5','blue','#5C6BC0'),
'no-tequila-shots':lambda s:shots('#F2C46A','#E7A93B'),
'pina-colada':lambda s:glass(s,'#FFFDF2','#F6E7A8','pine','#FFD84A',True,'#fff'),
'chilli-guava-shots':lambda s:shots('#F7A1B5','#EE6C8B',True),
'sunset-berry':lambda s:glass(s,'#FFB347','#7B1FA2','berry','#E85D75'),
'tropical-tiger':lambda s:glass(s,'#FFE066','#F57C00','orange','#F9A825'),
'black-panther':lambda s:glass(s,'#4A4A52','#0E0E12','lime','#B71C1C'),
}
# ---------- food
def soup(slug,name,r):
    ch=name.startswith('Chicken'); base={'manchow-soup':'#7A4A2B','hot-sour-soup':'#B4542E','lemon-coriander-soup':'#E8D878'}[slug.replace('chicken-','')]
    s=bowl(base)
    if 'manchow' in slug:
        for _ in range(26):
            x=r.randint(250,550);y=r.randint(385,425); s+=path(f'M{x} {y} q10 -16 20 0 t20 0','none','#E0A23C',6)
    if 'hot-sour' in slug:
        for x,y in pts(r,14,400,405,190,38,22): s+=rect(x,y,34,8,'#E8C07A',4,'none',0,r.randint(-40,40))
        for x,y in pts(r,18,400,405,200,40,16): s+=spr(x,y,'#2b1a10')
    if 'lemon' in slug: s+=slice_(330,400,44,'#F5D33D','#FFF1A0')+leaf(470,395,20)+leaf(430,420,-40)+leaf(500,410,60)
    for x,y in pts(r,8,400,405,190,36,20): s+=circ(x,y,7,'#7CB342')
    if ch:
        for x,y in pts(r,5,400,408,170,32,50): s+=chick(x,y,r.randint(-30,30))
    return s+steam()
def fries(slug,r):
    s=ell(400,712,180,20,'rgba(0,0,0,.09)')
    for i in range(16):
        x=270+i*(260/15)+r.randint(-6,6); t=r.randint(190,300); s+=rect(x,(t+470)/2,28,470-t,'#F2C14E',6,'#D79B22',3,r.randint(-8,8))
    sauce={'cheese-loaded-fries':'#FFC62E','schezwan-fries':'#A3261A','peri-peri-fries':'#E8591A'}.get(slug)
    if sauce:
        for x,y in pts(r,9,400,290,150,40,30): s+=ell(x,y,28,14,sauce,'none',0)
    s+=path('M285 430 L515 430 L488 660 L312 660Z','#D94B3A','#A93226',6)+path('M300 520 L500 520 L496 560 L304 560Z','#fff')
    if slug=='french-fries': s+=circ(600,640,52,'#fff','#E3DDCF',5)+circ(600,640,38,'#D32F2F')
    if slug=='peri-peri-fries': s+=path('M560 600 q50 -40 90 10','none','#D32F2F',18)
    return s
def pasta(slug,name,r):
    col={'white':('#F6EACB','#D8C38A'),'red':('#DA472C','#A52D1A'),'pink':('#F29684','#D2695B')}[re.search(r'(white|red|pink)',slug).group(1)]
    s=plate()
    for x,y in pts(r,15,400,470,175,105,52): s+=rect(x,y,96,36,col[0],16,col[1],4,r.randint(-70,70))
    if name.startswith('Chicken'):
        for x,y in pts(r,5,400,470,130,70,60): s+=chick(x,y,r.randint(-30,30))
    return s+leaf(400,420,-30)+leaf(445,440,40)
def appetizer(slug,name,r):
    s=plate(); E=(400,470,170,100)
    if slug=='chinese-bhel':
        for _ in range(70):
            x,y=pts(r,1,*E,1)[0]; s+=path(f'M{x:.0f} {y:.0f} q{r.randint(-40,40)} {r.randint(-30,30)} {r.randint(-60,60)} {r.randint(-30,30)}','none','#C9843A',7)
        for x,y in pts(r,16,*E,26): s+=circ(x,y,9,r.choice(['#7CB342','#F08A24','#D32F2F']))
    elif slug=='crispy-corn':
        for x,y in pts(r,24,*E,44): s+=circ(x,y,24,'#EAB23E','#C08A1F',4)
        for x,y in pts(r,12,*E,26): s+=circ(x,y,7,'#7CB342')
    elif slug=='baby-corn-chilly':
        for x,y in pts(r,7,400,470,150,90,70): s+=ell(x,y,88,24,'#F6D55C','#D6A92A',4,f'transform="rotate({r.randint(-30,30)} {x:.0f} {y:.0f})"')
        for x,y in pts(r,12,*E,30): s+=circ(x,y,9,'#D32F2F')+circ(x+10,y+8,6,'#7CB342')
    elif slug in('dragon-paneer','garlic-paneer','paneer-chilli','paneer-65'):
        c={'dragon-paneer':'#B8321A','garlic-paneer':'#EFC17C','paneer-chilli':'#D2542E','paneer-65':'#E2451D'}[slug]
        for x,y in pts(r,10,*E,56): s+=cube(x,y,r.randint(-40,40),c,'#00000033')
        if slug=='garlic-paneer':
            for x,y in pts(r,14,*E,24): s+=ell(x,y,12,8,'#FFF8E1','#E8D9A8',2)
        if slug=='paneer-chilli':
            for x,y in pts(r,8,*E,36): s+=rect(x,y,34,34,'#4E9F3D',5,'#3A7D2E',3,r.randint(0,80))
        if slug=='paneer-65': s+=leaf(330,420,-40,'#2E7D32')+leaf(470,520,30,'#2E7D32')+path('M450 420 q30 -10 50 20','none','#D32F2F',12)
        if slug=='dragon-paneer':
            for x,y in pts(r,18,*E,18): s+=ell(x,y,6,4,'#fff')
            for x,y in pts(r,6,*E,40): s+=circ(x,y,9,'#7CB342')
    elif slug=='mushroom-salt-pepper':
        for x,y in pts(r,7,*E,60): s+=rect(x,y+22,22,40,'#EEDFC8',6,'#C9B58F',3)+path(f'M{x-42:.0f} {y+16:.0f} Q{x:.0f} {y-52:.0f} {x+42:.0f} {y+16:.0f}Z','#A98462','#7C5C3E',4)
        for x,y in pts(r,26,*E,18): s+=spr(x,y,'#222')
    elif slug=='honey-chilly-potato':
        for x,y in pts(r,12,*E,52): s+=rect(x,y,104,28,'#E5A53B',12,'#B57A17',4,r.randint(-60,60))+rect(x-10,y-5,50,6,'#FFD27A',3,'none',0,r.randint(-60,60))
        for x,y in pts(r,20,*E,20): s+=ell(x,y,5,3,'#fff')
    elif slug=='veg-lollipop':
        for i,x in enumerate(range(260,560,60)):
            s+=path(f'M{x} 560 L{x+(i-2)*10} 440','none','#C79A63',9)+circ(x+(i-2)*10,420,40,'#C97F2B','#8E5412',5)
        s+=circ(560,590,46,'#fff','#E3DDCF',4)+circ(560,590,32,'#D32F2F')
    elif slug=='chicken-pops':
        for x,y in pts(r,22,*E,40): s+=circ(x,y,24,'#C9822E','#8E5412',4)
        s+=circ(560,560,44,'#fff','#E3DDCF',4)+circ(560,560,30,'#D32F2F')
    elif slug=='chicken-roast':
        for x,y,a in((330,430,-20),(450,520,15)): s+=f'<g transform="rotate({a} {x} {y})">'+rect(x+60,y,36,16,'#F4ECDD',8,'#C9B58F',3)+circ(x+86,y-10,13,'#F4ECDD','#C9B58F',3)+circ(x+86,y+10,13,'#F4ECDD','#C9B58F',3)+ell(x-20,y,98,50,'#B5401F','#7C2410',5)+ell(x-40,y-14,34,12,'#D8603A')+'</g>'
        s+=slice_(560,560,40,'#F5D33D','#FFF1A0')
    elif slug=='chicken-cornflakes':
        for x,y in pts(r,13,*E,56): s+=rect(x,y,64,46,'#E3A93C',14,'#B97E1C',4,r.randint(-30,30))
        for x,y in pts(r,40,*E,16): s+=rect(x,y,14,8,'#F6DA7C',3,'none',0,r.randint(0,90))
    elif slug=='grilled-chicken':
        s+=ell(400,470,170,95,'#D8A05A','#9A6A2E',5)
        for k in range(5): s+=path(f'M{270+k*32} {400+k*6} L{320+k*32} {540+k*6}','none','#6E4120',12,'opacity=".7"')
        s+=slice_(580,580,42,'#F5D33D','#FFF1A0')+leaf(300,380,-30)+leaf(340,372,20)
    elif slug=='chicken-pakoda':
        for x,y in pts(r,9,*E,70): s+=circ(x,y,38,'#D88A2B','#9A5C12',4)+circ(x-12,y-10,10,'#EDB45C')+circ(x+14,y+12,9,'#C27419')
        s+=path('M470 560 q40 -20 70 10','none','#7CB342',14)
    return s
def rice(slug,name,r):
    key=slug.replace('chicken-','')
    col={'veg-fried-rice':'#F4E7B5','chilli-garlic-fried-rice':'#F2DDA0','burn-garlic-rice':'#E8CE8A','schezwan-fried-rice':'#E8884A','triple-schezwan-fried-rice':'#D9602F','fried-rice':'#F4E7B5','garlic-fried-rice':'#F2DDA0','burn-garlic-rice ':'#E8CE8A'}.get(key) or {'burn-garlic-rice':'#E8CE8A'}.get(key,'#F4E7B5')
    s=plate()+path('M200 470 Q220 320 400 310 Q580 320 600 470 Q580 560 400 565 Q220 560 200 470Z',col,'#00000018',3)
    for x,y in pts(r,120,400,455,170,90,14): s+=ell(x,y,13,5,'#FFFBEA' if 'schezwan' not in key else '#F7A25C','none',0,f'transform="rotate({r.randint(0,180)} {x:.0f} {y:.0f})"')
    if key in('veg-fried-rice','fried-rice'):
        for x,y in pts(r,10,400,455,150,80,26): s+=rect(x,y,16,16,'#F08A24',3)
        for x,y in pts(r,10,400,455,150,80,26): s+=circ(x,y,7,'#7CB342')
    if 'chilli' in key:
        for x,y in pts(r,14,400,455,150,80,22): s+=rect(x,y,22,8,'#D32F2F',3,'none',0,r.randint(0,90))
    if 'burn' in key:
        for x,y in pts(r,16,400,455,150,80,20): s+=ell(x,y,12,8,'#8B5A2B','#5C3A1A',2)
    if 'schezwan' in key:
        for x,y in pts(r,8,400,455,140,70,34): s+=rect(x,y,34,10,'#A3261A',5,'none',0,r.randint(0,90))
    if name.startswith('Chicken'):
        for x,y in pts(r,5,400,420,100,45,50): s+=chick(x,y,r.randint(-30,30))
    return s+leaf(330,360,-30)+leaf(470,352,30)
def noodles(slug,name,r):
    key=slug.replace('chicken-','')
    col={'noodles':'#EFD58C','veg-noodles':'#EFD58C','chilli-garlic-noodles':'#E9C877','burn-garlic-noodles':'#D9B16A','schezwan-fried-noodles':'#D9622A'}[key]
    s=plate()
    for _ in range(55):
        x1,y1=pts(r,1,400,470,175,100,1)[0];x2,y2=pts(r,1,400,470,175,100,1)[0]
        s+=path(f'M{x1:.0f} {y1:.0f} Q{(x1+x2)/2+r.randint(-60,60):.0f} {(y1+y2)/2+r.randint(-60,60):.0f} {x2:.0f} {y2:.0f}','none',col,11)
    if 'chilli' in key:
        for x,y in pts(r,14,400,470,150,80,24): s+=rect(x,y,22,8,'#D32F2F',3,'none',0,r.randint(0,90))
    if 'burn' in key:
        for x,y in pts(r,16,400,470,150,80,22): s+=ell(x,y,12,8,'#8B5A2B','#5C3A1A',2)
    for x,y in pts(r,8,400,470,150,80,30): s+=rect(x,y,10,26,'#F08A24' if r.random()<.5 else '#7CB342',4,'none',0,r.randint(0,90))
    if name.startswith('Chicken'):
        for x,y in pts(r,5,400,470,120,60,56): s+=chick(x,y,r.randint(-30,30))
    return s
def gravy(slug,name,r):
    key=slug.replace('paneer-','').replace('chicken-','')
    col={'chilli-gravy':'#C23B1E','hot-garlic-sauce':'#8A4B22','manchurian-gravy':'#5B3319'}[key]
    s=bowl(col)
    for x,y in pts(r,6,400,405,170,34,52): s+=(cube(x,y,r.randint(-30,30)) if slug.startswith('paneer') else chick(x,y,r.randint(-30,30)))
    if 'chilli' in key:
        for x,y in pts(r,8,400,405,190,38,30): s+=rect(x,y,34,10,'#4E9F3D',5,'none',0,r.randint(0,90))
    if 'garlic' in key:
        for x,y in pts(r,8,400,405,190,38,30): s+=ell(x,y,13,9,'#FFF1D0','#D9C28E',2)
    if 'manchurian' in key:
        for x,y in pts(r,14,400,405,200,40,20): s+=circ(x,y,7,'#7CB342')
    return s+steam()
def scoop(x,y,c,r=62): return circ(x,y,r,c,'#00000018',4)+path(f'M{x-r} {y+10} q{r/4:.0f} 24 {r/2:.0f} 6 t{r/2:.0f} 0 t{r/2:.0f} 0 t{r/2:.0f} 0','none',c,10)
def dessert(slug,name,r):
    if slug=='ice-cream': return ell(400,712,130,18,'rgba(0,0,0,.09)')+path('M300 420 L500 420 L400 700Z','#DDA45F','#A8742F',6)+''.join(path(f'M{300+k*30} {420+k*0} L{400} {700}','none','#B8843F',3) for k in range(0,7,2))+scoop(400,370,'#FFF1D0')+scoop(400,270,'#F7B6C8',56)+circ(400,200,20,'#D3162E')
    if slug=='brownie-with-ice-cream': return plate()+rect(400,500,260,170,'#4B2A1A',16,'#2E1810',5,-6)+rect(400,470,250,20,'#6D3F28',8)+scoop(400,400,'#FFF1D0')+path('M300 460 q40 30 80 0 t80 0 t80 0','none','#2E1810',9)+leaf(470,330,30)
    if slug=='hot-sizzling-brownie': return rect(400,560,520,70,'#9A6A3A',14,'#6E4A25',5)+ell(400,500,280,120,'#22262B','#111',6)+rect(400,490,230,150,'#4B2A1A',14,'#2E1810',5)+scoop(400,400,'#FFF1D0')+path('M300 470 q40 30 80 0 t80 0 t80 0','none','#2E1810',9)+steam(400,300)
    if slug=='gulab-jamun': return bowl('#C77A1E')+''.join(circ(x,402,52,'#6B2E14','#3E1808',5)+circ(x-14,386,10,'#9C5230') for x in (300,400,500))+''.join(spr(x,y,'#8BC34A') for x,y in((340,430),(460,432),(400,440),(550,415)))
    if slug=='fried-icecream': 
        s=plate()+circ(400,430,140,'#D9962F','#A8661A',6)
        for x,y in pts(r,40,400,430,115,115,20): s+=circ(x,y,9,'#EDB75A')
        return s+path('M290 400 L510 440','none','#4B2A1A',14)+path('M300 470 L500 380','none','#4B2A1A',12)+circ(400,300,22,'#D3162E')
    return ''
def build(cat,name,slug):
    r=random.Random(slug)
    if slug in DRINKS: return DRINKS[slug](slug)
    if cat=='Soups': return soup(slug,name,r)
    if cat=='Fries': return fries(slug,r)
    if cat=='Pasta': return pasta(slug,name,r)
    if cat=='Chinese Appetizers': return appetizer(slug,name,r)
    if cat=='Rice': return rice(slug,name,r)
    if cat=='Noodles': return noodles(slug,name,r)
    if cat=='Gravy Favourites': return gravy(slug,name,r)
    if cat=='Desserts': return dessert(slug,name,r)
if __name__=='__main__':
    html=open(os.path.join(ROOT,'public/index.html'),encoding='utf8').read()
    D=re.search(r"const D=`(.*?)`",html,re.S).group(1).split('\n'); out=os.path.join(ROOT,'source-images'); os.makedirs(out,exist_ok=True)
    cat='';n=0
    for l in D:
        if '|' not in l: cat=l; continue
        name=l.split('|')[0]; slug=re.sub(r'^-+|-+$','',re.sub(r'[^a-z0-9]+','-',name.lower()))
        body=build(cat,name,slug); assert body,slug
        open(os.path.join(out,slug+'.svg'),'w',encoding='utf8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800"><rect width="800" height="800" fill="{BG[cat]}"/>{ell(400,420,360,360,"#ffffff66")}<g transform="translate(400 420) scale(1.18) translate(-400 -420)">{body}</g></svg>'); n+=1
    print('wrote',n,'illustrations')
