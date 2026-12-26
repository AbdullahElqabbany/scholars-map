# the three paths: who took from whom, where and when -> paths.json (read by merge.py)
# Every Arabic sentence is looked up in the book's text (source/paths, not in the repository) and gets its page from there.
# python paths.py
import json,re,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
BOOK=dict(tarikh='Tarikh al-Islam',husn='Husn al-Muhadarah',mulaqqin='Tabaqat al-Awliya of Ibn al-Mulaqqin',durar='al-Durar al-Kaminah',daw2="al-Daw' al-Lami'",daw3="al-Daw' al-Lami'",nayl='Nayl al-Ibtihaj',istiqsa='al-Istiqsa',shajara='Shajarat al-Nur',hilya='Hilyat al-Bashar',
 rajab='Dhayl Tabaqat al-Hanabilah',sharji='Tabaqat al-Khawass',silk='Silk al-Durar',nuzha='Nuzhat al-Khawatir',nuzha2='Nuzhat al-Khawatir',nuzha3='Nuzhat al-Khawatir',shaq2="al-Shaqa'iq al-Nu'maniyyah",shaqaiq="al-Shaqa'iq al-Nu'maniyyah",khulasa='Khulasat al-Athar',wasit='al-Wasit fi Tarajim Udaba\' Shinqit')
ONE={'husn','shaq2','shaqaiq','sharji','wasit','x'}
JUNK=re.compile(r'PageV\w+?P\d+|/|\*|\(¬?\d+\)|¬\d+|[\[\]]'); TX={}
def page(b,q):
    T=TX.setdefault(b,json.load(open(f'source/paths/{b}.json',encoding='utf8'))); want=re.sub(r'\s+',' ',q).strip()
    for t in T:
        keep=[];ix=[];last=' '; skip=bytearray(len(t))
        for m in JUNK.finditer(t): skip[m.start():m.end()]=b'\1'*(m.end()-m.start())
        for k,c in enumerate(t):
            if skip[k]: continue
            c=' ' if c.isspace() else c
            if c==' ' and last==' ': continue
            keep.append(c); ix.append(k); last=c
        p=''.join(keep).find(want)
        if p<0: continue
        m=re.compile(r'PageV(\d+)P(\d+)').search(t,ix[p+len(want)-1]); assert m,(b,q)
        v,n=int(m[1]),int(m[2]); return f'{BOOK[b]}, '+(f'p. {n}' if not v or b in('shaq2','shaqaiq','sharji','wasit') else f'vol. {v}, p. {n}')
    raise AssertionError((b,q))
