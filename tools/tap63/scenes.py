import json, math
SK='#F6D2B4'; BL='#7DB3E8'; RD='#E8574A'; YL='#F5C842'; GR='#6CC27A'; INK='#1f2533'; GY='#cfd3da'
def C(cx,cy,r): return f"M{cx+r},{cy} A{r},{r} 0 1 1 {cx-r},{cy} A{r},{r} 0 1 1 {cx+r},{cy}"
def L(*p): return 'M'+' L'.join(f'{x},{y}' for x,y in p)
def Z(*p): return L(*p)+' Z'
def R(x,y,w,h,r=0):
    if r==0: return Z((x,y),(x+w,y),(x+w,y+h),(x,y+h))
    return f"M{x+r},{y} L{x+w-r},{y} Q{x+w},{y} {x+w},{y+r} L{x+w},{y+h-r} Q{x+w},{y+h} {x+w-r},{y+h} L{x+r},{y+h} Q{x},{y+h} {x},{y+h-r} L{x},{y+r} Q{x},{y} {x+r},{y} Z"
def A(cx,cy,r,a0,a1):
    x0=cx+r*math.cos(math.radians(a0)); y0=cy+r*math.sin(math.radians(a0)); x1=cx+r*math.cos(math.radians(a1)); y1=cy+r*math.sin(math.radians(a1))
    large=1 if (a1-a0)%360>180 else 0
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f}"
def P(d,fill=None,sw=5,col=INK): return dict(k='p',d=d,fill=fill,sw=sw,col=col)
def T(x,y,txt,size=34,col=INK,anchor='middle',w=800): return dict(k='t',x=x,y=y,txt=txt,size=size,col=col,anchor=anchor,w=w)
BR='#c98a4b'
NV='#34405a'; SH='#2a2a2a'
def person(cx,cy,s=1.0,mood='ok',arms='down',shirt=BL,hair=INK,legs=True,tie=False,glasses=False):
    e=[]; hr=40*s; by=cy+hr+6*s; bh=115*s; bw=46*s
    if legs:
        e+=[P(R(cx-bw*0.75,by+bh-6,bw*0.68,70*s,6),NV,4),P(R(cx+bw*0.07,by+bh-6,bw*0.68,70*s,6),NV,4),
            P(R(cx-bw*0.95,by+bh+60*s,bw*0.9,16*s,7),SH,4),P(R(cx+bw*0.05,by+bh+60*s,bw*0.9,16*s,7),SH,4)]
    e.append(P(R(cx-8*s,cy+hr-6*s,16*s,16*s,3),SK,4))
    body=f"M{cx-bw*0.55},{by} Q{cx},{by-10*s} {cx+bw*0.55},{by} Q{cx+bw*1.05},{by+8*s} {cx+bw*0.95},{by+bh} L{cx-bw*0.95},{by+bh} Q{cx-bw*1.05},{by+8*s} {cx-bw*0.55},{by} Z"
    e.append(P(body,shirt,5))
    if tie: e.append(P(Z((cx,by+2),(cx+8*s,by+20*s),(cx,by+70*s),(cx-8*s,by+20*s)),RD,3))
    else: e.append(P(L((cx-12*s,by+2),(cx,by+16*s),(cx+12*s,by+2)),None,4))
    def arm(x0,y0,x1,y1,x2,y2):
        return [P(f"M{x0},{y0} Q{x1},{y1} {x2},{y2}",None,15*s,INK),P(f"M{x0},{y0} Q{x1},{y1} {x2},{y2}",None,9*s,shirt),P(C(x2,y2,9*s),SK,4)]
    L0=(cx-bw*0.8,by+14*s); R0=(cx+bw*0.8,by+14*s)
    A={'down':((cx-bw*1.2,by+50*s,cx-bw*1.15,by+bh*0.9),(cx+bw*1.2,by+50*s,cx+bw*1.15,by+bh*0.9)),
       'point':((cx-bw*1.2,by+50*s,cx-bw*1.15,by+bh*0.9),(cx+bw*1.6,by+10*s,cx+bw*2.6,by-5*s)),
       'up':((cx-bw*1.6,by-10*s,cx-bw*1.9,by-70*s),(cx+bw*1.6,by-10*s,cx+bw*1.9,by-70*s)),
       'head':((cx-bw*1.7,by-5*s,cx-hr*0.95,cy-hr*0.3),(cx+bw*1.7,by-5*s,cx+hr*0.95,cy-hr*0.3)),
       'phone':((cx-bw*1.2,by+50*s,cx-bw*1.15,by+bh*0.9),(cx+bw*1.5,by+30*s,cx+hr*0.9,cy+hr*0.2)),
       'relax':((cx-bw*1.7,by-5*s,cx-hr*0.6,cy-hr*0.9),(cx+bw*1.7,by-5*s,cx+hr*0.6,cy-hr*0.9))}[arms]
    e+=arm(L0[0],L0[1],*A[0])+arm(R0[0],R0[1],*A[1])
    e+=[P(C(cx-hr*0.98,cy+4*s,9*s),SK,4),P(C(cx+hr*0.98,cy+4*s,9*s),SK,4)]
    e.append(P(C(cx,cy,hr),SK,5))
    e.append(P(f"M{cx-hr*1.02},{cy-hr*0.05} Q{cx-hr*1.1},{cy-hr*1.25} {cx},{cy-hr*1.18} Q{cx+hr*1.1},{cy-hr*1.25} {cx+hr*1.02},{cy-hr*0.05} Q{cx+hr*0.6},{cy-hr*0.75} {cx-hr*0.1},{cy-hr*0.55} Q{cx-hr*0.6},{cy-hr*0.5} {cx-hr*1.02},{cy-hr*0.05} Z",hair,4))
    e+=[P(C(cx-hr*0.36,cy+hr*0.05,4.5*s),INK,3),P(C(cx+hr*0.36,cy+hr*0.05,4.5*s),INK,3)]
    if glasses: e+=[P(C(cx-hr*0.36,cy+hr*0.05,12*s),None,3),P(C(cx+hr*0.36,cy+hr*0.05,12*s),None,3),P(L((cx-hr*0.24,cy+hr*0.05),(cx+hr*0.24,cy+hr*0.05)),None,3)]
    if mood in('ok','happy'): e.append(P(A_(cx,cy+hr*0.2,hr*0.38,25,155),'#ffffff' if mood=='happy' else None,4))
    else: e.append(P(A_(cx,cy+hr*0.85,hr*0.32,215,325),None,4))
    if mood=='stress': e+=[P(f"M{cx+hr*1.2},{cy-hr*0.7} Q{cx+hr*1.4},{cy-hr*0.2} {cx+hr*1.2},{cy-hr*0.05} Q{cx+hr*1.0},{cy-hr*0.2} {cx+hr*1.2},{cy-hr*0.7}",'#9fd3ff',3)]
    return e
