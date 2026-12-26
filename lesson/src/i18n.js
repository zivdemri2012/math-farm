// ---------- languages and animals: every visible text goes through _t`...` ----------
// inside a text: {0} value, {0}#[one|many] plural (# = the number), {=word} word of the animal, {~he~she} gender of the animal
let LG='he',AN='horse';
const LANGS={},MISS=new Set(),KEYS=new WeakMap(),RTL=()=>LG=='he'||LG=='ar';
const plural=n=>{n=Math.abs(n);const a=n%10,b=n%100;return LG=='ru'?(a==1&&b!=11?0:a>1&&a<5&&(b<12||b>14)?1:2):LG=='ar'?(n==1?0:n==2?1:b>2&&b<11?2:3):n==1?0:1};
const form=(s,n)=>{const l=s.split('|');return l[Math.min(plural(n),l.length-1)].replace('#',n)};
const W=(k,a=AN)=>(LG=='he'?WORDS:LANGS[LG].w)[a][k],NM=(i,a=AN)=>(LG=='he'?NAMES:LANGS[LG].n)[a][i];
const fmt=(s,a)=>s.replace(/\{(\d+)\}(?:#\[([^\]]*)\])?|\{=(\w+)\}|\{~([^~}]*)~([^~}]*)\}/g,(_,i,f,w,he,she)=>f!=null?form(f,a[i]):i!=null?a[i]:w?W(w):W('g')?she:he);
// right-to-left: a mark after a full stop or a colon keeps Latin letters on both sides of it in their places
const RL=new Map(),rl=x=>{let y=RL.get(x);if(y==null)RL.set(x,y=x.replace(/([.:!?]) /g,'$1 \u200f'));return y};
const _t=(s,...a)=>{let k=KEYS.get(s);if(k==null)KEYS.set(s,k=s.reduce((r,c,i)=>r+`{${i-1}}`+c));let x=LG=='he'?k:LANGS[LG].d[k];if(x==null){MISS.add(LG+': '+k);x=k}if(RTL())x=rl(x);return x.includes('{')?fmt(x,a):x};
const ORDER=['horse','dog','cat','cow','sheep'];
const NAMES={horse:['כוכב','שוקו','לבנה','דבש','ערמון','סופה','ברק'],dog:['בראוני','טופי','רקס','פופקורן','שרלוק','לאקי','אלסקה'],cat:["ג'ינג'י",'ספיר','לילה','סמוקי','טיגר','שלגי','קרמל'],cow:['דומינו','קינמון','מילקי','רובי','מוקה','היידי','אוכמנית'],sheep:['פלומה','קוקוס','מרשמלו','אספרסו','בונבון','ויקינג','רוזי']};
const WORDS={
horse:{g:0,one:'סוס',the:'הסוס',many:'סוסים',all:'הסוסים',coins:'גזר אחד|# גזרים',coinp:'גזרים',cake:'עוגת גזר',cakea:'עוגת גזר מצופה קרם, עם גזרים קטנים מעליה',shop:'הסוס המרקד',voice:'הסוס צוהל',mix:'רכיבה חופשית',near:'ליד האורווה',field:'מגרש רכיבה מלבני',half:'תפוח לסוס',trick:'לרקוד!',n1:'דהירה מושלמת!',n2:'ככה רוכבים!'},
dog:{g:0,one:'כלב',the:'הכלב',many:'כלבים',all:'הכלבים',coins:'עצם אחת|# עצמות',coinp:'עצמות',cake:'עוגת עצמות',cakea:'עוגה מקושטת בביסקוויטים בצורת עצם ובפרוסות נקניקייה',shop:'הכלב המגונדר',voice:'הכלב נובח',mix:'טיול חופשי',near:'ליד המלונה',field:'גינת כלבים מלבנית',half:'ביסקוויט לכלב',trick:'לתפוס את העצם!',n1:'תפיסה מושלמת!',n2:'איזה חוש ריח למספרים!'},
cat:{g:0,one:'חתול',the:'החתול',many:'חתולים',all:'החתולים',coins:'כדור צמר אחד|# כדורי צמר',coinp:'כדורי צמר',cake:'עוגת דג',cakea:'עוגה אפויה בצורת דג',shop:'החתול במגפיים',voice:'החתול מיילל',mix:'שוטטות חופשית',near:'על גג הבית',field:'שטיח משחקים מלבני',half:'דג לחתול',trick:'לרדוף אחרי כדור הצמר!',n1:'קפיצת חתול מושלמת!',n2:'נחיתה על ארבע!'},
cow:{g:1,one:'פרה',the:'הפרה',many:'פרות',all:'הפרות',coins:'תפוח אחד|# תפוחים',coinp:'תפוחים',cake:'עוגת תפוחים',cakea:'עוגת תפוחים עגולה, מסודרת בצורת פרח',shop:'הפרה הצוהלת',voice:'הפרה גועה',mix:'מרעה חופשי',near:'ליד הרפת',field:'אחו מלבני',half:'תפוח לפרה',trick:'לצלצל בפעמון!',n1:'מוווושלם!',n2:'תשובה מהשמנת!'},
sheep:{g:1,one:'כבשה',the:'הכבשה',many:'כבשים',all:'הכבשים',coins:'תלתן אחד|# תלתנים',coinp:'תלתנים',cake:'עוגת תותים',cakea:'עוגת קצפת עם תותים',shop:'הכבשה המסולסלת',voice:'הכבשה פועה',mix:'קפיצה חופשית',near:'ליד הדיר',field:'דיר מלבני',half:'עוגייה לכבשה',trick:'לקפוץ מעל הגדר!',n1:'קפיצה מעל הגדר!',n2:'חלק כמו צמר!'}};
