# v8 plan (survives context summaries)
Animals: horse dog cat cow sheep (5th = sheep: sound available CC0, good frontal photos)
Sounds snd/{dog,cat,cow,sheep}.mp3 = CC0 Joseph SARDIN BigSoundBank (same repo as neigh)
Shops: הסוס המרקד / הכלב המגונדר / החתול במגפיים / הפרה הצוהלת / הכבשה המסולסלת
Photo candidates: an/c/<animal>_<id>.jpg (OpenImages train), credits from train-im.csv.gz
Scenes: dog bg a767050068910c08 exam 497fea5ccaacddca strip 933ccab0d635e81c cake ae0c85e3026129e7(bone cake) | cat bg 901068c24bcdedf4 exam ef25b160872b3d41/41ba333ff04511aa strip 00a75c9413948f9b cake 6ebd4583a0021271(fish-shaped cake) | cow bg db71056640321b7a exam 2ce1335f46db4ce6/cadbf21bc794ce2b strip 11de6c94bc3ebd97 cake 7f4fe9ae895a2e0c(apple) | sheep bg b181d2797c5cec35 (or 960b0b94cd4db67b) exam 7c68d5eaff52efb5 strip c7f08b3176a59186 cake a933fea871a2460a(strawberry)
Final picks (order=unit): dog 1d8e 28bc 0053 979a b051 1bec f5e5 (res 6d2b c154) | cat a88d d4a4 1447 e73b ce08 d4d4 c107 (res 2a5e) | cow 7e59 5194 7d8e 8717 6bad(cropped right half x>=524) 14ab 57dd (res 0e9a 71a4) | sheep 61ed 8831 75f6 0b8b c2fe f5b4 efe6 (res f578). src/ = originals, cut/ = BiRefNet cutouts (cutq.py runs in background, picks up new files in src/, stops on src/STOP)
Shop idea: dog: detective fedora(cowboy_f97308/f7d388), aviator cap(hat_cc2fc2), police cap(hat_beffa3), plaid cap(hat_5d2f87), green bowler, cat-ears hat; round glasses/goggles; dotted bandana, collar+bone tag, bow tie; hero cape, raincoat, striped sweater
 cat: musketeer hat(outback+feather), turquoise crown(tiara_ca10ce), glitter striped fedora(sunhat_97d27c), emerald tiara(tiara_b6987d), party cone...; cat-eye glasses; big red bow(tie_6c6c11), bell collar, pearls; tuxedo, leopard, starry cape
 cow: straw hat, flower wreath, sombrero(Tsomb_6bd333 mannequin), pith helmet(sunhat_bfd439), grey cowboy(cowboy_705e6b), blue cowboy(Tcowboy_59ff74 mannequin); cow bell, lei(Tlei_c1aeec), gingham bandana; picnic blanket, daisy blanket
 sheep: knit beanies(hat_0e3407 hat_23056f hat_d046f6 hat_acc4e7), earflap(Tknit_c532a7), pink-heart tiara(tiara_381881); hearts/pastel glasses; knit scarves, pink bow; snowflake sweater, pyjama stars
CODE DESIGN: tag function _t`עברית ${x}` -> key 'עברית {0}' -> LANGS[lang][key]; in translations {0#one|few|many} = plural by arg 0 (en 2 forms, ru 3, ar 4: 1/2/3-10/11+), {=word} = animal word, {~m~f} = gender of the animal in that language.
 U/CATS/IT/EX/NICE re-evaluated on language/animal change (init). practice exercises keep a seed so that they can be re-made in another language.
 state key 'farm8' {lang,an,g,ex,name,mute,z,w:{horse:{u,car,own,wear,cake,ck,fed,sel},...}}, migrated once from 'susim1' (left untouched). wd = current world.
 Pages build: index.html + packs/<animal>.js (PACK(id,{..})) + lang/<xx>.js (LANG(id,{..})), and all-in-one file /home/user/havat-hamatematika-v8.html.
 animal sentences: imagine on number line / stands on number A / walk / crossed 0 / runs then jumps / pen (rect area) / split in half / night temp near barn / debt / height / half turn.
PROGRESS (assets): cutouts all done & reviewed. frames8.py makes dress/<an>_h<k>.png + p<k>.jpg; anchors.js has DR for 28 animals. cows order: 0e9a,5194,7d8e,8717,6bad,14ab,57dd ; dogs 1d8e,28bc,0053,979a,b051,1bec,f5e5 ; cats a88d,d4a4,1447,e73b,ce08,d4d4,c107 ; sheep 61ed,8831,75f6,0b8b,c2fe,f5b4,efe6
STOCK: dog hats det avi pol grn fir she cat(cat-ear knit joke); eye gog rnd cool; neck bandana red dots, bandana blue stars, bow black, collar+bone tag; coat hero raincoat sailor tweed
 cat hats mus wiz tur eme gli par; eye cateye stars monocle; neck red bow, pearls, bell collar, black bow; coat starry leopard hearts musketeer
 cow hats str sun som pit dai mix(wreath); eye flower hippie yellow; neck cowbell, lei, gingham bandana, sunflower garland; coat picnic daisy hawaii denim
 sheep hats bwb ear otb tri pht nig; eye heart roundpink clover; neck cotton scarf, snow scarf, pink bow, clover garland; coat nordic pyjama stripes patchwork
 fabric tiles prebuilt in python (seamless webp), glasses/procedural hats rendered from SVG in chromium
STATUS: assets finished. pk/<an>.json (dog cat cow sheep) = {h[7],race,bg,strip,snd,D{h#,s#,p#,items,t_tiles,cake,slice}}. src8/anchors.js (DRS incl. horse), src8/dress.js new engine (IT[k]=[slot,name,fabric,type,opts]); test sheet: node dt8.js <an> '<json>' out.jpg cols (its IT table has the fabric/type of every new item).
NEXT: src8 i18n (_t tag), app restructure, translations, build8.py