A_=A
def phone(x,y,s=1.0,ring=True):
    e=[P(R(x,y,64*s,118*s,12),'#3b3f4a',5),P(R(x+7*s,y+14*s,50*s,84*s,4),'#bfe3ff',3)]
    if ring:
        for k in range(2): e+=[P(A(x+32*s,y+58*s,(60+k*24)*s,-55,15),None,5,RD),P(A(x+32*s,y+58*s,(60+k*24)*s,165,235),None,5,RD)]
    return e
def bubble(x,y,w,h,txt,size=32,col='#ffffff'):
    return [P(R(x,y,w,h,20)+f" M{x+34},{y+h} L{x+22},{y+h+28} L{x+62},{y+h}",col,4),T(x+w/2,y+h/2+size*0.36,txt,size)]
def check(x,y,s=1.0,col=GR): return P(L((x,y),(x+18*s,y+20*s),(x+52*s,y-22*s)),None,9,col)
def doc(x,y,w,h,lines=4,ck=True):
    e=[P(R(x,y,w,h,10),'#ffffff')]
    for k in range(lines):
        yy=y+40+k*(h-60)/max(1,lines-1)
        if ck: e+=[P(R(x+20,yy-14,24,24,4),'#e6f6ea',3),check(x+22,yy-2,0.45)]
        e.append(P(L((x+60,yy),(x+w-25,yy)),None,6,GY))
    return e
def beach(x,y,s=1.0):
    return [P(L((x,y),(x+160*s,y-70*s)),None,8,BR if False else '#8b5a2b'),P(Z((x+20*s,y-10*s),(x+170*s,y-75*s),(x+190*s,y-40*s),(x+40*s,y+20*s)),'#ffd9a0',5),
            P(L((x+40*s,y+20*s),(x+30*s,y+70*s)),None,7),P(L((x+170*s,y-50*s),(x+185*s,y+70*s)),None,7)]
