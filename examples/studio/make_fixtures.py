#!/usr/bin/env python3
"""Generate synthetic UI teaching fixtures. No real product screenshot or data."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent/'assets'


def font(size,bold=False,mono=False):
    candidates=(['DejaVuSansMono.ttf','Consola.ttf','consola.ttf'] if mono else ['DejaVuSans-Bold.ttf','arialbd.ttf'] if bold else ['DejaVuSans.ttf','arial.ttf'])
    for name in candidates:
        try: return ImageFont.truetype(name,size)
        except OSError: pass
    return ImageFont.load_default(size=size)


def build():
    HERE.mkdir(exist_ok=True)
    im=Image.new('RGB',(960,560),'#101A1C');d=ImageDraw.Draw(im)
    def txt(x,y,s,size=15,fill='#D4E6DD',bold=False,mono=False): d.text((x,y),s,font=font(size,bold,mono),fill=fill)
    def r(box,fill,outline=None,rad=8):d.rounded_rectangle(box,radius=rad,fill=fill,outline=outline,width=1)
    d.rectangle((0,0,959,47),fill='#17272A');d.line((0,47,960,47),fill='#2B4544')
    d.ellipse((18,12,39,33),outline='#92E3BE',width=2);d.line((33,29,46,39),fill='#92E3BE',width=3)
    txt(56,12,'TRACEGLASS',18,'#D7F9E8',True);txt(688,15,'SYNTHETIC UI STUDY',13,'#B3CABF',True)
    for i,c in enumerate(('#7A9B8C','#7A9B8C','#7A9B8C')):d.ellipse((906+i*12,18,912+i*12,24),fill=c)
    d.rectangle((0,48,199,560),fill='#152224');d.line((199,48,199,560),fill='#2A4241')
    txt(20,72,'WORKSPACE',12,'#8DA99F',True)
    for i,(label,n) in enumerate([('Overview','01'),('Evidence','02'),('Sources','03'),('Export','04')]):
        y=105+i*47
        if i==1:r((12,y-8,187,y+29),'#25443B','#3F6D59')
        txt(25,y,n,12,'#83C8AA',True,True);txt(57,y-1,label,15,'#E5F8EC' if i==1 else '#A8C6BA',i==1)
    d.line((19,480,180,480),fill='#2E4543');txt(20,500,'●  Local fixture',13,'#88D9AE');txt(20,523,'No real scan results',12,'#88A79D')
    txt(222,66,'Evidence workspace',24,'#E5F8EC',True);txt(222,99,'Example records for a design demonstration',14,'#9EBAB0')
    for i,(label,value) in enumerate([('Files','A'),('Logs','B'),('Classes','C')]):
        x=222+i*152;r((x,134,x+140,200),'#192E2C','#2C4843');txt(x+12,143,label,13,'#A9C6B9');txt(x+12,163,value,22,'#92E3BE',True)
    r((222,219,681,537),'#142323','#304844');txt(236,232,'Sources',15,'#DDEFE4',True);txt(516,232,'Type',14,'#9FBBB0',True)
    for i,(name,typ) in enumerate([('sample-a.jar','File'),('demo-session.log','Log'),('fixture.Loader','Class'),('sample-b.jar','File'),('sample-c.jar','File')]):
        y=264+i*43
        if i==1:r((230,y-4,673,y+33),'#234139','#406A56',5)
        else:d.line((232,y+35,670,y+35),fill='#293C3A')
        txt(242,y+5,name,14,'#D7EBDD',False,True);txt(524,y+5,typ,14,'#9FCBB7')
    r((695,134,941,537),'#192A29','#304844');txt(710,149,'Selected record',16,'#DDEFE4',True)
    txt(710,186,'demo-session.log',14,'#9DE0BA',True,True);d.line((710,219,925,219),fill='#34524A')
    txt(710,236,'Source type',12,'#91B0A3');txt(710,255,'Log fixture',15,'#DBEBE1')
    txt(710,292,'Matched rule',12,'#91B0A3');txt(710,311,'example.rule',14,'#DBEBE1',False,True)
    r((710,365,924,406),'#284C3E','#477A60');txt(731,378,'Open source',15,'#D7F4DF',True)
    txt(710,453,'Demonstration only',12,'#D4C18A');txt(710,475,'Not evidence from a scan.',12,'#A9BDB3')
    im.save(HERE/'fixture-ui.png',optimize=True)
    t=Image.new('RGB',(900,510),'#141928');d=ImageDraw.Draw(t)
    def T(x,y,s,size=16,fill='#DDE4F0',bold=False):d.text((x,y),s,font=font(size,bold,True),fill=fill)
    d.rectangle((0,0,899,43),fill='#252C3D');T(20,12,'TRACEGLASS / TERMINAL STUDY',15,'#F0E7FF',True);T(655,13,'SYNTHETIC FIXTURE',13,'#BEC6D9')
    T(30,75,'> example transcript',19,'#B5A7FF',True)
    T(30,119,'Reading fixture sources...',17,'#B9C1D4')
    for y,label,kind in [(170,'sample-a.jar','FILE'),(218,'demo-session.log','LOG'),(266,'fixture.Loader','CLASS')]:
        T(34,y,'+ '+label,18,'#DDE4F0');T(700,y,kind,15,'#9CE2CF');d.line((30,y+34,870,y+34),fill='#30394E')
    T(30,335,'Report model',18,'#C9BBFF',True);T(30,370,'  sources -> rules -> evidence',17,'#9CE2CF');T(30,413,'  Illustration only; not command output.',14,'#B6BDD0');T(30,464,'> _',18,'#E7E6FF')
    t.save(HERE/'fixture-terminal.png',optimize=True)

if __name__=='__main__':build()
