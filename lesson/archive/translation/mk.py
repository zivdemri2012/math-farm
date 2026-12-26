# builds src8/lang/{en,ar,ru}.json out of t1..t4.txt and checks them
import json,re,collections
S='/tmp/claude-0/s/158498998712/scratchpad/';K=[k for _,k in json.load(open(S+'tl/frozen.json',encoding='utf8'))]
A=['horse','dog','cat','cow','sheep']
W={'en':{},'ar':{},'ru':{}};N={}
def words(l,txt):
    rows=[r.split('¦') for r in txt.strip().split('\n')]
    for r in rows:
        assert len(r)==6,(l,r)
        for a,v in zip(A,r[1:]):W[l].setdefault(a,{})[r[0]]=int(v) if r[0]=='g' else v
words('en','''
g¦0¦0¦0¦0¦0
one¦a horse¦a dog¦a cat¦a cow¦a sheep
One¦A horse¦A dog¦A cat¦A cow¦A sheep
the¦the horse¦the dog¦the cat¦the cow¦the sheep
The¦The horse¦The dog¦The cat¦The cow¦The sheep
many¦horses¦dogs¦cats¦cows¦sheep
coins¦1 carrot|# carrots¦1 bone|# bones¦1 ball of yarn|# balls of yarn¦1 apple|# apples¦1 clover|# clovers
coinp¦carrots¦bones¦balls of yarn¦apples¦clovers
acake¦a carrot cake¦a bone cake¦a fish-shaped cake¦an apple cake¦a strawberry cake
cakea¦A frosted carrot cake with little carrots on top¦A cake decorated with bone-shaped biscuits and sausage slices¦A baked cake in the shape of a fish¦A round apple cake arranged like a flower¦A cream cake with strawberries
shop¦The Dancing Horse¦The Dapper Dog¦Puss in Boots¦The Merry Cow¦The Curly Sheep
voice¦the horse neighs¦the dog barks¦the cat meows¦the cow moos¦the sheep bleats
mix¦Free ride¦Free walk¦Free prowl¦Free grazing¦Free jumping
near¦near the stable¦near the kennel¦on the roof¦near the barn¦near the sheepfold
Field¦A rectangular riding arena¦A rectangular dog park¦A rectangular play rug¦A rectangular meadow¦A rectangular sheep pen
half¦an apple for the horse¦a biscuit for the dog¦a fish for the cat¦an apple for the cow¦a cookie for the sheep
trick¦Dance!¦Catch the bone!¦Chase the yarn!¦Ring the bell!¦Jump the fence!
n1¦A perfect gallop!¦A perfect catch!¦A perfect cat leap!¦Moo-velous!¦Right over the fence!
n2¦That is how you ride!¦What a nose for numbers!¦Landed on all fours!¦The cream of the crop!¦Smooth as wool!''')
words('ar','''
g¦0¦0¦0¦1¦0
one¦حصان¦كلب¦قطّ¦بقرة¦خروف
acc¦حصانًا¦كلبًا¦قطًّا¦بقرة¦خروفًا
the¦الحصان¦الكلب¦القطّ¦البقرة¦الخروف
many¦أحصنة¦كلاب¦قطط¦أبقار¦خراف
all¦الأحصنة¦الكلاب¦القطط¦الأبقار¦الخراف
coins¦جزرة واحدة|جزرتان|# جزرات|# جزرة¦عظمة واحدة|عظمتان|# عظمات|# عظمة¦كرة صوف واحدة|كرتا صوف|# كرات صوف|# كرة صوف¦تفّاحة واحدة|تفّاحتان|# تفّاحات|# تفّاحة¦ورقة برسيم واحدة|ورقتا برسيم|# أوراق برسيم|# ورقة برسيم
coinp¦جزر¦عظام¦كرات صوف¦تفّاح¦أوراق برسيم
cake¦كعكة جزر¦كعكة عظام¦كعكة سمكة¦كعكة تفّاح¦كعكة فراولة
cakea¦كعكة جزر مغطّاة بالكريمة وعليها جزرات صغيرة¦كعكة مزيّنة ببسكويت على شكل عظام وبشرائح نقانق¦كعكة مخبوزة على شكل سمكة¦كعكة تفّاح مستديرة مرتّبة على شكل زهرة¦كعكة كريمة مع فراولة
shop¦الحصان الراقص¦الكلب الأنيق¦القطّ أبو الجزمة¦البقرة المرحة¦الخروف المجعّد
voice¦يصهل الحصان¦ينبح الكلب¦يموء القطّ¦تخور البقرة¦يثغو الخروف
mix¦ركوب حرّ¦نزهة حرّة¦تجوال حرّ¦مرعى حرّ¦قفز حرّ
near¦بجانب الإسطبل¦بجانب بيت الكلب¦على سطح البيت¦بجانب الحظيرة¦بجانب حظيرة الخراف
field¦ساحة ركوب مستطيلة¦حديقة كلاب مستطيلة¦سجّادة ألعاب مستطيلة¦مرج مستطيل¦حظيرة مستطيلة
half¦تفّاحة للحصان¦بسكويتة للكلب¦سمكة للقطّ¦تفّاحة للبقرة¦بسكويتة للخروف
trick¦هيّا نرقص!¦التقاط العظمة!¦مطاردة كرة الصوف!¦قرع الجرس!¦القفز فوق السياج!
n1¦انطلاقة مثالية!¦التقاطة مثالية!¦قفزة قطّ مثالية!¦مووو، رائع!¦قفزة فوق السياج!
n2¦هكذا يركب الفرسان!¦يا لها من حاسّة شمّ للأرقام!¦هبوط على الأرجل الأربع!¦جواب مثل القشطة!¦ناعم مثل الصوف!''')
words('ru','''
g¦1¦1¦0¦1¦1
the¦лошадь¦собака¦кот¦корова¦овечка
one¦лошадь¦собака¦кот¦корова¦овечка
The¦Лошадь¦Собака¦Кот¦Корова¦Овечка
gen¦лошади¦собаки¦кота¦коровы¦овечки
gen5¦лошадей¦собак¦котов¦коров¦овечек
many¦лошади¦собаки¦коты¦коровы¦овечки
coins¦# морковка|# морковки|# морковок¦# косточка|# косточки|# косточек¦# клубок|# клубка|# клубков¦# яблоко|# яблока|# яблок¦# листик клевера|# листика клевера|# листиков клевера
coinp¦морковки¦косточки¦клубки¦яблоки¦листики клевера
cake¦морковный торт¦торт с косточками¦торт в форме рыбки¦яблочный пирог¦клубничный торт
Cake¦Морковный торт¦Торт с косточками¦Торт в форме рыбки¦Яблочный пирог¦Клубничный торт
cakea¦Морковный торт с кремом и маленькими морковками сверху¦Торт, украшенный печеньем в форме косточек и ломтиками сосисок¦Испечённый торт в форме рыбки¦Круглый яблочный пирог, выложенный в форме цветка¦Торт со взбитыми сливками и клубникой
shop¦Танцующая лошадь¦Модный пёс¦Кот в сапогах¦Весёлая корова¦Кудрявая овечка
voice¦лошадь ржёт¦собака лает¦кот мяукает¦корова мычит¦овечка блеет
mix¦Свободная скачка¦Прогулка без поводка¦Прогулка по крышам¦Свободный выпас¦Свободные прыжки
near¦у конюшни¦у собачьей будки¦на крыше дома¦у коровника¦у овчарни
Field¦Прямоугольная площадка для верховой езды¦Прямоугольная площадка для собак¦Прямоугольный игровой коврик¦Прямоугольный луг¦Прямоугольный загон
half¦яблоко для лошади¦печенье для собаки¦рыбку для кота¦яблоко для коровы¦печенье для овечки
trick¦Танцевать!¦Поймать косточку!¦Погоня за клубком!¦Позвонить в колокольчик!¦Прыгнуть через забор!
n1¦Идеальный галоп!¦Идеально поймано!¦Идеальный кошачий прыжок!¦Му-у-удро!¦Прыжок через забор!
n2¦Вот это скачка!¦Вот это нюх на числа!¦Приземление на четыре лапы!¦Ответ — самые сливки!¦Мягко, как шёрстка!''')
N['en']={'horse':'Star,Choco,Luna,Honey,Chestnut,Stormy,Flash','dog':'Brownie,Toffee,Rex,Popcorn,Sherlock,Lucky,Alaska','cat':'Ginger,Sapphire,Midnight,Smokey,Tiger,Snowy,Caramel','cow':'Domino,Cinnamon,Milky,Ruby,Mocha,Heidi,Blueberry','sheep':'Fluffy,Coconut,Marshmallow,Espresso,Bonbon,Viking,Rosie'}
N['ar']={'horse':'نجم,شوكو,قمر,عسل,كستناء,عاصفة,برق','dog':'براوني,توفي,ريكس,بوشار,شرلوك,لاكي,ألاسكا','cat':'مشمش,سافير,ليل,سموكي,نمّور,ثلجي,كراميل','cow':'دومينو,قرفة,ميلكي,ياقوتة,موكا,هايدي,توتة','sheep':'غيمة,جوزة,مارشميلو,إسبريسو,بونبون,فايكنغ,روزي'}
N['ru']={'horse':'Звёздочка,Шоко,Луна,Медок,Каштан,Буря,Молния','dog':'Брауни,Тоффи,Рекс,Попкорн,Шерлок,Лаки,Аляска','cat':'Рыжик,Сапфир,Ночка,Дымок,Тигруша,Снежок,Карамель','cow':'Домино,Корица,Милка,Руби,Мокко,Хайди,Черничка','sheep':'Пушинка,Кокос,Зефирка,Эспрессо,Бонбон,Викинг,Рози'}
for l in N:
    for a in N[l]:N[l][a]=N[l][a].split(',');assert len(N[l][a])==7 and len(set(N[l][a]))==7