import math
def coin(x,y,r=26): return [P(C(x,y,r),YL,4),P(C(x,y,r*0.62),None,3,'#c99a10'),T(x,y+r*0.36,'$',r*0.95,'#a87a00')]
def box(x,y,s=1.0): return [P(R(x,y,90*s,70*s,4),'#e7b97d',4),P(L((x,y+18*s),(x+90*s,y+18*s)),None,3),P(R(x+35*s,y,20*s,18*s,0),'#f3d3a3',3)]
def arrow(x0,y0,x1,y1,col=INK,w=7):
    a=math.atan2(y1-y0,x1-x0);h=22
    return [P(L((x0,y0),(x1,y1)),None,w,col),P(L((x1-h*math.cos(a-0.5),y1-h*math.sin(a-0.5)),(x1,y1),(x1-h*math.cos(a+0.5),y1-h*math.sin(a+0.5))),None,w,col)]
def pre(lst):
    for e in lst: e['pre']=True
    return lst
def pre(lst):
    for e in lst: e['pre']=True
    return lst
S=[]
def stack(x,y,cols,rows,s=0.8):
    e=[]
    for r in range(rows):
        for c in range(cols): e+=box(x+c*76*s,y-r*58*s,s)
    return e
def wallet(x,y):
    return [P(R(x,y,190,130,18),'#8b5a2b',5),P(R(x+110,y+40,90,50,12),'#a8743e',4),P(C(x+140,y+65,8),YL,3)]

def cal(x,y,lab,s=1.0):
    return [P(R(x,y,170*s,170*s,14),'#ffffff',5),P(R(x,y,170*s,48*s,14),RD,5),T(x+85*s,y+36*s,lab,int(28*s),'#ffffff'),T(x+85*s,y+132*s,'30',int(70*s),INK)]
def tag(x,y,w,lab,c,size=32):
    return [P(R(x,y,w,64,14),c,5),T(x+w/2,y+44,lab,size,INK)]
OR='#f08a3c'; PK='#f4a0a0'
def X(cx,cy,r=60,w=10): return [P(L((cx-r,cy-r),(cx+r,cy+r)),None,w,RD),P(L((cx+r,cy-r),(cx-r,cy+r)),None,w,RD)]
def cal2(x,y,num,k=1.0):
    return [P(R(x,y,200*k,200*k,16),'#ffffff',5),P(R(x,y,200*k,56*k,16),RD,5),T(x+100*k,y+42*k,'NGÀY',34,'#ffffff'),T(x+100*k,y+160*k,num,84,INK)]
GN='#1f7a3e'; DB='#2c5aa0'
def bank(x,y,s=1.0,fill='#e6f0fb'):
    w=300*s
    e=[P(Z((x,y+70*s),(x+w/2,y),(x+w,y+70*s)),fill,5)]
    e+=[P(R(x+30*s+i*66*s,y+82*s,34*s,130*s,4),'#ffffff',4) for i in range(4)]
    e+=[P(R(x-10*s,y+212*s,w+20*s,30*s,4),fill,5)]
    return e
def truck(x,y,s=1.0):
    return [P(R(x,y,150*s,90*s,8),'#ffffff',5),P(R(x+150*s,y+30*s,70*s,60*s,8),BL,5),P(R(x+165*s,y+40*s,35*s,25*s,4),'#bfe3ff',3),
            P(C(x+40*s,y+100*s,18*s),INK,4),P(C(x+180*s,y+100*s,18*s),INK,4)]
def glass(x,y,r=70,col=DB):
    return [P(C(x,y,r),'#e8f3ff',7,col),P(L((x+r*0.7,y+r*0.7),(x+r*1.5,y+r*1.5)),None,16,col)]
def gauge(cx,cy,r,ang,col):
    a=math.radians(ang)
    return [P(A(cx,cy,r,180,240),None,14,RD),P(A(cx,cy,r,240,300),None,14,YL),P(A(cx,cy,r,300,360),None,14,GR),
            P(L((cx,cy),(cx+r*0.8*math.cos(a),cy+r*0.8*math.sin(a))),None,8,col),P(C(cx,cy,10),INK,3)]
def ptag(x,y,txt,col=YL,size=44):
    return [P(Z((x,y+40),(x+50,y),(x+260,y),(x+260,y+80),(x+50,y+80)),col,5),P(C(x+45,y+40,9),'#ffffff',3),T(x+155,y+56,txt,size)]
def broken(x,y):
    return [P(R(x,y,90,70,4),'#e7b97d',4),P(L((x+30,y),(x+45,y+30),(x+35,y+45),(x+55,y+70)),None,5,RD)]
