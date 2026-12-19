# Креатив 7: звонок клиентке о децизии. Источник горизонтальный 1280x720.
# Раскладка: видео 4:5 (1080x1350) по центру на размытом фоне, сверху — хук/телефон, снизу — субтитры.
# Запуск из рабочей папки, где лежат src.mp4 и music.wav: python build_kreo7.py
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; VY=285; VH=1350
F='/usr/share/fonts/opentype/inter/'
def font(w,s): return ImageFont.truetype(F+f'InterDisplay-{w}.otf', s)
DARK=(18,20,22,255); WHITE=(255,255,255,255); ACC=(255,200,61,255); ORANGE=(201,126,0,255)
CLIENT=(170,215,255,255)
os.makedirs('ov',exist_ok=True)
SRC='src.mp4'
# (start, end, speaker M/C, gain dB)
SEGS=[(29.30,31.38,'M',0),(31.95,33.35,'C',7),(34.55,36.25,'M',0),(36.62,38.70,'C',4),
      (52.34,57.05,'M',0),(69.42,70.62,'M',0),(74.62,75.95,'C',5)]
END=2.8; HOOK_END=2.6
def out_t(t):
    acc=0
    for a,b,_,_ in SEGS:
        if a-0.01<=t<=b+0.01: return acc+(min(max(t,a),b)-a)
        acc+=b-a
    raise ValueError(t)
MAIN=sum(b-a for a,b,_,_ in SEGS); TOTAL=MAIN+END

