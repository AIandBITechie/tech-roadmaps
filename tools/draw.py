"""Draw the same vector flowcharts for GitHub and for print, with no dependencies."""
from html import escape
from pathlib import Path
import re, textwrap

W,H=960,1360
navy='#112C40'
ink='#132E42'
sub='#355364'
paper='#F7FAF8'
white='#FFFFFF'
sea='#006353'
colors=[('#006755','#DBF4E9'),('#1B537F','#E1EFFB'),('#584492','#EFEBFF'),('#99480B','#FFF0DA')]
levels=['Beginner','Intermediate','Advanced','Expert']
url='https://aiandbitechie.github.io/tech-roadmaps/#path/'

def width(t):
    return sum(.32 if c in "iIl.,' |!:;" else .91 if c in 'mwMW@%' else .69 if c.isupper() else .58 for c in t)

def rgb(c):
    return ' '.join(f'{int(c[i:i+2],16)/255:.3f}' for i in [1,3,5])

class Page:
    def __init__(self,p):
        self.uri=url+p['id']
        self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{escape(p["name"])} learning roadmap</title><desc>Follow each row left to right. Pass the checkpoint to advance or revisit the row. By Mohith Reddy.</desc>']
        self.p=['1 J 1 j']
        self.sizes=[]
    def rect(self,x,y,w,h,c,r=0):
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
        z=H-y-h
        a=x+w
        b=z+h
        if r:
            q=round(.448*r,2)
            self.p.append(f'{rgb(c)} rg {x+r} {z} m {a-r} {z} l {a-q} {z} {a} {z+q} {a} {z+r} c {a} {b-r} l {a} {b-q} {a-q} {b} {a-r} {b} c {x+r} {b} l {x+q} {b} {x} {b-q} {x} {b-r} c {x} {z+r} l {x} {z+q} {x+q} {z} {x+r} {z} c f')
        else:
            self.p.append(f'{rgb(c)} rg {x} {z} {w} {h} re f')
    def path(self,points,c,stroke=0):
        attr=f'fill="none" stroke="{c}" stroke-width="{stroke}" stroke-linejoin="round"' if stroke else f'fill="{c}"'
        pts=' '.join(f'{x},{y}' for x,y in points)
        self.s.append(f'<polyline points="{pts}" {attr}/>')
        self.p.append(rgb(c)+(' RG '+str(stroke)+' w ' if stroke else ' rg ')+' '.join(f'{x} {H-y} '+('m' if i==0 else 'l') for i,(x,y) in enumerate(points))+(' S' if stroke else ' f'))
    def arrow(self,points,c):
        self.path(points,c,2.5)
        x,y=points[-1]
        a,b=points[-2]
        dx=(x>a)-(x<a)
        dy=(y>b)-(y<b)
        self.path([(x,y),(x-9*dx+5*dy,y-9*dy-5*dx),(x-9*dx-5*dy,y-9*dy+5*dx),(x,y)],c)
    def text(self,x,y,t,size,c=ink,b=False,limit=900):
        t=t.replace('−','-').replace('→','>').replace('–','-')
        sz=min(size,round(limit/max(1,width(t)*(1.04 if b else 1)),2))
        self.sizes.append((sz,t))
        assert sz>=12,(sz,t)
        self.s.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-family="Arial, Helvetica, sans-serif" fill="{c}" font-weight="{700 if b else 400}">{escape(t)}</text>')
        token=t.encode('cp1252').hex()
        font='F2' if b else 'F1'
        self.p.append(f'BT {rgb(c)} rg /{font} {sz} Tf {x} {H-y} Td <{token}> Tj ET')
    def build(self,x):
        self.rect(0,0,W,H,paper)
        self.rect(0,0,W,146,navy)
        self.rect(0,0,960,7,'#97E7C4')
        self.text(44,38,'TECH ROADMAPS    /    '+x['group'].upper(),15,'#B1EDD1',True,672)
        self.text(790,38,'12 MODULES',15,'#B1EDD1',True,130)
        self.text(43,87,x['name'],42,white,True,873)
        self.text(44,121,x['project'],20,'#E1EEF6',False,872)
        for i,(steps,q) in enumerate(x['flow']):
            a,b=colors[i]
            top=161+279*i
            self.rect(49,top,221,31,a,9)
            self.text(64,top+22,'0'+str(i+1)+'   '+levels[i].upper(),16,white,True,192)
            self.text(293,top+21,['Learn the vocabulary and trace one example.','Build the smallest version you can check.','Change one condition and explain what breaks.','Compare the options and defend your decision.'][i],16,sub,False,620)
            y=top+43
            for j,(label,skills) in enumerate(steps):
                z=49+294*j
                self.rect(z,y,267,141,'#C6D7D8',12)
                self.rect(z+1,y+1,265,139,white,11)
                self.rect(z+1,y+1,265,38,b,10)
                self.rect(z+1,y+28,265,12,b)
                self.text(z+12,y+26,f'{3*i+j+1:02d}',15,a,True,24)
                self.text(z+40,y+26,label,18,a,True,216)
                for k,s in enumerate(skills):
                    sy=y+(61+22*k if len(skills)==4 else 66+28*k)
                    self.rect(z+15,sy-8,5,5,a,2)
                    self.text(z+29,sy,s,17,ink,False,226)
                if j<2:self.arrow([(z+268,y+71),(z+293,y+71)],a)
            cy=top+222
            self.arrow([(771,y+141),(771,cy-25)],a)
            self.rect(110,cy-25,794,50,b,9)
            self.path([(49,cy),(74,cy-25),(99,cy),(74,cy+25),(49,cy)],a)
            self.text(69,cy+7,'?',21,white,True)
            self.path([(99,cy),(110,cy)],a,2)
            lines=textwrap.wrap(q,87,break_long_words=False,break_on_hyphens=False)
            assert 1<=len(lines)<=2,lines
            for j,t in enumerate(lines):
                self.text(123,cy+(6 if len(lines)==1 else -3+j*19),t,16,ink,True,766)
            self.arrow([(49,cy),(22,cy),(22,y+71),(48,y+71)],a)
            self.text(22,cy+24,'NO',12,a,True)
            self.arrow([(74,cy+25),(74,top+278 if i<3 else 1285)],a)
            self.text(89,cy+46,'YES',12,a,True)
            self.text(725,cy+46,'No? Revisit this row.',13,sub,False,182)
        self.rect(0,1286,960,74,navy)
        self.text(47,1315,'FINISH    /    Show your project and explain one tradeoff.',17,white,True,660)
        self.text(47,1342,'Open the lesson and sources at aiandbitechie.github.io/tech-roadmaps/',15,'#B1EDD1',False,677)
        self.text(749,1329,'Mohith Reddy',23,'#B1EDD1',True,184)
        return self
    def svg(self):
        return '\n'.join(self.s+['</svg>'])+'\n'