def shield(x,y,s=1.0,col=GR):
    return [P(f"M{x},{y} L{x+50*s},{y+15*s} L{x+50*s},{y+60*s} Q{x+50*s},{y+100*s} {x},{y+120*s} Q{x-50*s},{y+100*s} {x-50*s},{y+60*s} L{x-50*s},{y+15*s} Z",col,5),check(x-22*s,y+60*s,0.8,'#ffffff')]
def wrench(x,y,s=1.0):
    return [P(L((x,y),(x+110*s,y+110*s)),None,16*s,GY),P(C(x,y,26*s),'#ffffff',6,GY),P(C(x+110*s,y+110*s,14*s),GY,4)]
def star(cx,cy,r,col=YL):
    pts=[]
    for k in range(10):
        a=math.radians(-90+k*36); rr=r if k%2==0 else r*0.45
        pts.append((round(cx+rr*math.cos(a),1),round(cy+rr*math.sin(a),1)))
    return P(Z(*pts),col,4)
def plist(x,y,w,rows,title='BẢNG GIÁ',tc=DB):
    e=[P(R(x,y,w,90+len(rows)*70,16),'#ffffff',5),P(R(x,y,w,70,16),tc,5),T(x+w/2,y+50,title,38,'#ffffff',w=w-20)]
    for i,(a,b) in enumerate(rows):
        yy=y+120+i*70
        e+=[T(x+30,yy,a,36,INK,'start',w=w/2),T(x+w-30,yy,b,36,RD,'end',w=w/2)]
    return e
def sbar(x,base,w,v_cost,v_gp,k=4.0,lab=''):
    hc=v_cost*k; hg=v_gp*k
    return [P(R(x,base-hc,w,hc,6),GY,4),P(R(x,base-hc-hg,w,hg,6),GR,4)]
def funnel(x,y,w,h,top,bot,c):
    return [P(Z((x,y),(x+w,y),(x+w/2+w*0.15,y+h),(x+w/2-w*0.15,y+h)),c,5),T(x+w/2,y-20,top,38,INK,w=w),T(x+w/2,y+h+50,bot,38,INK,w=w)]
def qbox(x,y,t1,t2,c):
    return [P(R(x,y,280,230,18),'#ffffff',5),T(x+140,y+80,'?',70,c,w=100),T(x+140,y+150,t1,34,INK,w=260),T(x+140,y+195,t2,34,INK,w=260)]
def kpi(x,y,w,h,t1,t2,c,bg='#ffffff'):
    return [P(R(x,y,w,h,18),bg,5,c),T(x+w/2,y+h*0.42,t1,32,INK,w=w-20),T(x+w/2,y+h*0.78,t2,40,c,w=w-20)]
def teaser(a,b):
    return pre([P(R(140,110,800,330,28),'#fff3d6',6),T(540,210,'PHẦN SAU',60,RD),T(540,310,a,48,INK),T(540,380,b,44,DB)])
# ---- hình mới cho chuỗi 31–35
def clip(x,y,w,h,lines=4,col=DB):
    e=[P(R(x,y,w,h,14),'#ffffff',5),P(R(x+w/2-50,y-18,100,40,10),col,5)]
    for k in range(lines):
        yy=y+60+k*(h-90)/max(1,lines-1)
        e+=[T(x+40,yy+12,str(k+1),32,col,w=40),P(L((x+75,yy),(x+w-30,yy)),None,6,GY)]
    return e
def watch(cx,cy,r,ang=-60,col=RD):
    a=math.radians(ang)
    return [P(R(cx-18,cy-r-34,36,22,5),INK,4),P(C(cx,cy,r),'#ffffff',7),P(C(cx,cy,r*0.08),INK,3),
            P(L((cx,cy),(cx+r*0.75*math.cos(a),cy+r*0.75*math.sin(a))),None,8,col)]
def table(x,y,w):
    return [P(R(x,y,w,26,8),BR,5),P(L((x+30,y+26),(x+30,y+120)),None,8),P(L((x+w-30,y+26),(x+w-30,y+120)),None,8)]
def door(x,y,s=1.0):
    return [P(R(x,y,130*s,230*s,8),'#e7b97d',5),P(C(x+105*s,y+120*s,8*s),YL,3)]
def flag(x,y,col=GR):
    return [P(L((x,y),(x,y+150)),None,7),P(Z((x,y),(x+90,y+25),(x,y+50)),col,4)]