T={}
for i in range(1,5):
    for r in open(f'{S}tl/t{i}.txt',encoding='utf8').read().strip('\n').split('\n'):
        p=r.split('¦');assert len(p)==4,r
        assert int(p[0]) not in T,p[0];T[int(p[0])]=p[1:]
assert sorted(T)==list(range(len(K))),set(range(len(K)))^set(T)
bad=0
ph=lambda s:sorted(set(re.findall(r'\{(\d+)\}',s)))
def say(*x):
    global bad;bad+=1;print(*x)
for i,k in enumerate(K):
    for l,t in zip(['en','ar','ru'],T[i]):
        if ph(k)!=ph(t):say('PH',i,l,ph(k),ph(t),t)
        if re.search('[\u0590-\u05ff]',t):say('HE',i,l,t)
        if l!='ar' and re.search('[\u0600-\u06ff]',t):say('AR',i,l,t)
        if l!='ru' and re.search('[\u0400-\u04ff]',t):say('RU',i,l,t)
        for w in re.findall(r'\{=(\w+)\}',t):
            for a in A:
                if w not in W[l][a]:say('WORD',i,l,a,w)
        if len(re.findall(r'\{~',t))!=len(re.findall(r'\{~[^~}]*~[^~}]*\}',t)):say('GENDER',i,l,t)
        for f in re.findall(r'#\[([^\]]*)\]',t):
            if len(f.split('|'))!={'en':2,'ar':4,'ru':3}[l]:say('FORMS',i,l,f)
        if t.count('{')!=t.count('}') or t.count('(')!=t.count(')') or t.count('[')!=t.count(']'):say('BR',i,l,t)
        if k[:1]==' ' and t[:1]!=' ' or k[-1:]!=' ' and t[-1:]==' ':say('SPACE',i,l,t)
        if k[-1:] in '.!?:' and k[-1:] and t[-1:]!=k[-1:] and not(l=='ar' and k[-1]=='?' and t[-1]=='؟'):say('END',i,l,k[-20:],'|',t[-20:])
iso=lambda t:re.sub(r'(?:[A-Z]+ = )?(?:\{\d+\}|\d+)°','\u2066\\g<0>\u2069',t)
for j,l in enumerate(['en','ar','ru']):
    d={k:T[i][j] for i,k in enumerate(K)}
    if l=='ar':d={k:iso(v) for k,v in d.items()}
    if l=='en':d={k:v.replace('°','°') for k,v in d.items()}
    json.dump({'d':d,'w':W[l],'n':N[l]},open(f'{S}src8/lang/{l}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('problems',bad)