def pdf(pages):
    # Vector commands use the same coordinates as the SVG and scale to A4.
    objs=['<< /Type /Catalog /Pages 2 0 R >>','',
          '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>',
          '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>']
    ids=[]
    for page in pages:
        n=len(objs)+1
        ids.append(str(n)+' 0 R')
        cmds='q 0.619 0 0 0.619 0.5 0.1 cm\n'+'\n'.join(page.p)+'\nQ\n'
        objs.extend([f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.28 841.89] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {n+1} 0 R /Annots [{n+2} 0 R] >>',
                    f'<< /Length {len(cmds)} >>\nstream\n{cmds}endstream',
                    f'<< /Type /Annot /Subtype /Link /Rect [23 6 449 27] /Border [0 0 0] /A << /S /URI /URI ({page.uri}) >> >>'])
    objs[1]='<< /Type /Pages /Count '+str(len(ids))+' /Kids ['+' '.join(ids)+'] >>'
    out=bytearray(b'%PDF-1.4\n')
    loc=[]
    for i,o in enumerate(objs):
        loc.append(len(out))
        out.extend(f'{i+1} 0 obj\n{o}\nendobj\n'.encode('ascii'))
    pos=len(out)
    out.extend(('xref\n0 '+str(len(objs)+1)+'\n0000000000 65535 f \n'+''.join(f'{x:010d} 00000 n \n' for x in loc)+f'trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{pos}\n%%EOF\n').encode('ascii'))
    return out

def publish(folder_root,lessons):
    root=folder_root/'docs'
    for folder in ['charts','print']:
        (root/folder).mkdir(exist_ok=True)
    pages=[]
    for lesson in lessons:
        p=Page(lesson).build(lesson)
        (root/'charts'/(lesson['id']+'.svg')).write_text(p.svg(),encoding='utf-8')
        (root/'print'/(lesson['id']+'.pdf')).write_bytes(pdf([p]))
        pages.append(p)
    (root/'Tech-Roadmaps.pdf').write_bytes(pdf(pages))
    print(len(pages),'paired charts and PDFs, smallest label',min(s for p in pages for s in p.sizes))