def target(cx,cy,r):
    return [P(C(cx,cy,r),'#ffffff',5,RD),P(C(cx,cy,r*0.66),'#ffe3d6',5,RD),P(C(cx,cy,r*0.33),RD,5,RD)]
def board(x,y,w,rows,hdr=('Chỉ số','Mục tiêu','Thực tế')):
    cw=w/3; e=[P(R(x,y,w,70+len(rows)*80,16),'#ffffff',5),P(R(x,y,w,64,16),DB,5)]
    e+=[T(x+cw*(i+0.5),y+44,h,32,'#ffffff',w=cw-10) for i,h in enumerate(hdr)]
    for i,(a,b,c,col) in enumerate(rows):
        yy=y+120+i*80
        e+=[T(x+cw*0.5,yy,a,32,INK,w=cw-10),T(x+cw*1.5,yy,b,34,INK,w=cw-10),P(R(x+cw*2+20,yy-42,cw-40,60,12),col,4),T(x+cw*2.5,yy,c,34,INK,w=cw-50)]
    return e
def src(t): return T(1050,548,t,28,'#8a8f99','end',w=900)
def bigno(x,y,t,c=RD,size=96): return T(x,y,t,size,c,w=900)
def factory(x,y,s=1.0):
    return [P(Z((x,y+120*s),(x,y+40*s),(x+70*s,y+80*s),(x+70*s,y+40*s),(x+140*s,y+80*s),(x+140*s,y),(x+180*s,y),(x+180*s,y+120*s)),'#e6f0fb',5),P(R(x+30*s,y+85*s,30*s,35*s,3),YL,3),P(R(x+100*s,y+85*s,30*s,35*s,3),YL,3)]
def globe(cx,cy,r):
    return [P(C(cx,cy,r),'#e6f0fb',5,DB),P(f"M{cx-r},{cy} L{cx+r},{cy}",None,4,DB),P(f"M{cx},{cy-r} Q{cx+r*0.9},{cy} {cx},{cy+r}",None,4,DB),P(f"M{cx},{cy-r} Q{cx-r*0.9},{cy} {cx},{cy+r}",None,4,DB)]
def chip(cx,cy,s=1.0):
    e=[P(R(cx-60*s,cy-60*s,120*s,120*s,14),'#3b3f4a',5),T(cx,cy+14*s,'AI',44,'#ffffff',w=100)]
    for k in range(3):
        o=-35+k*35
        e+=[P(L((cx+o*s,cy-60*s),(cx+o*s,cy-85*s)),None,5),P(L((cx+o*s,cy+60*s),(cx+o*s,cy+85*s)),None,5),P(L((cx-60*s,cy+o*s),(cx-85*s,cy+o*s)),None,5),P(L((cx+60*s,cy+o*s),(cx+85*s,cy+o*s)),None,5)]
    return e

