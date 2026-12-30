# the captions under the year while the map plays: one set for each kind of scholar, and for all scholars the ones marked * from every set.
# (when, who, words, Arabic)   when: 'd' the year he passed away; a year alone must be a year the map already has for him; a year with Arabic must fall in his lifetime,
# and the Arabic must stand in his entry, letter by letter. who: numbers as on the map. A new kind of scholar gets its own set here.
M=' May Allah have mercy on him.'; R=' May Allah be pleased with him.'; T=' May Allah have mercy on them.'
STORY={
'h':[
 ('*d',1,'Abu Bakr al-Siddiq, the first to take such care in accepting hadith, passes away.'+R,'وكان أول من احتاط في قبول الأخبار'),
 ('*20',2,"'Umar ibn al-Khattab teaches those who narrate hadith to verify what they pass on.",'وهو الذي سن للمحدثين التثبت في النقل'),
 ('*d',5,"Ibn Mas'ud, teacher of the Qur'an and fiqh, passes away in Madinah."+R),
 ('*d',13,"Sayyidah 'A'ishah, Mother of the Believers and a great jurist, passes away. May Allah be pleased with her."),
 ('*d',16,'Abu Hurayrah, who had memorised more hadith than any narrator of his time, passes away.'+R),
 ('*d',18,"Ibn 'Abbas, called the interpreter of the Qur'an, passes away in al-Ta'if."+R,'نعم ترجمان القرآن بن عباس'),
 ('d',(17,22),"Ibn 'Umar and Abu Sa'id al-Khudri pass away in the same year. May Allah be pleased with them."),
 ('*d',23,'Anas ibn Malik, who served the Prophet ﷺ, passes away.'+R),
 ('d',(38,51),"Sa'id ibn al-Musayyib and 'Urwah ibn al-Zubayr, scholars of Madinah, pass away in the same year."+T),
 ('d',104,"The caliph 'Umar ibn 'Abd al-'Aziz, known for his justice, passes away in Dayr Sim'an."+M),
 ('*d',(66,74),'Al-Hasan al-Basri and Ibn Sirin pass away in the same year.'+T),
 ('118',199,'Shu\'bah visits Madinah and finds Imam Malik already teaching, at about twenty-five.'),
 ('*d',97,'Al-Zuhri, the leading hadith master of his age and a teacher of Imam Malik, passes away.'+M),
 ('148',199,'At Hajj it is announced that only Imam Malik and Ibn al-Majishun may give fatwa.'),
 ('*d',163,'Imam Abu Hanifah, the jurist of Iraq, passes away.'+M),
 ('d',177,"Al-Awza'i, imam of the people of al-Sham, passes away in Beirut."+M),
 ('*d',198,'Sufyan al-Thawri, called Commander of the Faithful in hadith, passes away in Basrah.'+M,'سفيان أمير المؤمنين في الحديث'),
 ('d',210,'Al-Layth ibn Sa\'d, the leading scholar of Egypt, passes away.'+M),
 ('*d',199,"Imam Malik, the Imam of Madinah and author of the Muwatta', passes away in Madinah."+M),
 ('d',260,'Ibn al-Mubarak, who spent his life travelling for Hajj, jihad and trade, passes away in Hit.'+M,'وافنى عمره في الأسفار حاجا ومجاهدا وتاجرا'),
 ('*195',354,"In Baghdad, Imam al-Shafi'i notices a young man: Ahmad ibn Hanbal."),
 ('199',438,"Imam Ahmad hears hadith from 'Abd al-Razzaq in Yemen."),
 ('*d',354,"Imam al-Shafi'i, author of al-Risalah and al-Umm, passes away in al-Fustat."+M),
 ('210',578,'In Baghdad, Imam al-Bukhari sits with Imam Ahmad, as he does on every visit.'),
 ('*218',438,"Imam Ahmad is questioned in Baghdad and refuses to say that the Qur'an is created."),
 ('220',438,'Imam Ahmad is beaten and then released. He has not given in.'),
 ('d',437,"Yahya ibn Ma'in, who wrote a million hadith with his own hand, passes away in Madinah."+M,'كتبت بيدي ألف ألف حديث'),
 ('*d',438,'Imam Ahmad, compiler of the Musnad, passes away in Baghdad.'+M),
 ('250',613,'Imam Muslim keeps close to Imam al-Bukhari in Nishapur.'),
 ('*d',578,'Imam al-Bukhari, compiler of the Sahih, passes away near Samarqand.'+M),
 ('*d',613,'Imam Muslim, compiler of the Sahih, passes away in Nishapur.'+M),
 ('d',659,'Ibn Majah, author of the Sunan, passes away.'+M),
 ('*d',615,'Abu Dawud, author of the Sunan, passes away in Basrah.'+M),
 ('*d',658,"Al-Tirmidhi, author of the Jami', passes away in Tirmidh."+M),
 ('*d',719,"Al-Nasa'i, author of the Sunan, passes away in al-Ramlah."+M),
 ('*304',(578,613,659,615,658,719),'SIX'),
 ('d',728,'Al-Tabari, imam of tafsir and history, passes away in Baghdad.'+M),
 ('d',797,"Al-Tahawi, the leading Hanafi scholar of Egypt, passes away."+M),
 ('d',879,'Ibn Hibban, author of the Sahih, passes away in Bust.'+M),
 ('*d',875,"Al-Tabarani, who took hadith from a thousand teachers or more, passes away."+M),
 ('*d',925,'Al-Daraqutni, the great hadith master, passes away in Baghdad.'+M),
 ('d',959,'Ibn Mandah, who wrote hadith from about 1,700 teachers, passes away.'+M),
 ('*d',962,'Al-Hakim, author of al-Mustadrak and the history of Nishapur, passes away.'+M),
 ('*d',993,"Abu Nu'aym, hadith master of Isfahan and author of Hilyat al-Awliya', passes away."+M),
 ('d',1016,'Ibn Hazm, author of al-Muhalla, passes away in Labla.'+M),
 ('*d',(1015,1013),"Al-Khatib al-Baghdadi in Iraq and Ibn 'Abd al-Barr in al-Andalus pass away in the same year."+T),
 ('d',1053,'Ibn Tahir al-Maqdisi, who travelled widely on foot for hadith, passes away in Baghdad.'+M),
 ('511',1082,'Al-Silafi sails from Tyre to Alexandria and settles there for the rest of his life.'),
 ('*d',1083,"Al-Qadi 'Iyad, author of al-Shifa, passes away in Marrakesh."+M),
 ('*d',1094,"Ibn 'Asakir, author of the History of Damascus, passes away in Damascus."+M),
 ('*d',1098,'Ibn al-Jawzi, preacher and author of over 250 works, passes away in Baghdad.'+M),
 ('d',1112,"'Abd al-Ghani al-Maqdisi, author of al-'Umdah, passes away in Cairo."+M),
 ('630',1141,'Ibn al-Salah teaches at Dar al-Hadith al-Ashrafiyyah in Damascus and dictates his book on hadith.'),
 ('d',(1129,1141),"Al-Diya' al-Maqdisi and Ibn al-Salah pass away in the same year."+T),
 ('d',1144,'Al-Mundhiri, author of al-Targhib wa-al-Tarhib, passes away in Cairo.'+M),
 ('*d',1162,'Al-Nawawi, author of Riyad al-Salihin, passes away in Nawa.'+M),
 ('d',1166,'Al-Dimyati, the leading hadith master of his time, passes away in Cairo.'+M),
 ('d',1175,'Ibn Taymiyyah, hadith master and jurist, passes away in Damascus.'+M),
 ('*d',1176,'Al-Mizzi, author of Tahdhib al-Kamal, passes away in Damascus.'+M),
],
's':[
 ('173',354,"Imam al-Shafi'i comes to Madinah and reads to Imam Malik."),
 ('195',354,"Imam al-Shafi'i comes to Baghdad and stays two years."),
 ('*199',354,"Imam al-Shafi'i settles in Egypt."),
 ('*d',354,"Imam al-Shafi'i, author of al-Risalah and al-Umm, passes away in al-Fustat."+M),
 ('d',10005,"Al-Buwayti, successor of Imam al-Shafi'i, passes away in prison in Baghdad."+M,'امتحن فصبر، ومات في السجن'),
 ('250',611,"People travel to al-Rabi' from every land to take the books of Imam al-Shafi'i.",'رحل الناس إليه من أقطار الأرض لأخذ علم الشافعي ورواية كتبه'),
 ('*d',10054,"Al-Muzani, whom Imam al-Shafi'i called his champion, passes away in al-Fustat."+M,'المزني ناصر مذهبي'),
 ('280',708,"'Abdan is the first to carry al-Muzani's Mukhtasar to Marw.",'وهو أول من حمل مختصر المزنى إلى مرو'),
 ('*296',10097,"Abu Zur'ah, judge of Damascus, brings the Shafi'i school to a city that had mostly followed al-Awza'i.",'ثم ولي قضاء دمشق، فأدخل فيها مذهب الشافعي وحكم به القضاة بعد أن كان الغالب عليهم مذهب الأوزاعي'),
 ('*d',798,"Ibn Surayj, through whom Shafi'i fiqh spread to most lands, passes away in Baghdad."+M,'انتشر فقه الشافعي في أكثر الآفاق'),
 ('d',772,"Abu 'Awanah, who first brought the school to Isfarayin, passes away there."+M,'وهو أول من أدخل مذهب الشافعي، وتصانيفه إلى اسفراين'),
 ('d',10193,"Abu Ishaq al-Marwazi, who led the school in Baghdad after Ibn Surayj, passes away in al-Fustat."+M),
 ('*355',10117,"Through al-Qaffal al-Shashi, Shafi'i fiqh spreads in the lands beyond the Oxus.",'وعنه انتشر فقه الشافعى بما وراء النهر'),
 ('d',925,'Al-Daraqutni, author of al-Sunan, passes away in Baghdad.'+M),
 ('*395',10270,'Three hundred students of fiqh gather in the lessons of Abu Hamid al-Isfarayini in Baghdad.','وجمع مجلسه ثلاثمائة متفقه'),
 ('d',10446,'Al-Qaffal al-Marwazi, a locksmith until the age of thirty, passes away.'+M,'فلما أتى عليه ثلاثون سنة اشتغل بالفقه حتى صار وحيد زمانه'),
 ('436',10267,'Sulaym al-Razi is the first to spread this knowledge in Tyre, on the coast of al-Sham.','وهو أول من نشر هذا العلم بصور'),
 ('441',1014,'Al-Bayhaqi comes to Nishapur at the request of its imams.'),
 ('*d',(10376,10544),'Al-Mawardi and Abu al-Tayyib al-Tabari pass away in Baghdad in the same year.'+T),
 ('453',10641,'Imam al-Haramayn lives in Makkah for four years, teaching and giving fatwa.','وجاور بمكة أربع سنين يدرس ويفتي'),
 ('*466',10381,'People travel to Abu Ishaq al-Shirazi at the Nizamiyyah in Baghdad from every city.','رحل إليه الناس من الأمصار'),
 ('473',10656,'Nizam al-Mulk builds schools. It is said that he has one in every city of Iraq and Khurasan.','ويقال إن له في كل مدينة بالعراق وخراسان مدرسة'),
 ('d',10641,'Imam al-Haramayn, who taught in Nishapur for close to thirty years, passes away there.'+M,'وبقي على ذلك قريبا من ثلاثين سنة'),
 ('*484',10688,'Al-Ghazali comes to Baghdad to teach at the Nizamiyyah.'),
 ('*d',10688,"Al-Ghazali, author of Ihya' 'Ulum al-Din, passes away in Tus."+M),
 ('d',1062,'Al-Baghawi, author of al-Tahdhib and Sharh al-Sunnah, passes away in Marw al-Rudh.'+M),
 ('526',12208,"Through the family of Ibn Abi 'Aqamah, the Shafi'i school spreads in Tihamah in Yemen.",'وهم الذين نشر الله بهم مذهب الشافعي'),
 ('549',11246,"Ibn Abi 'Asrun moves to Damascus with Nur al-Din and teaches there."),
 ('d',11128,"Yahya al-'Imrani, leader of the Shafi'is of Yemen, passes away in Dhu al-Sufal."+M),
 ('*d',1094,"Ibn 'Asakir, author of the History of Damascus, passes away in Damascus."+M),
 ('*580',10090,"In Cairo, al-Khabushani teaches in the school built for him beside the tomb of Imam al-Shafi'i.",'وعمل له المدرسة المجاورة لضريح الشافعى'),
 ('*d',11359,'Fakhr al-Din al-Razi, author of Mafatih al-Ghayb, passes away in Herat.'+M),
 ('d',11129,"Al-Rafi'i, author of the great commentary al-'Aziz, passes away in Qazwin."+M),
 ('*630',1141,'Ibn al-Salah teaches at Dar al-Hadith al-Ashrafiyyah in Damascus and dictates his book on hadith.'),
 ('649',1162,'Al-Nawawi comes to Damascus and reads al-Tanbih in four and a half months.'),
 ('*d',11584,"'Izz al-Din ibn 'Abd al-Salam, called the Sultan of the Scholars, passes away in Cairo."+M),
 ('*d',1162,'Al-Nawawi, author of al-Minhaj and Riyad al-Salihin, passes away in Nawa.'+M),
 ('*d',1168,"Ibn Daqiq al-'Id, chief judge of Egypt, passes away in Cairo."+M),
 ('724',11774,'Ibn al-Zamlakani becomes chief judge of Aleppo.'),
 ('739',11703,'Taqi al-Din al-Subki is appointed judge of Damascus, and serves for sixteen years.'),
 ('*d',11852,'Al-Dhahabi, hadith master and historian of Islam, passes away in Damascus.'+M),
 ('d',11703,'Taqi al-Din al-Subki passes away in Cairo.'+M),
 ('*774',(11886,11803,11922),'Al-Subki, al-Isnawi and Ibn Kathir, whose books this map reads, pass away within four years.'+T),
 ('d',11960,'Badr al-Din al-Zarkashi, author of al-Bahr, passes away in Cairo.'+M),
 ('*806',(11980,11910,11983),"Ibn al-Mulaqqin, al-Bulqini and Zayn al-Din al-'Iraqi pass away within three years."+T),
 ('d',12020,'Taqi al-Din al-Hisni, scholar and ascetic, passes away in Damascus.'+M),
],
'q':[
 ('*12',15,"Zayd ibn Thabit gathers the Quran in sheets by order of Abu Bakr al-Siddiq. May Allah be pleased with them.",'فأمر زيد بن ثابت بتتبع القرآن وجمعه'),
 ('d',6,"Ubayy ibn Ka'b, master of the reciters, passes away."+R,'سيد القراء'),
 ('d',5,"Ibn Mas'ud, to whom the readings of 'Asim and Hamzah go back, passes away in Madinah."+R),
 ('*30',3,"About this year 'Uthman ibn 'Affan has copies of the mushaf written and sent to Basrah, Kufah, al-Sham and other cities.",'ولما كان في نحو ثلاثين من الهجرة في خلافة عثمان'),
 ('*d',3,"'Uthman ibn 'Affan, who gathered the Ummah on one copy of the Quran, passes away."+R),
 ('50',43,"Abu 'Abd al-Rahman al-Sulami teaches the Quran in the great mosque for forty years.",'في المسجد الأعظم أربعين سنة'),
 ('d',23728,"Nasr ibn 'Asim, said to be the first to put dots in the mushaf, passes away."+M,'ويقال: إنه أول من نقط المصاحف'),
 ('*d',21790,"Ibn 'Amir, imam of the people of al-Sham in the reading of the Quran, passes away."+M,'إمام أهل الشام في القراءة'),
 ('*d',21852,"Ibn Kathir, imam of the people of Makkah in the reading of the Quran, passes away."+M,'إمام أهل مكة في القراءة'),
 ('*d',21496,"'Asim, who led the teaching of recitation in Kufah, passes away."+M,'انتهت إليه رئاسة الإقراء بالكوفة'),
 ('d',(23882,21439),"Abu Ja'far, imam of Madinah in the reading of the Quran, passes away, and so does Shaybah ibn Nisah, the first to write on where to pause."+T,'وهو أول من ألف في الوقوف'),
 ('*d',21283,"Abu 'Amr ibn al-'Ala', who had more teachers than any other of the seven readers, passes away."+M,'فليس في القراء السبعة أكثر شيوخا منه'),
 ('155',22090,"Warsh travels to Nafi' and reads the whole Quran to him several times.",'فعرض عليه القرآن عدة ختمات في سنة خمس وخمسين ومائة'),
 ('*d',21190,'Hamzah al-Zayyat, one of the seven readers, passes away.'+M,'أحد القراء السبعة'),
 ('*d',23718,"Nafi', who taught the Quran for more than seventy years, passes away."+M,'وأقرأ الناس دهرا طويلا نيفا عن سبعين سنة'),
 ('d',21158,"Hafs, who transmitted the reading of 'Asim, passes away."+M),
 ('*d',22212,"Al-Kisa'i, who led the teaching of recitation in Kufah after Hamzah, passes away."+M,'انتهت إليه رئاسة الإقراء بالكوفة بعد حمزة الزيات'),
 ('d',22090,'Warsh, who led the teaching of recitation in Egypt in his time, passes away.'+M,'انتهت إليه رئاسة الإقراء بالديار المصرية في زمانه'),
 ('d',23891,"Ya'qub al-Hadrami, one of the ten readers and imam of the people of Basrah, passes away."+M,'أحد القراء العشرة وإمام أهل البصرة'),
 ('d',22509,"Qalun, who read to Nafi' many times and wrote his reading down, passes away."+M,'قرأت على نافع قراءته غير مرة وكتبتها'),
 ('d',21235,'Khalaf, who memorised the Quran by the age of ten, passes away.'+M,'وحفظ القرآن وهو ابن عشر سنين'),
 ('*d',21159,'Al-Duri, the first to gather the readings, passes away.'+M,'أول من جمع القراءات'),
 ('d',20553,'Al-Bazzi, Quran teacher of Makkah and muezzin of the Sacred Mosque, passes away.'+M,'مقرئ مكة ومؤذن المسجد الحرام'),
 ('*300',10145,"About this year Ibn Mujahid of Baghdad settles on the seven readers, the first to do so.",'فأثبت ابن مجاهد في سنة ثلاثمائة أو نحوها الكسائي'),
 ('d',10145,'Ibn Mujahid, who had eighty-four deputies teaching in his circle, passes away.'+M,'كان ابن مجاهد له في حلقته أربعة وثمانون خليفة يأخذون على الناس'),
 ('d',925,'Al-Daraqutni, the first to put the general rules of the readings in chapters before the single words, passes away.'+M,'وهو أول من وضع أبواب الأصول قبل الفرش'),
 ('392',23645,'Makki ibn Abi Talib writes al-Tabsirah on the readings in al-Qayrawan.','وألفت كتاب التبصرة بالقيروان سنة اثنتين وتسعين وثلاثمائة'),
 ('397',1006,"Abu 'Amr al-Dani leaves al-Andalus for the East in search of knowledge.",'ورحلت إلى المشرق سنة سبع وتسعين'),
 ('d',994,'Al-Talamanki, the first to bring the readings into al-Andalus, passes away.'+M,'وكان أول من أدخل القراءات إليها'),
 ('d',23645,'Makki ibn Abi Talib, author of more than eighty works, passes away.'+M,'تنيف على ثمانين تأليفا'),
 ('440',1006,"Abu 'Amr al-Dani teaches his book Jami' al-Bayan in his house in Denia.",'قراءة عليه في داره بدانية سنة أربعين وأربعمائة'),
 ('*d',1006,"Abu 'Amr al-Dani, author of al-Taysir, passes away."+M),
 ('d',23929,'Al-Hudhali, who met 365 teachers of the Quran from the far Maghrib to Farghanah, passes away.'+M,'فجملة من لقيت في هذا العلم ثلاثمائة وخمسة وستون شيخا من آخر المغرب إلى باب فرغانة'),
 ('d',21817,'Sibt al-Khayyat, chief Quran teacher of Baghdad in his time, passes away.'+M,'شيخ الإقراء ببغداد في عصره'),
 ('*579',11275,"About this year al-Shatibi completes al-Shatibiyyah in Cairo. He had begun it in al-Andalus.",'أنه ابتدأ أولها بالأندلس إلى قوله: "جعلت أبا جاد" ثم أكملها بالقاهرة'),   # no book gives the year: a man who made hajj in 580 heard it from him (Tarikh al-Islam 14:158)
 ('*d',11275,'Al-Shatibi, author of al-Shatibiyyah, passes away in Cairo.'+M),
 ('d',21307,'Abu al-Yumn al-Kindi, who read the ten readings by the age of ten, passes away.'+M,'أنه قرأ القراءات العشر وهو ابن عشر'),
 ('d',11547,"'Alam al-Din al-Sakhawi, the first to write a commentary on al-Shatibiyyah, passes away."+M,'فهو أول من شرحها'),
 ('700',11768,"People travel to Taqi al-Din al-Sa'igh from every land to read the Quran to him.",'ورحل إليه الخلق من الأقطار'),
 ('769',23433,'Ibn al-Jazari travels to Egypt and reads there by twelve readings.','ثم رحل إلى الديار المصرية في سنة تسع فجمع القراءات للاثني عشر'),
 ('*799',23433,"Ibn al-Jazari writes al-Nashr on the ten readings in Bursa, from Rabi' al-Awwal to Dhu al-Hijjah.",'وابتدأت في تأليفه في أوائل شهر ربيع الأول سنة تسع وتسعين وسبعمائة'),
 ('*d',23433,'Ibn al-Jazari, author of al-Nashr on the ten readings, passes away in Shiraz.'+M),
]}