Q=lambda b,ar,en,**k:dict(q=[dict(ar=ar,at=page(b,ar))],en=en,**k)
N=lambda x:dict(note=x)
OVER='The line is dotted because it passes over shaykhs who are not shown.'
EST='The book gives no year for this, so the map estimates it.'
# (key, name, city, year on the map, what the row says, from whom, straight from him?, the line under the map, sources)
SH=[
('birth','Imam Abu al-Hasan al-Shadhili','ghumarah',591,'b. 591',None,1,'Imam Abu al-Hasan al-Shadhili is born in Ghumarah, in the far Maghrib.',
 [Q('husn','منشؤه بالغرب الأقصى، ومبدأ ظهوره بشاذلة','He grew up in the far Maghrib, and first became known at Shadhilah.'),N("The year and the district are in al-A'lam, vol. 4, p. 305.")]),
('shadhilah','','shadhilah',625,'undated','birth',1,'He settles at Shadhilah near Tunis, the village the path is named after.',
 [Q('husn','منشؤه بالغرب الأقصى، ومبدأ ظهوره بشاذلة','He grew up in the far Maghrib, and first became known at Shadhilah.'),N(EST)]),
('alex','','alexandria',642,'undated','shadhilah',1,'He moves to Alexandria and teaches there.',
 [Q('tarikh','فسكن الإسكندرية مدة، وسار إلى الحج وحج مرات','He lived in Alexandria for a time, went for Hajj and made it several times.'),N(EST)]),
('desert','','aydhab-desert',656,'d. 656','alex',1,"Imam al-Shadhili passes away in the desert of 'Aydhab, on his way to Makkah.",
 [Q('husn','مات في ذي القعدة سنة ست وخمسين وستمائة بصحراء عيذاب متوجها إلى مكة',"He passed away in Dhu al-Qa'dah 656 in the desert of 'Aydhab, on his way to Makkah.")]),
('mursi',"Abu al-'Abbas al-Mursi",'alexandria',686,'d. 686','alex',1,"His student Abu al-'Abbas al-Mursi carries on the path in Alexandria.",
 [Q('mulaqqin','صحب الشاذلي، وصحبه تاج الدين بن عطاء الله، والشيخ ياقوت.',"He was the companion of al-Shadhili, and Taj al-Din ibn 'Ata' Allah and Shaykh Yaqut were his companions."),Q('mulaqqin','مات سنة ست وثمانين وستمائة','He passed away in 686.')]),
('ata',"Ibn 'Ata' Allah",'cairo',709,'d. 709','mursi',1,"Ibn 'Ata' Allah, author of the Hikam, takes it to Cairo.",
 [Q('husn','وصحب في التصوف، الشيخ أبا العباس المرسي',"In tasawwuf he was the companion of Shaykh Abu al-'Abbas al-Mursi."),Q('husn','مات بالمدرسة المنصورية من القاهرة في ثالث عشر جمادى الآخرة سنة تسع وسبعمائة','He passed away in the Mansuriyyah madrasah in Cairo on 13 Jumada II 709.')]),
('yaqut',"Yaqut al-'Arshi",'alexandria',732,'d. 732','mursi',1,"Yaqut al-'Arshi, from Abyssinia, is al-Mursi's student in Alexandria.",
 [Q('husn','أخذ الطريق عن الشيخ أبي العباس المرسي',"He took the path from Shaykh Abu al-'Abbas al-Mursi.")]),
('wafa','Muhammad Wafa','cairo',765,'d. 765','yaqut',1,"Muhammad Wafa begins the Wafa'iyyah branch in Cairo.",
 [Q('durar','وأخذ عن الشيخ ياقوت وغيره','He took from Shaykh Yaqut and others.'),N("The year is in al-A'lam, vol. 7, p. 37, which places him and his family in Egypt.")]),
('maylaq','Ibn al-Maylaq','cairo',797,'d. 797','alex',0,'Ibn al-Maylaq, a judge in Cairo, belongs to the path.',
 [Q('husn','محمد بن عبد الدائم بن محمد بن سلامة المصري الشاذلي',"Muhammad ibn 'Abd al-Da'im ibn Muhammad ibn Salamah, of Egypt, al-Shadhili."),Q('husn','مات سنة سبع وتسعين وسبعمائة','He passed away in 797.'),N(OVER)]),
('mocha',"'Ali ibn 'Umar al-Qurashi",'mocha',828,'d. 828','maylaq',1,"'Ali ibn 'Umar al-Qurashi takes it to Mocha in Yemen.",
 [Q('daw2','إلى المخا وأخذ عن جده أحد أصحاب القاضي ناصر الدين بن الميلق',"[His grandson moved] to Mocha, and took from his grandfather, one of the companions of the judge Nasir al-Din ibn al-Maylaq."),N("The year is in al-A'lam, vol. 4, p. 316, which also says that he settled in Mocha.")]),
('jazuli','Muhammad al-Jazuli','afughal',870,'d. 870','alex',0,"Imam al-Jazuli, author of Dala'il al-Khayrat, spreads it in the far Maghrib.",
 [Q('istiqsa','نقل الشيخ الجزولي رضي الله عنه من مدفنه بآفغال إلى مراكش','The moving of Shaykh al-Jazuli, may Allah be pleased with him, from his grave at Afughal to Marrakesh.'),N("The year is in Shajarat al-Nur, vol. 1, p. 381. Al-A'lam, vol. 6, p. 151, counts his followers as a branch of the Shadhiliyyah."),N(OVER)]),
('zarruq','Ahmad Zarruq','misratah',899,'d. 899','alex',0,'Ahmad Zarruq of Fez settles in Misratah.',
 [Q('nayl','توفي بتكرين من عمل طرابلس في صفر عام تسعة وتسعين وثمانمائة','He passed away at Takrin, in the district of Tripoli, in Safar 899.'),Q('istiqsa','وكانت وفاته بمسراته من أعمال طرابلس','He passed away at Misratah, in the district of Tripoli.'),N(OVER)]),
('darqawi',"al-'Arabi al-Darqawi",'banu-zarwal',1239,'d. 1239','zarruq',0,"Al-'Arabi al-Darqawi teaches it in the hills north of Fez.",
 [Q('shajara','عن الشيخ أحمد زروق بسنده للإمام الشاذلي','[His chain goes back] to Shaykh Ahmad Zarruq, by his chain to Imam al-Shadhili.'),N("Shajarat al-Nur names nine shaykhs between the two. The place, Banu Zarwal, is in al-A'lam, vol. 4, p. 223."),N(OVER)]),
('madani','Muhammad Hasan Zafir al-Madani','tripoli-maghrib',1240,'after 1239','darqawi',1,'Muhammad Zafir al-Madani returns to Madinah, and his branch spreads most in Tripoli.',
 [Q('shajara','ثم رجع لشيخه وأقام عنده سنين إلى أن توفي سنة 1239ه','Then he returned to his shaykh and stayed with him for years, until [his shaykh] passed away in 1239.'),Q('shajara','وانتشرت واتسع مجالها بالجزائر وإفريقية وخصوصا في طرابلس','It spread widely in Algeria and Ifriqiyah, and above all in Tripoli.')]),
('yashruti',"'Ali al-Yashruti",'acre',1266,'1266','madani',1,"'Ali al-Yashruti of Bizerte brings it to Akka in Palestine.",
 [Q('hilya','ثم أخذ الطريقة الشاذلية عن أستاذ العصر، وفرد الدهر، الأستاذ الكبير والعالم الشهير، أبي محمد بن حمزة ظافر المدني','Then he took the Shadhili path from the master of the age, Abu Muhammad ibn Hamzah Zafir al-Madani.'),Q('hilya','فطلع إلى عكا','So he went up to Akka.',note='The book gives 1266 for his coming to Akka and nearby Tarshiha. He passed away there in 1316.')]),
('zafir','Muhammad Zafir al-Madani, his son','istanbul',1291,'about 1291','madani',1,'Muhammad Zafir, son of al-Madani, teaches it in Istanbul.',
 [Q('hilya','تمرض ودعاه داعي السعود إلى جنة الخلود، ودفن في الآستانة','He fell ill, and was called to the Garden of eternity, and was buried in Istanbul.',note='That was in 1315. The year he settled there is worked out from the same entry.'),Q('shajara','أخذ عنه ابنه الشيخ محمد ظافر','His son Shaykh Muhammad Zafir took from him.')]),
]
QA=[
('birth',"Shaykh 'Abd al-Qadir al-Jilani",'jilan',471,'b. 471',None,1,"Shaykh 'Abd al-Qadir is born in Jilan.",
 [dict(note="Imam al-Dhahabi gives Jilan and 471 in Tarikh al-Islam. Ibn Rajab gives 490 or 491, though he too says that the Shaykh lived to ninety.")]),
('baghdad','','baghdad',488,'488','birth',1,'He comes to Baghdad at eighteen, and later teaches in his madrasah.',
 [Q('rajab','وظهر له صيت بالزهد','And he became well known for his zuhd.'),N('The year 488 and his age are from Ibn al-Najjar, quoted in Tarikh al-Islam.')]),
('haddad',"'Ali al-Haddad",'shazhab',560,'undated','baghdad',1,"'Ali al-Haddad takes it from him by the Ka'bah and brings it to Yemen.",
 [Q('sharji','وغالب مشايخ اليمن يرجعون في نسبة الخرقة اليه','Most of the shaykhs of Yemen trace the khirqah back to him.'),N("The book gives Sha'ban 561 for their meeting. Ibn Rajab dates the Shaykh's passing to Rabi' II of that year, so the map leaves it undated.")]),
('passing',"Shaykh 'Abd al-Qadir",'baghdad',561,'d. 561','baghdad',1,"Shaykh 'Abd al-Qadir passes away in Baghdad, and is buried in his madrasah.",
 [Q('rajab','ودفن من وقته بمدرسته. وبلغ تسعين سنة','He was buried at once in his madrasah. He had reached ninety.'),Q('rajab','ربيع الآخر سنة إحدى وستين وخمسمائة بعد المغرب',"Rabi' II 561, after Maghrib.")]),
('razzaq',"'Abd al-Razzaq, his son",'baghdad',603,'d. 603','baghdad',1,"His son 'Abd al-Razzaq follows him in Baghdad.",
 [Q('rajab','وتوفي ليلة السبت سادس شوال سنة ثلاث وستمائة','He passed away on the night of Saturday, 6 Shawwal 603.')]),
('cairo',"'Ali ibn Muhammad al-Qadiri",'cairo',853,'d. 853','baghdad',0,"'Ali ibn Muhammad, of the Shaykh's family, leads the path in Cairo.",
 [Q('daw3','وشيخ القادرية لبس الخرقة القادرية من آبائه وألبسها جماعة','The shaykh of the Qadiriyyah. He received the Qadiri khirqah from his fathers and gave it to many.'),Q('daw3','مات في صفر سنة ثلاث وخمسين','He passed away in Safar [8]53.'),N(OVER)]),
('halab','Muhammad ibn Shah Mir','aleppo',880,'before 887','baghdad',0,"Muhammad ibn Shah Mir, of the Shaykh's family, grows up in Aleppo.",
 [Q('nuzha2','أحد المشايخ الجيلية، ولد ونشأ بمدينة حلب','One of the Jilani shaykhs. He was born and grew up in the city of Aleppo.'),N(OVER)]),
('uch','','uch',887,'887','halab',1,'He settles at Uch, on the Indus, and teaches there until 923.',
 [Q('nuzha2','فرجع إلى الهند وسكن بمدينة أج سنة سبع وثمانين وثمانمائة','He returned to India and settled in the city of Uch in 887.')]),
('haqq',"'Abd al-Haqq al-Dihlawi",'delhi',985,'985','uch',0,"'Abd al-Haqq of Delhi, the hadith scholar, takes it from a shaykh of Uch.",
 [Q('nuzha','وبايع الشيخ موسى ابن حامد الحسني الأجي سنة خمس وثمانين وتسعمائة','He gave the pledge to Shaykh Musa ibn Hamid al-Hasani of Uch in 985.'),N(OVER)]),
('mir','Miyan Mir','lahore',1045,'d. 1045','baghdad',0,'Miyan Mir lives and teaches in Lahore for some sixty years.',
 [Q('nuzha3','وأخذ الطريقة عن الشيخ خضر السيوستاني، وانتقل باشارته إلى لاهور وله خمس وعشرون سنة','He took the path from Shaykh Khidr of Siwistan, and moved to Lahore at his word, aged twenty-five.'),Q('nuzha3','توفي لسبع خلون من ربيع الأول سنة خمس وأربعين وألف',"He passed away on 7 Rabi' I 1045."),N(OVER)]),
('mulla','Mulla Shah al-Badakhshi','kashmir',1072,'d. 1072','mir',1,'His student Mulla Shah takes it to Kashmir.',
 [Q('nuzha3','ولازم الشيخ محمد مير اللاهوري، وأخذ عنه الطريقة','He stayed close to Shaykh Muhammad Mir of Lahore, and took the path from him.'),Q('nuzha3','توفي سنة اثنتين وسبعين وألف','He passed away in 1072.')]),
('hamah',"'Abd al-Razzaq al-Kilani",'hamah',1080,'undated','baghdad',0,"In Hamah the Shaykh's family has led the path for generations.",
 [Q('silk','شيخ السجادة القادرية بحماة',"[His kinsman 'Ali al-Kilani was] the head of the Qadiriyyah in Hamah."),N(EST),N(OVER)]),
('nabulusi',"'Abd al-Ghani al-Nabulusi",'damascus',1143,'d. 1143','hamah',1,"'Abd al-Ghani al-Nabulusi takes it from him for Damascus.",
 [Q('silk','وأخذ طريق القادرية عن الشيخ السيد عبد الرزاق الحموي الكيلاني',"He took the way of the Qadiriyyah from the sayyid, Shaykh 'Abd al-Razzaq al-Kilani of Hamah.")]),
('kunti','al-Mukhtar al-Kunti','azawad',1226,'d. 1226','baghdad',0,'Al-Mukhtar al-Kunti spreads it across the Sahara from Azawad.',
 [Q('wasit','كان الشيخ المذكور، من أفراد عصره علما وصلاحا','The Shaykh was among the few of his age in knowledge and righteousness.'),N("His Qadiri chain is in Fahras al-Faharis, vol. 2, p. 719. The year is in al-A'lam, vol. 7, p. 92."),N(OVER)]),
('sidiyya','Sidiyya al-Kabir','boutilimit',1283,'d. about 1283','kunti',1,'Sidiyya al-Kabir brings it home to the land of Shinqit.',
 [Q('wasit','ولما تضلع من علمه، شد الرحل إلى الشيخ المختار الكنتي بآزواد من مسيرة شهر','He set out for Shaykh al-Mukhtar al-Kunti in Azawad, a month away.'),Q('wasit','إنه مات سنة ثلاث وثمانين ومائتين وألف، أو نحو ذلك','He passed away in 1283 or about then.'),N("He stayed with al-Mukhtar for six months, and then with his son for twenty years. The book names his people, and Boutilimit, their town, is general knowledge.")]),
]
NQ=[
('naqshband',"Shaykh Baha' al-Din Naqshband",'bukhara',791,'d. 791',None,1,"Shaykh Baha' al-Din Naqshband teaches in Bukhara.",
 [Q('shaq2','اصل هذه الطريقة خواجه بهاء الدين النقشبندي',"The origin of this path is Khwajah Baha' al-Din Naqshband."),Q('shaq2','مات قدس سره ليلة الاثنين الثالثة من شهر ربيع الاول سنة احدى وتسعين وسبعمائة',"He passed away on the night of Monday, 3 Rabi' I 791."),N("The path has its own chain before him. The map begins with the shaykh it is named after.")]),
('parsa','Muhammad Parsa','madinah',822,'d. 822','naqshband',1,'His student Muhammad Parsa makes Hajj and passes away in Madinah.',
 [Q('shaq2','وهو من جملة اصحاب خواجه بهاء الدين',"He was one of the companions of Khwajah Baha' al-Din."),Q('shaq2','وتوفي بعد زيارة النبي عليه السلام في اليوم الرابع والعشرين من ذي الحجة','He passed away after visiting the Prophet, upon him be peace, on 24 Dhu al-Hijjah.')]),
('ahrar',"'Ubayd Allah al-Ahrar",'samarqand',895,'d. 895','naqshband',0,"'Ubayd Allah al-Ahrar teaches in Samarqand, and many come to him.",
 [Q('shaq2','أخذ جدي طريقة التصوف عن المولى يعقوب الجرخي',"[His grandson said:] My grandfather took the way of tasawwuf from Mawla Ya'qub al-Charkhi."),Q('shaq2','توفي قدس سره في سنة خمس وتسعين وثمانمائة وقبره الشريف بظاهر سمرقند','He passed away in 895, and his grave is outside Samarqand.'),N(OVER)]),
('ilahi',"'Abd Allah al-Ilahi",'yenice',896,'d. 896','ahrar',1,"'Abd Allah al-Ilahi takes it from Samarqand to the Ottoman lands.",
 [Q('shaqaiq','ووصل هناك إلى خدمة الشيخ العارف بالله خواجه عبيد الله السمرقندي وحصل عنده الطريقة',"There he came into the service of Khwajah 'Ubayd Allah of Samarqand, and learnt the path from him."),Q('shaqaiq','ومات هناك سنة ست وتسعين وثمانمائة','He passed away there [at Vardar Yenicesi] in 896.')]),
('jami',"'Abd al-Rahman al-Jami",'herat',898,'d. 898','ahrar',1,"'Abd al-Rahman al-Jami, scholar and poet, belongs to it in Herat.",
 [Q('shaq2','وصحب مع خواجه عبيدالله السمرقندي وانتسب اليه اتم الانتساب',"He kept the company of Khwajah 'Ubayd Allah of Samarqand, and was wholly attached to him."),Q('shaq2','بهراة سنة ثمان وتسعين وثمانمائة','In Herat, in 898.'),N("He first took it from Sa'd al-Din al-Kashghari, as the same page says.")]),
('bukhari','Ahmad al-Bukhari','istanbul',922,'d. 922','ilahi',1,'Ahmad al-Bukhari, his companion, brings it to Istanbul.',
 [Q('shaqaiq','صحب اولا الشيخ عبيد الله السمرقندي ثم صحب بامره الشيخ الالهي وسافر معه إلى بلاد الروم',"He was first with Shaykh 'Ubayd Allah of Samarqand, then at his word with Shaykh al-Ilahi, and travelled with him to the lands of Rum."),Q('shaqaiq','مات رحمه الله تعالى في سنة اثنتين وعشرين وتسعمائة','He passed away in 922, may Allah have mercy on him.')]),
('baqi','Muhammad al-Baqi','delhi',1014,'d. 1014','ahrar',0,'Muhammad al-Baqi of Kabul brings it to Delhi.',
 [Q('khulasa','وما انتشرت هذه السلسلة المباركة فى الهند الا منه','This blessed chain spread in India only through him.'),N(OVER)]),
('sirhindi','Ahmad al-Sirhindi','sirhind',1034,'d. 1034','baqi',1,'Ahmad al-Sirhindi carries it to Sirhind.',
 [Q('nuzha','الشيخ الأجل رضي الدين عبد الباقي النقشبندي رضي الله عنه، فأخذ عنه الطريقة النقشبندية',"[He came to] the great Shaykh Radi al-Din 'Abd al-Baqi al-Naqshbandi, may Allah be pleased with him, and took the Naqshbandi path from him."),Q('nuzha','وكانت وفاة الشيخ أحمد المجدد لليلتين بقيتا من صفر سنة أربع وثلاثين وألف بمدينة سرهند','Shaykh Ahmad al-Mujaddid passed away in the city of Sirhind, two nights before the end of Safar 1034.')]),
('taj',"Taj al-Din al-'Uthmani",'makkah',1050,'d. 1050','baqi',1,"Taj al-Din al-'Uthmani takes it to Makkah.",
 [Q('khulasa','فله طريق النقشبندية من الخوجة محمد الباقي','He has the way of the Naqshbandiyyah from Khwajah Muhammad al-Baqi.'),Q('khulasa','ثامن عشر جمادى الأولى سنة خمسين وألف','18 Jumada I 1050.')]),
('masum',"Muhammad Ma'sum",'sirhind',1079,'d. 1079','sirhindi',1,"Al-Sirhindi's son Muhammad Ma'sum teaches after him in Sirhind.",
 [Q('nuzha','كان أحب أولاد أبيه وأشبههم سمتا به','He was the dearest of his father\'s children to him, and the most like him in conduct.'),Q('nuzha','توفي في اليوم التاسع من ربيع الأول سنة تسع وسبعين وألف بمدينة سرهند',"He passed away on 9 Rabi' I 1079 in the city of Sirhind.")]),
('murad','Murad al-Bukhari','damascus',1081,'after 1080','masum',1,"Murad al-Bukhari of Samarqand learns it in India and settles in Damascus.",
 [Q('silk','الشيخ محمد معصوم الفاروقي المنسوب إلى الامام عمر الفاروق رضي الله عنه فلازمه وتتلمذ له وأخذ عنه',"[He came to] Shaykh Muhammad Ma'sum al-Faruqi, a descendant of our master 'Umar al-Faruq, may Allah be pleased with him, stayed with him, became his student and took from him."),Q('silk','ومنها وفد إلى دمشق وقطن بها وكان دخوله ووفوده إليها بعد الثمانين وألف','From there he came to Damascus and made it his home. That was after 1080.')]),
('murad2','','istanbul',1092,'1092','murad',1,'He goes on to Istanbul, where he passes away in 1132.',
 [Q('silk','ففي سنة اثنتين وتسعين وألف قصد التوجه لبلاد الروم فارتحل إلى دار الملك قسطنطينية','In 1092 he set out for the lands of Rum, and travelled to the capital, Istanbul.'),Q('silk','وكانت وفاته في قسطنطينية في ليلة الثلاثاء ثاني عشر ربيع الثاني سنة اثنتين وثلاثين ومائة وألف',"He passed away in Istanbul on the night of Tuesday, 12 Rabi' II 1132.")]),
('jan','Mirza Jan-i Janan','delhi',1195,'d. 1195','masum',0,'Mirza Jan-i Janan teaches in Delhi.',
 [Q('nuzha','ثم انجذب إلى الشيخ نور محمد البدايوني فأعرض عن الدنيا وصحبه أربع سنين وأخذ عنه الطريقة النقشبندية',"Then he was drawn to Shaykh Nur Muhammad al-Badayuni, turned away from the world, stayed with him for four years and took the Naqshbandi path from him."),N(OVER)]),
('ghulam',"Ghulam 'Ali",'delhi',1196,'from 1195','jan',1,"Ghulam 'Ali takes his shaykh's place in Delhi, until 1240.",
 [Q('nuzha','جانجانان العلوي الدهلوي وله اثنان وعشرون سنة، واشتغل عليه بالأذكار والأشغال مدة طويلة',"[He stayed close to] Jan-i Janan when he was twenty-two, and was busy under him with dhikr for a long time."),Q('nuzha','مات لثمان بقين من صفر سنة أربعين ومائتين وألف بدهلي','He passed away in Delhi, eight nights before the end of Safar 1240.')]),
('khalid','Khalid al-Baghdadi','baghdad',1226,'1226','ghulam',1,'Khalid al-Baghdadi learns it in Delhi and brings it to Baghdad.',
 [Q('hilya','فلم يمض عليه نحو خمسة أشهر حتى صار من أهل الحضور والمشاهدة',"[In the service of Shaykh 'Abd Allah of Delhi, who is Ghulam 'Ali,] some five months had not passed before he was among the people of presence and witnessing."),Q('hilya','فوصل السليمانية عام ألف ومائتين وستة وعشرين','He reached Sulaymaniyyah in 1226 [and went on to Baghdad that year].')]),
('khalid2','','damascus',1238,'1238','khalid',1,'He moves to Damascus, and passes away there in 1242.',
 [Q('hilya','ثم ارتحل قدس سره من بغداد إلى الشام بأهله وعياله واستوطن دمشق','Then he moved from Baghdad to Sham with his family, and made Damascus his home.'),Q('hilya','في عام قدومه دمشق، وذلك عام ألف ومائتين وثمانية وثلاثين','In the year he came to Damascus, 1238.')]),
]
END='The map stops here, about 1300 AH. May Allah have mercy on them all.'
W=[dict(i='path:shadhili',n='Shadhiliyyah',a='الطريقة الشاذلية',u='shadhili shadhiliyya shadhiliya shadiliya shazili shazuli chadhili chadiliya sufi path tariqa tariqah silsila order tasawwuf',o='From Alexandria to the Maghrib, Yemen, Sham and Istanbul',steps=SH,to=1317),
 dict(i='path:qadiri',n='Qadiriyyah',a='الطريقة القادرية',u='qadiri qadiriyya qadiriya kadiri jilani gilani sufi path tariqa tariqah silsila order tasawwuf',o='From Baghdad to Yemen, Egypt, Sham, India and the Sahara',steps=QA,to=1300),
 dict(i='path:naqshbandi',n='Naqshbandiyyah',a='الطريقة النقشبندية',u='naqshbandi naqshbandiyya naqshbandiya naqshibandi nakshbandi naqshband sufi path tariqa tariqah silsila order tasawwuf',o='From Bukhara to Istanbul, India, Makkah and Damascus',steps=NQ,to=1243)]
out=[];det={}
for w in W:
    S=w.pop('steps'); K=[s[0] for s in S]; to=w.pop('to'); assert len(set(K))==len(K)
    s_=[];l=[]
    for k,(key,name,city,y,lab,fr,sure,say,src) in enumerate(S):
        z=S[k+1][3] if k+1<len(S) else to; assert z>y,(key,y,z); r=K.index(fr) if fr else -1; assert r<k,key
        s_.append([city,y,z,sure,lab,r,name]); l.append(say)
    out.append(dict(**w,path=1,s=s_,l=l,e=END if to>1290 else 'The map stops here, in 1242 AH. May Allah have mercy on them all.')); det[w['i']]={k:s[8] for k,s in enumerate(S)}
json.dump(dict(w=out,det=det),open('paths.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
print([(w['n'],len(w['s'])) for w in out],'longest line',max(len(x) for w in out for x in w['l']))