S=[]
s=pre([T(540,70,'KÝ NGÀY 18/10/2026',58,RD),src('Bộ Công Thương')])
s+=kpi(70,190,440,260,'Ngày ký','18/10/2026',RD)+kpi(570,190,440,260,'Đàm phán','14 năm',DB)
S.append(s)
s=pre([T(540,70,'4 NƯỚC CHÂU ÂU',58,RD),src('Thụy Sĩ, Na Uy, Iceland, Liechtenstein')])
s+=globe(280,320,140)+[T(760,290,'Thụy Sĩ',46,RD,w=440),T(760,370,'Na Uy',46,DB,w=440)]
S.append(s)
s=pre([T(540,70,'> 90% DÒNG THUẾ VỀ 0%',56,RD)])
s+=[bigno(330,330,'0%',GN,170)]+[T(760,290,'Công nghiệp, thủy sản',38,INK,w=460),T(760,370,'giữ 0% lâu dài',40,DB,w=460)]
S.append(s)
s=pre([T(540,70,'CHƯA CÓ HIỆU LỰC',58,RD),src('Tính đến đầu tháng 12/2026; chờ hoàn tất phê chuẩn')])
s+=doc(180,160,280,350,4)+watch(760,330,120,-60)
S.append(s)
s=pre([T(540,70,'CHUẨN BỊ GÌ TỪ BÂY GIỜ?',54,RD)])
s+=truck(160,240,1.2)+[T(820,330,'?',150,RD,w=200)]
S.append(s)
s=pre([T(540,70,'2025: ≈ 405 TRIỆU ĐÔ LA',54,RD),src('Xuất khẩu Việt Nam sang khối này')])
s+=[x for i,t in enumerate(['Giày dép','Dệt may','Thủy sản','Điện tử']) for x in [P(R(70+(i%2)*480,170+(i//2)*170,450,130,16),'#e6f0fb',5,DB),T(295+(i%2)*480,250+(i//2)*170,t,42,INK,w=420)]]
S.append(s)
s=pre([T(540,70,'NHỎ NHƯNG KHẮT KHE',58,RD)])
s+=[star(300,320,120)]+[T(760,290,'Sức mua cao',44,GN,w=440),T(760,370,'Chất lượng cao',44,DB,w=440)]
S.append(s)
s=pre([T(540,70,'THỤY SĨ ĐÃ BỎ THUẾ CÔNG NGHIỆP',46,RD),src('Áp dụng cho mọi nước từ 1/1/2024')])
s+=factory(150,230,1.3)+[T(760,330,'Từ năm 2024',46,INK,w=440)]
S.append(s)
s=pre([T(540,70,'LỢI THẾ MỚI: NÔNG SẢN',54,RD)])
s+=[x for i,t in enumerate(['Cà phê','Gạo','Mật ong','Rau quả chế biến']) for x in [P(R(70+(i%2)*480,170+(i//2)*170,450,130,16),'#e7f6ea',5,GN),T(295+(i%2)*480,250+(i//2)*170,t,42,INK,w=420)]]
S.append(s)
s=pre([T(540,70,'≈ 1.440 QUY TẮC XUẤT XỨ',54,RD)])
s+=[bigno(330,330,'1.440',RD,140)]+doc(660,170,260,330,5)
S.append(s)
s=pre([T(540,70,'1/3 DOANH NGHIỆP CHƯA DÙNG',52,RD),src('Phòng Thương mại và Công nghiệp Việt Nam')])
s+=[P(C(300,330,170),'#eeeeee',5,GY),P("M300,330 L300,160 A170,170 0 0 1 447,415 Z",OR,5)]+[T(760,330,'Thuế giảm bỏ phí',40,RD,w=440)]
S.append(s)
s=pre([T(540,70,'VƯỚNG XUẤT XỨ, THIẾU TIN',52,RD)])
s+=glass(300,320,120)+[T(760,290,'Quy tắc xuất xứ',40,INK,w=440),T(760,370,'Thiếu thông tin',40,RD,w=440)]
S.append(s)
s=pre([T(540,70,'LÔ 100.000 ĐÔ LA, THUẾ 8%',52,RD),src('Giả định')])
s+=box(150,220,2.4)+[T(760,290,'Thuế nhập khẩu',40,INK,w=440),T(760,370,'8.000 đô la',46,RD,w=440)]
S.append(s)
s=pre([T(540,70,'ĐỦ XUẤT XỨ: TIẾT KIỆM 8.000',50,RD)])
s+=kpi(70,190,440,260,'Đủ hồ sơ','tiết kiệm 8.000',GN,'#e7f6ea')+kpi(570,190,440,260,'Thiếu hồ sơ','mất phần lợi',RD)
S.append(s)
s=pre([T(540,70,'TUẦN NÀY: ĐỐI CHIẾU XUẤT XỨ',50,RD)])
s+=clip(150,170,340,340,4)+[T(770,280,'Mặt hàng chủ lực',40,INK,w=460),T(770,360,'Tỷ lệ nguyên liệu nhập',36,DB,w=460)]
S.append(s)
s=pre([T(540,70,'HỒ SƠ CHẤT LƯỢNG',58,RD)])
s+=[x for i,t in enumerate(['Chất lượng','An toàn thực phẩm','Truy xuất nguồn gốc']) for x in [P(R(190,160+i*115,700,95,16),'#fff3d6',5,OR),T(540,218+i*115,t,40,INK,w=660)]]
S.append(s)
s=pre([T(540,70,'ĐỪNG BÁO GIÁ TRƯỚC 0%',56,RD)])
s+=ptag(160,230,'Giá 0%',YL,44)+X(300,290,90,12)+[T(780,330,'Chưa hiệu lực',44,RD,w=420)]
S.append(s)
s=pre([T(540,70,'MỞ CỬA LÀ CHƯA ĐỦ',58,RD)])
s+=door(250,170,1.3)+[T(760,290,'Hồ sơ xuất xứ',42,INK,w=460),T(760,370,'Chất lượng',42,GN,w=460)]
S.append(s)
s=teaser('Thu công nợ trước Tết','mà vẫn giữ được khách')
S.append(s)
json.dump(S,open('scenes.json','w'),ensure_ascii=False); print(len(S))