import re,collections
def tell(D,kinds,arabic):
    """D: what the page holds. arabic(i): the text of everything the books say about a scholar -> {kind: [[year, words, who or city]]}, '' for all scholars"""
    P={p['i']:p for p in D['p']}; C=D['c']; town={c['en'] for k,c in C.items() if not k.startswith('region:')}; years=collections.defaultdict(set); bad=[]; out={}
    for e in D['ev']: years[e['i']].add(e['t'])
    for p in P.values(): years[p['i']]|={int(s[1]) for s in p['s'] if s[3] or p['w']==99999}
    norm=lambda s:re.sub(r'\s+',' ',s).strip()
    for k,L in STORY.items():
        r=[]
        for when,who,say,*ar in L:
            top=when[0]=='*'; when=when.lstrip('*'); who=who if isinstance(who,tuple) else (who,); p=[P.get(i) for i in who]; first=p[0]
            if None in p: bad.append((say,'not on the map')); continue
            if when=='d':
                t=first['d']
                if len({x['d'] for x in p})>1: bad.append((say,'not in one year',[x['d'] for x in p]))
                m=re.search(r'passes away (?:in prison )?in (.+?)\.',say) or re.search(r'pass away in (\w+) in the same',say); at={C[x['dc']]['en'] if x.get('dc') else None for x in p}
                if m and at!={m[1]}: bad.append((say,'the map has',at))
            else: t=int(when)
            if when!='d' and len(who)==1 and not ar and t not in years[who[0]]: bad.append((say,'no such year',sorted(years[who[0]])))
            if when!='d' and ar and not first['on']<=t<=first['d']: bad.append((say,'outside his years'))
            for m in re.findall(r"within (\w+) years",say):
                if max(x['d'] for x in p)-min(x['d'] for x in p)+1!=dict(three=3,four=4)[m] or t<max(x['d'] for x in p): bad.append((say,[x['d'] for x in p]))
            if ar and not any(norm(ar[0]) in norm(arabic(i)) for i in who): bad.append((say,'the Arabic is not in his entry'))
            if k not in first['t']: bad.append((say,'not on this list'))
            if say=='SIX': d=[x['d'] for x in p]; say=f'The authors of the six best-known collections of hadith all passed away within {max(d)-min(d)} years.'
            r.append([t,say,who[0],top])
        out[k]=r
    # numbers, counted from the map itself, so they follow every correction. Only years with sixty scholars or more, a smaller count says nothing about a city
    def here(y,k):
        c=collections.Counter()
        for p in P.values():
            if (not k or k in p['t']) and p['on']<=y<=p['d']:
                s=next((s for s in p['s'] if s[1]<=y<s[2]),None)
                if s and not s[0].startswith('region:'): c[s[0]]+=1
        return c
    up=lambda s:'A'+s[1:] if s.startswith('al-') else s; en=lambda c:C[c]['en']; every=[]
    for o in [*kinds,dict(i='',s='')]:
        k,w=o['i'],o['s']+' ' if o['s'] else ''; mine=[p for p in P.values() if k in p['t']]; a,z=min(p['on'] for p in mine),max(p['d'] for p in mine); H={y:here(y,k) for y in range(a,z+1)}; r=out.setdefault(k,[]) if k else every; lead=None
        for y in range(a+1,z-20):
            c=H[y]; n=sum(c.values()); b=c.most_common(1)[0][0] if c else None
            if n<60 or b==lead: continue
            if lead is None and c[b]>=c.most_common(2)[1][1]*1.12 or lead and c[b]>=c[lead]*1.12 and all(H[u][b]>H[u][lead] for u in range(y,y+16)):   # ahead, and still ahead for the next sixteen years
                r.append([y,up(f"{en(b)} has the most {w}scholars on this map, about {c[b]} of {n}." if lead is None else f"{en(b)} now has the most {w}scholars on this map, ahead of {en(lead)}."),b,True]); lead=b
        if not k: continue
        for m in(50,100):
            y=next((y for y in H if len(H[y])>=m),None)
            if y: L=sorted(H[y],key=lambda c:C[c]['lon']); r.append([y,f"There are now {w}scholars in {m} cities on this map, from {en(L[0])} to {en(L[-1])}.",L[0],m==100])
        y=max(H,key=lambda y:sum(H[y].values())); r.append([y,f"The most {w}scholars at one time on this map: about {sum(H[y].values())}, in {len(H[y])} cities.",H[y].most_common(1)[0][0],True])
        two=lambda y:sum(n for _,n in H[y].most_common(2))/max(1,sum(H[y].values())); low=min((y for y in H if sum(H[y].values())>=60),key=two,default=z)
        y=next((y for y in range(low,z-20) if sum(H[y].values())>=60 and all(two(u)>.5 for u in range(y,y+16))),None)
        if y: L=[c for c,_ in H[y].most_common(2)]; r.append([y,up(f"{en(L[0])} and {en(L[1])} now have more than half of the {w}scholars on this map."),L[0],True])
    seen=set()
    for x in sorted((x for r in out.values() for x in r if x[3] and not (isinstance(x[2],str) and 'has the most' in x[1])),key=lambda x:x[0]):
        if (x[0],x[2]) not in seen: seen.add((x[0],x[2])); every.append(x)
    out['']=every
    for k,r in out.items():   # one caption for each year: a number waits for a free year, so nothing a scholar did is lost
        taken=set(); q=[]
        for x in sorted(r,key=lambda x:(isinstance(x[2],str),x[0])):
            t=x[0]
            while any(abs(t-u)<(3 if isinstance(x[2],str) else 1) for u in taken): t+=1
            taken.add(t); q.append([t,*x[1:3]])
            if t!=x[0] and not isinstance(x[2],str): bad.append((x[1],'two captions in one year'))
        out[k]=sorted(q)
    return out,bad
