"""Course diagrams. All paths and illustrations are drawn locally, no remote assets."""
from html import escape
from math import exp

MINT, IRIS, GOLD, INK, SOFT = '#68e2ba', '#acaaff', '#ffc579', '#edf3ff', '#adc1db'

def figure(n, en, caption):
    def tr(ru, other):
        return other if en else ru
    shapes, widgets = [], []
    def path(d, color=SOFT, width=2, fill='none', attrs=''):
        shapes.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" {attrs}/>')
    def dot(x,y,r=5,color=MINT,fill=None):
        shapes.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or color}" stroke="{color}" stroke-width="2"/>')
    def label(x,y,s,c=INK,size=15):
        shapes.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="middle">{escape(s)}</text>')
    def rect(x,y,w,h,stroke='#394963',fill='#202c40',r=10):
        shapes.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" stroke="{stroke}" fill="{fill}"/>')
    def arrow(x,y,x2,y2,c=MINT):
        from math import atan2, cos, sin
        a = atan2(y2-y,x2-x)
        dx,dy = cos(a),sin(a)
        path(f'M{x} {y}L{x2} {y2}',c,2.4)
        path(f'M{x2-8*dx-4*dy} {y2-8*dy+4*dx}L{x2} {y2}L{x2-8*dx+4*dy} {y2-8*dy-4*dx}',c,2.4)
    def box(x,y,w,txt,c=MINT):
        rect(x-w/2,y-18,w,36,c)
        label(x,y+5,txt,c)
    def slider(name,lo,hi,step,value,unit=''):
        widgets.append(f'<label>{name}<input type="range" min="{lo}" max="{hi}" step="{step}" value="{value}"><span>{value}{unit}</span></label>')
    def axes(end,maximum,step,neg=False):
        for j in range(5):
            y=44+40*j
            path(f'M46 {y}H398','#394963',1)
            label(23,y+5,str(int((-j if neg else 4-j)*maximum/4)),SOFT,14)
        for t in range(0,end+1,step):
            label(46+t*352/end,225,str(t),SOFT,14)
        path('M46 44V204H398',SOFT,1)
    def curve(idx,fn,end,maximum,c):
        pts = [(46+352*j/120,204-160*fn(end*j/120)/maximum) for j in range(121)]
        path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts),c,3,attrs=f'data-line="{idx}"')
    h=250
    result=''
    if n==15:
        for i in [0,1]:
            x=8+i*207
            rect(x,9,197,225)
            label(x+98,34,tr('До сигнала','Before') if not i else tr('После сигнала','After'),INK,16)
            for k in range(15):
                for a in [0,1]:
                    y=94+24*a
                    path(f'M{x+9+13*k} {y}v{10-20*a}',SOFT,1.8)
                    dot(x+9+13*k,y,3,'#94a9c5')
            for j in range(6):
                dot(x+25+j*29,56+(j%3)*7)
            for j in ([98] if not i else [42,98,154]):
                for k in [-12,3]:
                    rect(x+j+k,82,9,48,IRIS,'#7061bc',4)
                arrow(x+j,75,x+j,146)
            if not i:
                dot(x+98,182,26,IRIS,'#272346')
                for k in [-26,26]:
                    rect(x+91+k,169,14,26,IRIS,'#7061bc',6)
                label(x+98,226,tr('Запас GLUT4','GLUT4 store'),IRIS,14)
            else:
                for k in [42,98,154]:
                    dot(x+k,169)
                label(x+98,210,tr('Внутри клетки','Inside the cell'),SOFT)
    elif n==16:
        axes(12,16,2)
        label(125,22,tr('Скорость v','Rate v'),MINT)
        label(329,22,'Vmax',GOLD)
        path('M46 84H398',GOLD,1.6,attrs='stroke-dasharray="6 4" data-limit=""')
        curve(0,lambda x:12*x/(2+x),12,16,MINT)
        dot(46+352/6,144,6,INK,'#12674f')
        slider(tr('Субстрат S','Substrate S'),0,12,0.5,2)
        slider('Vmax',2,16,1,12)
        result='v = 6'
    elif n==17:
        label(210,24,tr('Глюкоза','Glucose'))
        for k in range(6):
            dot(155+k*22,48,8)
        for k in [110,310]:
            arrow(210,67,k,108)
            for j in [-22,0,22]:
                dot(k+j,128,8)
            label(k,161,tr('Пируват','Pyruvate'))
        rect(22,184,376,49)
        label(210,215,tr('АТФ      −2     +     2 × 2     =     +2','ATP      −2     +     2 × 2     =     +2'),GOLD,18)
    elif n==18:
        rect(10,55,126,150)
        rect(284,55,126,150)
        for x,t in [(73,tr('Мышца','Muscle')),(347,tr('Печень','Liver'))]:
            label(x,82,t)
            label(x,133,tr('Пируват','Pyruvate'),SOFT,14)
        label(210,27,tr('Аланин · 3C + N','Alanine · 3C + N'),MINT)
        arrow(137,95,282,95)
        arrow(282,170,137,170,IRIS)
        for x in [73,347]:
            arrow(x,167 if x==73 else 93,x,145 if x==73 else 113,IRIS if x==73 else MINT)
        label(201,198,tr('Глюкоза','Glucose'),IRIS)
        arrow(347,143,347,217,GOLD)
        label(339,239,tr('Мочевина · N','Urea · N'),GOLD)
        label(210,77,'C  C  C   N',MINT,14)
    elif n==19:
        dot(75,73,58,IRIS,'#22243c')
        for k in [1,-1]:
            path(f'M32 70 q20 {k*45} 42 0 t42 0',IRIS,3)
        label(75,153,tr('ДНК в ядре','Nuclear DNA'),IRIS)
        arrow(130,73,176,73)
        path('M180 72 q10 -22 20 0 t20 0 t20 0 t20 0',MINT,3)
        label(219,120,tr('мРНК','mRNA'),MINT)
        arrow(268,73,309,73)
        for j in range(9):
            dot(320+8*j,72+[0,-9,-18,-9,0,9,18,9,0][j],5,GOLD)
        label(353,120,tr('Белок','Protein'),GOLD)
        arrow(354,135,354,174,GOLD)
        rect(50,181,320,51)
        label(210,212,tr('В запасе   ⇄   На поверхности','Stored   ⇄   At the surface'),GOLD)
    elif n==20:
        for x,s,t in [(100,tr('Мало энергии','Low energy'),'AMPK'),(320,tr('Есть питание','Nutrients present'),'mTORC1')]:
            label(x,30,s)
            box(x,69,134,t,MINT if x==100 else GOLD)
        arrow(100,90,163,151)
        path('M320 90L257 151M247 141l20 20',GOLD,3)
        label(84,132,'317 / 777',MINT)
        label(342,132,'757',GOLD)
        box(210,177,154,'ULK1',IRIS)
        arrow(210,196,210,217,IRIS)
        label(210,240,tr('Запуск аутофагии','Autophagy initiation'),IRIS)
    elif n==21:
        h=215
        for x in [50,178,326]:
            for dx,dy in [(-9,0),(0,9),(9,-9)]:
                dot(x+dx,99+dy,5,GOLD)
        for r in [31,37]:
            path(f'M72 {99-r+7} A{r} {r} 0 1 0 72 {99+r-7}',MINT,2)
            dot(178,99,r,MINT,'none')
        dot(326,99,44,IRIS,'none')
        dot(352,42,19,IRIS,'#302b57')
        label(261,26,tr('Лизосома','Lysosome'),IRIS)
        arrow(90,99,128,99)
        arrow(227,99,270,99)
        for j in range(6):
            dot(390+j%2*13,66+12*j,2,GOLD)
        label(54,172,tr('Захват','Capture'))
        label(178,172,tr('Пузырёк','Vesicle'))
        label(326,172,tr('Расщепление','Digestion'))
    elif n==22:
        label(202,23,tr('Жидкость в канальце','Tubule fluid'))
        rect(12,38,396,59,'#365067','#193445',22)
        arrow(35,68,380,68,SOFT)
        for j in range(7):
            dot(46+40*j,57+j%2*24)
        label(353,123,tr('В мочу','To urine'),GOLD)
        rect(12,192,396,44,'#704962','#452839',20)
        for x,t in [(92,'SGLT2'),(229,'SGLT1')]:
            box(x,103,98,t)
            arrow(x,123,x,202)
            label(x+33,156,'Na⁺',MINT,13)
        label(322,220,tr('Кровь','Blood'))
        slider('SGLT2',0,100,5,20)
        slider('SGLT1',0,70,5,35)
        result=tr('Вернулось 55 · В моче 45','Returned 55 · Urine 45')
    elif n==23:
        box(210,122,116,tr('Кровь','Blood'),IRIS)
        for x,y,txt in [(91,38,tr('Кишечник','Gut')),(329,38,tr('Печень','Liver')),(91,207,tr('Мышцы','Muscles')),(329,207,tr('Моча','Urine'))]:
            box(x,y,148,txt)
            x1=158 if x<200 else 262
            if y<100:
                arrow(x,59,x1,98)
            else:
                arrow(x1,146,x,185)
        label(210,33,'+',MINT,20)
        label(210,212,'−',GOLD,20)
    elif n==24:
        axes(12,100,2)
        label(115,24,tr('Концентрация, %','Concentration, %'),MINT)
        label(314,24,tr('Ответ, %','Response, %'),IRIS)
        curve(0,lambda t:100*2**(-t/3),12,100,MINT)
        curve(1,lambda t:100/(1+2**(t/3)/4),12,100,IRIS)
        slider(tr('Период, ч','Half-life, h'),1,6,0.5,3)
        result=tr('50% ответа через 6 ч','50% response after 6 h')
    elif n==25:
        for i in [0,1]:
            y=59+110*i
            for x in [18,257]:
                for j in range(4):
                    if x==257 and j==1:
                        continue
                    c=GOLD if j==1 else MINT
                    rect(x+34*j,y-18,32,36,c,'#2d3542',5 if i else 16)
                if i==0 and x==18:
                    for j in range(5):
                        dot(x+30+j*10,y-27-j%2*10,2,GOLD)
            arrow(171,y,236,y)
        label(210,103,tr('Меньше сигналов','Fewer signals'),SOFT)
        label(210,223,tr('Возможная потеря барьера','Possible loss of barrier'),SOFT)
    elif n==26:
        for i,(tag,txt,c) in enumerate([('RNA',tr('Инструкция','Message'),IRIS),('ALT',tr('Фермент','Enzyme'),MINT),('Alanine',tr('Вещество в плазме','Plasma metabolite'),GOLD)]):
            y=34+i*66
            box(99,y,151,tag,c)
            label(290,y+5,txt,c)
            if i<2: arrow(99,y+20,99,y+44,SOFT)
        label(209,228,tr('Поток в мышце за минуту  =  ?','Muscle flux per minute  =  ?'))
    elif n in (27,28):
        h=265
        def balance(u,k,t):
            return -u*(1-exp(-t*k))/k
        if n==27:
            axes(6,48,1,True)
            label(109,22,tr('Без ответа','No feedback'),IRIS,14)
            label(311,22,tr('С обратной связью','With feedback'),MINT,14)
            curve(0,lambda t:48-6*t,6,48,IRIS)
            curve(1,lambda t:48+balance(6,.5,t),6,48,MINT)
            slider(tr('Потеря U','Loss U'),0,8,1,6)
            slider(tr('Связь k','Feedback k'),0,1,0.05,0.5)
            result=tr('Через 6 ч · −11,40','After 6 h · −11.40')
        else:
            axes(12,16,2,True)
            for i,(tag,u,k,c) in enumerate([('A',3,.25,GOLD),('B',6,.5,IRIS),('C',6,1,MINT)]):
                label(87+i*125,24,tag,c,18)
                curve(i,lambda t:16+balance(u,k,t),12,16,c)
        label(223,253,tr('Время, ч','Time, h'),SOFT,14)
    else:
        raise ValueError(n)
    if n==24:
        h=263
        label(223,252,tr('Время, ч','Time, h'),SOFT,14)
    controls=''
    if widgets:
        controls=f'<div class="sliders" hidden>{"".join(widgets)}<output aria-live="polite">{result}</output></div>'
    return (f'<figure class="bio" data-plot="{n}"><svg viewBox="0 0 420 {h}" role="img" aria-labelledby="cap-{n}">'
            + ''.join(shapes) + f'</svg>{controls}<figcaption id="cap-{n}">{escape(caption)}</figcaption></figure>')