def shadow_layer(img, blur=18, alpha=110, off=(0,8)):
    a=img.split()[3]
    sh=Image.new('RGBA',img.size,(0,0,0,0)); sh.putalpha(a.point(lambda v: v*alpha//255))
    sh=sh.filter(ImageFilter.GaussianBlur(blur))
    base=Image.new('RGBA',img.size,(0,0,0,0)); base.alpha_composite(sh,off); base.alpha_composite(img); return base

def card(lines, y, fnt, pad=(54,30), gap=10, radius=40):
    d=ImageDraw.Draw(Image.new('RGBA',(1,1)))
    lw=[sum(d.textlength(t,font=fnt) for t,_ in ln) for ln in lines]
    asc,desc=fnt.getmetrics(); lh=asc+desc
    cw=max(lw)+2*pad[0]; ch=len(lines)*lh+(len(lines)-1)*gap+2*pad[1]
    img=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(img)
    x0=(W-cw)//2; dr.rounded_rectangle([x0,y,x0+cw,y+ch],radius=radius,fill=WHITE)
    yy=y+pad[1]
    for ln,w in zip(lines,lw):
        xx=(W-w)/2
        for t,c in ln: dr.text((xx,yy),t,font=fnt,fill=c); xx+=dr.textlength(t,font=fnt)
        yy+=lh+gap
    return shadow_layer(img,blur=22,alpha=90,off=(0,10))

card([[('Дзвінок клієнтці:',DARK)],[('прийшла ',DARK),('децизія',ORANGE)]], 320, font('ExtraBold',68)).save('ov/hook.png')

def phone_pill(y):
    pf=font('Bold',50); lf=font('SemiBold',30)
    img=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(img)
    num='+48 539 408 468'; tw=dr.textlength(num,font=pf)
    lab='ТЕЛЕФОНУЙТЕ'; lw=dr.textlength(lab,font=lf)
    cw=max(tw,lw)+110; ch=150; x0=(W-cw)//2
    dr.rounded_rectangle([x0,y,x0+cw,y+ch],radius=75,fill=(15,17,19,190))
    dr.text(((W-lw)/2,y+22),lab,font=lf,fill=ACC)
    dr.text(((W-tw)/2,y+62),num,font=pf,fill=WHITE)
    return shadow_layer(img,blur=20,alpha=70,off=(0,8))
phone_pill(330).save('ov/phone.png')

# субтитры: (слова со временем старта, конец фразы, говорящий)
CH=[([('Получили',29.40),('вам',30.12),('децизію',30.32),('сьогодні!',30.90)],31.38,'M'),
    ([('Як',32.08),('так',32.32),('швидко?',32.54)],33.35,'C'),
    ([('Получили,',34.60),('представляєте,',35.18)],35.56,'M'),
    ([('на',35.56),('три',35.68),('роки.',35.94)],36.25,'M'),
    ([('Я',36.74),('не',37.46),('вірю.',37.66)],38.12,'C'),
    ([('Правда?',38.12)],38.70,'C'),
    ([('Після',52.36),('останнього',53.32),('письма',53.88)],54.28,'M'),
    ([('доволі',54.28),('таки',54.64),('швидко',54.90)],55.76,'M'),
    ([('і',55.76),('дали',56.02),('нам',56.20),('децизію.',56.38)],57.05,'M'),
    ([('Я',69.44),('вас',69.62),('поздравляю!',69.80)],70.62,'M'),
    ([('Дякую',74.62),('вам',74.80),('за',75.00),('допомогу!',75.26)],75.95,'C')]
cf=font('ExtraBold',80); labf=font('SemiBold',30)
CAP_Y=1300
def cap_img(words,hi,spk):
    img=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(img)
    sp=dr.textlength(' ',font=cf); ws=[dr.textlength(w,font=cf) for w,_ in words]
    lines=[[]]; cur=0
    for i,w in enumerate(ws):
        if lines[-1] and cur+sp+w>940: lines.append([]); cur=0
        lines[-1].append(i); cur+=(sp if len(lines[-1])>1 else 0)+w
    asc,desc=cf.getmetrics(); lh=asc+desc+4
    base=WHITE if spk=='M' else CLIENT
    y=CAP_Y
    for ln in lines:
        tw=sum(ws[i] for i in ln)+sp*(len(ln)-1); x=(W-tw)/2
        for i in ln:
            dr.text((x,y),words[i][0],font=cf,fill=ACC if i==hi else base); x+=ws[i]+sp
        y+=lh
    if spk=='C':
        t='клієнтка'; tw=dr.textlength(t,font=labf)
        dr.rounded_rectangle([(W-tw)/2-26,CAP_Y-62,(W+tw)/2+26,CAP_Y-12],radius=25,fill=(170,215,255,235))
        dr.text(((W-tw)/2,CAP_Y-57),t,font=labf,fill=DARK)
    return shadow_layer(img,blur=14,alpha=200,off=(0,4))
def seg_of(t): return [x for x in SEGS if x[0]-0.01<=t<=x[1]+0.01][0]
caps=[]
for ci,(words,end,spk) in enumerate(CH):
    for wi,(w,s) in enumerate(words):
        e=words[wi+1][1] if wi+1<len(words) else end
        sg=seg_of(s)
        a=out_t(sg[0]) if wi==0 and s-sg[0]<0.4 else out_t(s)  # первое слово фразы — с начала куска
        p=f'ov/cap_{ci}_{wi}.png'; cap_img(words,wi,spk).save(p); caps.append((p,a,out_t(e)))

# финальная карточка
img=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(img)
cw,chh=880,560; x0=(W-cw)//2; y0=620
dr.rounded_rectangle([x0,y0,x0+cw,y0+chh],radius=48,fill=WHITE)
def ctext(t,f,y,c):
    tw=dr.textlength(t,font=f); dr.text(((W-tw)/2,y),t,font=f,fill=c)
ctext('Зателефонуйте',font('ExtraBold',78),y0+60,DARK)
ctext('+48 539 408 468',font('ExtraBold',74),y0+175,ORANGE)
bf=font('Bold',40); bt='Розберемо вашу ситуацію'; bw=dr.textlength(bt,font=bf)
dr.rounded_rectangle([(W-bw)/2-44,y0+310,(W+bw)/2+44,y0+410],radius=50,fill=DARK)
dr.text(((W-bw)/2,y0+333),bt,font=bf,fill=WHITE)
ctext('Kropka PL · центр Катовіце',font('SemiBold',36),y0+455,(110,114,120,255))
shadow_layer(img,blur=26,alpha=120,off=(0,12)).save('ov/end.png')

# кадрирование: обычный план 576x720 (x=310), крупнее на репликах клиентки 500x625
CROP={'M':(576,720,310,0),'C':(500,625,350,20)}
inputs=['-i',SRC]
ov=[('ov/hook.png',0,HOOK_END,True),('ov/phone.png',HOOK_END,MAIN,True)]+[(p,a,b,False) for p,a,b in caps]+[('ov/end.png',MAIN,TOTAL,True)]
for p,_,_,_ in ov: inputs+=['-loop','1','-t',f'{TOTAL:.2f}','-i',p]
fc=[];vl=[]
for i,(a,b,spk,g) in enumerate(SEGS):
    cw_,ch_,cx,cy=CROP[spk]
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,split[s{i}a][s{i}b]")
    fc.append(f"[s{i}a]crop=405:720:440:0,scale={W}:{H},boxblur=30:3,eq=brightness=-0.25:saturation=0.7,setsar=1[bg{i}]")
    fc.append(f"[s{i}b]crop={cw_}:{ch_}:{cx}:{cy},scale={W}:{VH}:flags=lanczos,unsharp=5:5:0.6,setsar=1[fg{i}]")
    fc.append(f"[bg{i}][fg{i}]overlay=0:{VY},fps=30,format=yuv420p[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,volume={g}dB,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05:.3f}:d=0.05,aresample=48000,aformat=channel_layouts=mono[a{i}]")
    vl.append(f"[v{i}][a{i}]")
la,lb=SEGS[-1][0],SEGS[-1][1]
fc.append(f"[0:v]trim=start={lb-0.1}:duration=0.1,setpts=PTS-STARTPTS,crop=405:720:440:0,scale={W}:{H},boxblur=22:2,eq=brightness=-0.22:saturation=0.8,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration={END},trim=0:{END},format=yuv420p[vend]")
fc.append(f"anullsrc=r=48000:cl=mono,atrim=0:{END}[aend]")
fc.append("".join(vl)+f"[vend][aend]concat=n={len(SEGS)+1}:v=1:a=1[base][ac]")
cur='base'
for k,(p,a,b,fade) in enumerate(ov):
    idx=k+1
    src=f"[{idx}:v]format=rgba,fps=30"
    if fade: src+=f",fade=t=in:st={a:.2f}:d=0.25:alpha=1,fade=t=out:st={max(a,b-0.25):.2f}:d=0.25:alpha=1"
    fc.append(src+f"[o{k}]")
    fc.append(f"[{cur}][o{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})':format=auto[c{k}]"); cur=f"c{k}"
fc.append(f"[{cur}]format=yuv420p[vo]")
fc.append("[ac]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[voice]")
fc.append(f"amovie=music.wav,atrim=0:{TOTAL:.2f},volume=0.22,aresample=48000,aformat=channel_layouts=mono[mus]")
fc.append("[voice]asplit[v1][v2]")
fc.append("[mus][v2]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400[duck]")
fc.append("[v1][duck]amix=inputs=2:normalize=0,volume=-1dB,alimiter=limit=0.9,pan=stereo|c0=c0|c1=c0[ao]")
open('fc.txt','w').write(';\n'.join(fc))
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex_script','fc.txt','-map','[vo]','-map','[ao]','-t',f'{TOTAL:.2f}','-c:v','libx264','-preset','medium','-crf','19','-profile:v','high','-c:a','aac','-b:a','160k','-movflags','+faststart','kreo_7_dzvinok.mp4'],check=True)
print('done',round(TOTAL,2))
