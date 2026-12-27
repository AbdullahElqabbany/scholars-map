# sentences for homes that a scholar's own entry in Tadhkirat al-Huffaz does not name -> cites.json (read by merge.py)
# Each quote is looked up in the text of its book, cut out of it as it stands, and gets its page from there. The run stops on one it cannot find.
# python cites.py
import json,re,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
# (number, city, book, exact words, English, note). A city can carry the years its stop must start in: basrah@215-. A book is T and the entry's number for Tadhkirat al-Huffaz, or a key of BOOK.
CITES=[
(1,'madinah','sad','فمكث كذلك بالسنح ستة أشهر ثم نزل إلى المدينة فأقام بها ونظر في أمره',"He stayed like that in al-Sunh for six months, then came down to Madinah, lived there and looked into his affairs.",'Al-Sunh is on the edge of Madinah. The six months are counted from the day he became caliph.'),
(2,'madinah','sad','منزل عمر بن الخطاب بالمدينة خطة من رسول الله - صلى الله عليه وسلم -',"The house of 'Umar ibn al-Khattab in Madinah was a plot from the Messenger of Allah ﷺ."),
(2,'madinah','sad','أن عمر بن الخطاب كان يقول في دعائه: اللهم إني أسألك شهادة في سبيلك ووفاة ببلدة رسولك',"'Umar ibn al-Khattab used to say in his supplication: O Allah, I ask You for martyrdom in Your path, and to pass away in the town of Your Messenger."),
(4,'madinah','T4','قال دخلت المدينة التمس العلم والشرف فرأيت رجلا عليه بردان له ضفيرتان واضعا يده على عاتق عمر فقلت من هذا فقالوا علي بن أبي طالب رضي الله عنه',"[Qays ibn 'Ubad] said: I entered Madinah seeking knowledge and honour, and saw a man in two cloaks, with two braids, his hand on 'Umar's shoulder. I said, who is this? They said, 'Ali ibn Abi Talib, may Allah be pleased with him."),
(4,'kufah','T10','قال أبو إسحاق سمعت الأسود يقول لم أر بالكوفة أعلم من علي وأبي موسى',"Abu Ishaq said: I heard al-Aswad say, I saw no one in Kufah with more knowledge than 'Ali and Abu Musa."),
(5,'kufah','T5','إني قد بعثت إليكم عمار بن ياسر أميرا وعبد الله بن مسعود معلما ووزيرا',"['Umar's letter, read out to them:] I have sent you 'Ammar ibn Yasir as governor, and 'Abd Allah ibn Mas'ud as teacher and minister."),
(5,'madinah','sad','فجعل لعبد الله وعتبة ابني مسعود هذه الخطة عند المسجد',"He [the Messenger of Allah ﷺ] gave 'Abd Allah and 'Utbah, the two sons of Mas'ud, this plot beside the mosque.",'This is the mosque in Madinah.'),
(5,'kufah','sad','فقدم الكوفة ونزلها وابتنى بها دارا إلى جانب المسجد',"He came to Kufah, settled there and built a house beside the mosque."),
(6,'madinah','T6','توفي بالمدينة في قول الهيثم بن عدي وغيره سنة تسع عشرة',"He passed away in Madinah, as al-Haytham ibn 'Adi and others say, in the year 19."),
(8,'madinah','sad','وكان معاذ بن جبل يفتي بالمدينة في حياة رسول الله - صلى الله عليه وسلم - وأبي بكر',"[Ka'b ibn Malik said:] Mu'adh ibn Jabal used to give fatwa in Madinah in the lifetime of the Messenger of Allah ﷺ and of Abu Bakr."),
(8,'madinah','siyar','كان عمر يقول حين خرج معاذ إلى الشام: لقد أخل خروجه بالمدينة وأهلها في الفقه',"When Mu'adh left for al-Sham, 'Umar used to say: His leaving has left a gap in Madinah and its people in fiqh."),
(11,'madinah','sad',('جمع القرآن في زمان النبي - صلى الله عليه وسلم - خمسة من الأنصار: معاذ بن جبل وعبادة بن صامت وأبي بن كعب وأبو أيوب وأبو الدرداء','فدعا عمر أولئك الخمسة'),"Five of the Ansar gathered the Quran in the time of the Prophet ﷺ: Mu'adh ibn Jabal, 'Ubadah ibn Samit, Ubayy ibn Ka'b, Abu Ayyub and Abu al-Darda'. [...] So 'Umar called those five.","The Ansar are the people of Madinah. The passage goes on to say that 'Umar sent three of them to teach in al-Sham, and Abu al-Darda' was one."),
(13,'madinah','shirazi','ومنهم أم المؤمنين عائشة بنت أبي بكر الصديق، رضوان الله عليها: ماتت سنة ثمان ، وقيل سنة سبع وخمسين، بالمدينة',"And among them the Mother of the Believers 'A'ishah bint Abi Bakr al-Siddiq, may Allah be pleased with her. She passed away in Madinah in the year [5]8, and it is said 57."),
(18,'madinah','siyar','لما توفي رسول الله -صلى الله عليه وسلم - قلت لرجل من الأنصار: هلم نسأل أصحاب رسول الله -صلى الله عليه وسلم - فإنهم اليوم كثير',"[Ibn 'Abbas said:] When the Messenger of Allah ﷺ passed away, I said to a man of the Ansar: Come, let us ask the Companions of the Messenger of Allah ﷺ, for today they are many.",'The Ansar are the people of Madinah.'),
(18,'makkah','T90','وقال عبد الله بن عباس يا أهل مكة تجتمعون علي وعندكم عطاء',"'Abd Allah ibn 'Abbas said: O people of Makkah, you gather around me while you have 'Ata' among you."),
(18,'makkah','siyar','لما جاء نعي معاوية إلى المدينة، كان بها الحسين، وابن الحنفية، وابن الزبير، وكان ابن عباس بمكة',"When the news of Mu'awiyah's passing came to Madinah, al-Husayn, Ibn al-Hanafiyyah and Ibn al-Zubayr were there, and Ibn 'Abbas was in Makkah.","Mu'awiyah passed away in 60."),
(19,'madinah','T19','أحد من هاجر هو وأبوه قبل الفتح',"One of those who emigrated, he and his father, before the Conquest [of Makkah].",'The emigration was to Madinah.'),
(23,'basrah','shirazi','وآخر من مات من الصحابة بالبصرة أنس بن مالك',"The last of the Companions to pass away in Basrah was Anas ibn Malik."),
(25,'darayya','siyar','أدلجت من داريا، فكنت أول من دخل مسجدكم',"[Abu Muslim said:] I set out from Darayya in the night, and I was the first to enter your mosque."),
(34,'madinah','T34','توفى سنة ثمانين بالمدينة رحمه الله تعالى',"He passed away in Madinah in the year 80, may Allah the Exalted have mercy on him."),
(64,'basrah','sad','وهو من أهل المدينة. وتحول إلى البصرة فروى عنه أهلها',"He is from the people of Madinah. He moved to Basrah, and its people narrated from him."),
(74,'basrah','T177','بادر إلى البصرة لتدرك الحسن وابن سيرين قال فانطلقت فإذا الحسن قد مات وعدت بن سيرين وهو مريض',"[Yahya ibn Abi Kathir told al-Awza'i:] Hurry to Basrah, so that you reach al-Hasan and Ibn Sirin. He [al-Awza'i] said: So I set out, and found that al-Hasan had passed away, and I visited Ibn Sirin while he was ill."),
(97,'region:sham','T157','وقال الزبيدي أقمت بالرصافة مع الزهري عشر سنين',"Al-Zubaydi said: I stayed in al-Rusafah with al-Zuhri for ten years.",'Al-Rusafah is in al-Sham.'),
(122,'madinah','siyar','أبو شبل المدني، مولى الحرقة',"Abu Shibl al-Madani [of Madinah], mawla of al-Huraqah."),
(122,'madinah','sad','وصحيفة العلاء بالمدينة مشهورة',"[Muhammad ibn 'Umar said:] The written collection of al-'Ala' is well known in Madinah."),
(124,'madinah','T153','وسعد بن إبراهيم قاضي المدينة',"and Sa'd ibn Ibrahim, qadi of Madinah."),
(124,'madinah','T239','سمع أباه قاضى المدينة',"[His son Ibrahim] heard from his father, the qadi of Madinah."),
(126,'madinah','siyar','وقال محمد بن سعد: توفي بالمدينة، سنة تسع وثلاثين ومائة',"Muhammad ibn Sa'd said: He passed away in Madinah in the year 139."),
(127,'basrah','ti','وكان أحد علماء البصرة، وكان يقال له: عوف الصدوق',"He was one of the scholars of Basrah, and he was called 'Awf the truthful."),
(128,'madinah','sad','وكان ثقة كثير الحديث وروى عنه أهل المدينة وأهل العراق',"He was trustworthy, with many hadith, and the people of Madinah and the people of Iraq narrated from him."),
(129,'basrah','siyar','وكان أحد علماء البصرة. قال يحيى القطان: هو عندي ثقة، مأمون',"He was one of the scholars of Basrah. Yahya al-Qattan said: To me he is trustworthy and reliable."),
(137,'kufah','siyar','وقال أحمد العجلي: كوفي، ثقة، ثبت في الحديث، سكن بلد المبارك بأخرة',"Ahmad al-'Ijli said: A Kufan, trustworthy, firm in hadith. Late in life he lived in the town of al-Mubarak.",'Al-Mubarak is near Wasit.'),
(160,'basrah','siyar','حبيب بن الشهيد البصري مولى قريبة',"Habib ibn al-Shahid al-Basri [of Basrah], mawla of Quraybah."),
(169,'basrah','siyar','كهمس بن الحسن التميمي الحنفي البصري',"Kahmas ibn al-Hasan al-Tamimi al-Hanafi al-Basri [of Basrah]."),
(169,'makkah','siyar','وكان -رحمه الله- برا بأمه، فلما ماتت حج، وأقام بمكة حتى مات',"He was devoted to his mother, may Allah have mercy on him. When she passed away he made Hajj, and he stayed in Makkah until he passed away."),
(182,'basrah','siyar','أبو غياث التميمي، ثم العنبري، البصري',"Abu Ghiyath al-Tamimi, then al-'Anbari, al-Basri [of Basrah]."),
(184,'sanaa','siyar','معمر: ثقة، رجل صالح، بصري، سكن صنعاء، وتزوج بها',"[Ahmad al-'Ijli said:] Ma'mar is trustworthy, a righteous man, from Basrah. He lived in San'a' and married there."),
(184,'sanaa','siyar','أقام معمر عندنا عشرين سنة',"[Hisham ibn Yusuf said:] Ma'mar stayed with us for twenty years.","Hisham was the qadi of San'a'."),
(186,'kufah','sad','وتوفي بالكوفة في آخر ذي الحجة سنة ثمان وخمسين ومائة',"He passed away in Kufah at the end of Dhu al-Hijjah in the year 158."),
(273,'baghdad','shirazi','أبو يوسف يعقوب بن إبراهيم : مات ببغداد سنة اثنتين وثمانين ومائة',"Abu Yusuf Ya'qub ibn Ibrahim. He passed away in Baghdad in the year 182."),
(303,'baghdad','siyar','وولي ببغداد المظالم في آخر خلافة هارون، فنزل هو وولده بغداد، واشترى بها دارا، وتوفي بها',"[Ibn Sa'd said:] He was put over the court of grievances in Baghdad at the end of the caliphate of Harun, so he and his children settled in Baghdad. He bought a house there and passed away there.",'Harun passed away in 193, so the map counts from about 190.'),
(305,'basrah','sad','ومات بالبصرة سنة أربع وتسعين ومائة',"He passed away in Basrah in the year 194."),
(321,'baghdad','tb','سكن بغداد وحدث بها عن يونس بن عبيد، وسليمان التيمي، وحميد الطويل',"He lived in Baghdad, and narrated there from Yunus ibn 'Ubayd, Sulayman al-Taymi and Humayd al-Tawil."),
(322,'baghdad','siyar','الملقب: بقراد، نزيل بغداد، كان من علماء الحديث، وله ما ينكر',"Nicknamed Qurad, he settled in Baghdad. He was one of the scholars of hadith, and he has some narrations that were rejected."),
(363,'baghdad','T363','مات في أول سنة ثمان ومائتين ببغداد رحمه الله تعالى',"He passed away in Baghdad at the start of the year 208, may Allah the Exalted have mercy on him."),
(368,'kufah','tb','من أهل الكوفة. نزل بغداد وأملى بها كتبه في معاني القرآن وعلومه',"From the people of Kufah. He settled in Baghdad, and there he dictated his books on the meanings of the Quran and its sciences."),
(368,'baghdad','tb','من أهل الكوفة. نزل بغداد وأملى بها كتبه في معاني القرآن وعلومه',"From the people of Kufah. He settled in Baghdad, and there he dictated his books on the meanings of the Quran and its sciences."),
(373,'baghdad','sad','وكان ينزل بغداد في دار الرقيق. ومات بها في سنة عشر ومائتين في خلافة المأمون',"He lived in Baghdad, in Dar al-Raqiq, and passed away there in the year 210, in the caliphate of al-Ma'mun."),
(388,'basrah','sad','وتوفي أبو حذيفة بالبصرة في جمادى الآخرة سنة عشرين ومائتين',"Abu Hudhayfah passed away in Basrah in Jumada al-Akhirah in the year 220."),
(392,'fustat','siyar','وكان عاقلا، لم أر بمصر أعقل منه، ومن عبد الله بن عبد الحكم',"[Al-'Ijli said:] He was a man of good sense. I saw no one in Misr with more sense than him and 'Abd Allah ibn 'Abd al-Hakam."),
(393,'basrah@-214','T393','قال لي المأمون من تركت بالبصرة فوصفت له مشايخ منهم سليمان بن حرب',"[Yahya ibn Aktham said:] Al-Ma'mun said to me, whom did you leave in Basrah? So I described some shaykhs to him, among them Sulayman ibn Harb."),
(393,'basrah@215-','T726','لو لم يشتغل أبو يعلى بكتب أبي يوسف على بشر بن الوليد لأدرك بالبصرة سليمان بن حرب وأبا الوليد الطيالسي',"[Abu 'Ali al-Hafiz said:] Had Abu Ya'la not been busy with the books of Abu Yusuf under Bishr ibn al-Walid, he would have reached Sulayman ibn Harb and Abu al-Walid al-Tayalisi in Basrah.","Abu Ya'la was born in 210, so this is about Sulayman's last years."),
(402,'marw','siyar','الإمام، الحافظ، محدث مرو، أبو عبد الرحمن، عبد الله بن عثمان بن جبلة',"The imam, the hafiz, the hadith scholar of Marw, Abu 'Abd al-Rahman 'Abd Allah ibn 'Uthman ibn Jabalah."),
(431,'baghdad','siyar','توفي ببغداد، في يوم الأحد، لأربع خلون من جمادى الآخرة، سنة ثلاثين ومائتين',"He passed away in Baghdad on a Sunday, four nights into Jumada al-Akhirah, in the year 230."),
(448,'baghdad','T448','وقال بن سعد مات بالكرخ في المحرم سنة سبع وعشرين ومائتين',"Ibn Sa'd said: He passed away in al-Karkh in al-Muharram of the year 227.",'Al-Karkh is a quarter of Baghdad.'),
(594,'fustat','ti','أبو بكر ابن البرقي، المصري الحافظ',"Abu Bakr ibn al-Barqi al-Misri [of Misr], the hafiz."),
(602,'jurjan','ti','محمد بن عبد الله بن سنجر، أبو عبد الله الجرجاني الحافظ',"Muhammad ibn 'Abd Allah ibn Sanjar, Abu 'Abd Allah al-Jurjani [of Jurjan], the hafiz."),
(604,'baghdad','tb','وكان من أهل البصرة فانتقل عنها وسكن بغداد وحدث بها إلى حين وفاته',"He was from the people of Basrah. He moved away from it, lived in Baghdad, and narrated hadith there until he passed away."),
(624,'baghdad','ti','سمع: يحيى بن عبدك بقزوين، وعباسا الدوري، وحنبل بن إسحاق، ويحيى بن أبي طالب ببغداد',"[Abu al-Hasan al-Qazwini] heard from Yahya ibn 'Abdak in Qazwin, and from 'Abbas al-Duri, Hanbal ibn Ishaq and Yahya ibn Abi Talib in Baghdad."),
(766,'baghdad','siyar','المتقن، الثقة، أبو محمد الدوري، البغدادي',"The precise, the trustworthy, Abu Muhammad al-Duri al-Baghdadi [of Baghdad]."),
(809,'baghdad','siyar','الإمام، الحافظ، الثبت، أبو الحسن الجنديسابوري الفارسي، نزيل بغداد',"The imam, the hafiz, the reliable, Abu al-Hasan al-Jundisaburi al-Farisi, who settled in Baghdad."),
(821,'baghdad','siyar','ومات ابنه العلامة أبو بكر في ليلة الأضحى ببغداد سنة ثمان وعشرين وثلاث مائة',"His son, the great scholar Abu Bakr, passed away in Baghdad on the night of al-Adha in the year 328."),
(856,'qayrawan','ti','وقال المؤرخ أبو العرب محمد بن أحمد بن تميم الحافظ بالقيروان',"The historian Abu al-'Arab Muhammad ibn Ahmad ibn Tamim, the hafiz, said in al-Qayrawan."),
(900,'nishapur@-349','T900','أبو علي الحسين بن محمد بن أحمد بن محمد بن الحسين بن عيسى بن ماسرجس الماسرجسي النيسابوري صاحب المسند الأكبر',"Abu 'Ali al-Husayn ibn Muhammad ibn Ahmad ibn Muhammad ibn al-Husayn ibn 'Isa ibn Masarjis al-Masarjisi al-Naysaburi [of Nishapur], author of the largest Musnad."),
(900,'nishapur@350-','siyar','وقد سمعته يقول: سمعت أبي يقول: سمعت مسلم بن الحجاج يقول: صنفت هذا (المسند) - يعني: صحيحه - من ثلاث مائة ألف حديث مسموعة',"[Al-Hakim said:] I heard him say: I heard my father say: I heard Muslim ibn al-Hajjaj say: I compiled this Musnad (he means his Sahih) from three hundred thousand hadith that I had heard.",'The book does not say where. Al-Hakim was from Nishapur and was born in 321.'),
(907,'baghdad','siyar','عمر بن بشران بن محمد بن بشر بن مهران البغدادي',"'Umar ibn Bushran ibn Muhammad ibn Bishr ibn Mihran al-Baghdadi [of Baghdad]."),
(955,'cordoba','siyar','أبو القاسم ابن الدباغ الأزدي، الأندلسي، القرطبي',"Abu al-Qasim ibn al-Dabbagh al-Azdi al-Andalusi al-Qurtubi [of Cordoba]."),
(955,'cordoba','siyar','وبقرطبة: محمد بن معاوية المرواني، وأحمد بن الشامة',"[He heard] in Cordoba from Muhammad ibn Mu'awiyah al-Marwani and Ahmad ibn al-Shamah."),
(981,'cordoba','T981','لم نر مثل بن الفرضي بقرطبة في سعة الرواية وحفظ الحديث ومعرفة الرجال',"[Abu Marwan ibn Hayyan said:] In Cordoba we saw no one like Ibn al-Faradi in breadth of narration, memorising hadith and knowledge of the narrators."),
(1080,'cordoba','T1111','ولقي بقرطبة أبا القاسم بن بقى وأبا الحسن بن مغيث وابن مكي والحافظ أبا جعفر البطروجى',"In Cordoba he [Ibn 'Ubayd Allah al-Hajri] met Abu al-Qasim ibn Baqi, Abu al-Hasan ibn Mughith, Ibn Makki and the hafiz Abu Ja'far al-Bitruji."),
(1097,'cordoba@-529','siyar','أبو القاسم خلف بن عبد الملك بن مسعود بن موسى بن بشكوال بن يوسف بن داحة الأنصاري، الأندلسي، القرطبي',"Abu al-Qasim Khalaf ibn 'Abd al-Malik ibn Mas'ud ibn Musa ibn Bashkuwal ibn Yusuf ibn Dahah al-Ansari al-Andalusi al-Qurtubi [of Cordoba]."),
(1097,'cordoba@530-','siyar','ودفن بمقبرة قرطبة، بقرب قبر يحيى بن يحيى الليثي الفقيه',"He was buried in the cemetery of Cordoba, near the grave of Yahya ibn Yahya al-Laythi the faqih."),
(1117,'harran','T1133','وعبد القادر الرهاوي بحران',"[Ibn Nuqtah heard from] 'Abd al-Qadir al-Ruhawi in Harran."),
(1117,'mosul@-570','T1117','وبالموصل من أبي الفضل الطوسي ويحيى بن سعدون القرطبي',"[He heard] in Mosul from Abu al-Fadl al-Tusi and Yahya ibn Sa'dun al-Qurtubi."),
(1117,'mosul@571-','ti','وحدث بالموصل مدة. وولي مشيخة دار الحديث المظفرية بالموصل، ثم سكن حران',"He narrated hadith in Mosul for a time. He was put at the head of Dar al-Hadith al-Muzaffariyyah in Mosul, then he lived in Harran."),
(1117,'harran','ti','وولي مشيخة دار الحديث المظفرية بالموصل، ثم سكن حران',"He was put at the head of Dar al-Hadith al-Muzaffariyyah in Mosul, then he lived in Harran."),
(1148,'damascus','siyar','المقدسي، الصالحي، الحنبلي. ولد: سنة خمس وست مائة',"al-Maqdisi al-Salihi al-Hanbali. He was born in the year 605.",'Al-Salihiyyah is a quarter of Damascus.'),
(1148,'baghdad@623-623','ti','ورحل إلى بغداد سنة ثلاث وعشرين، فسمع: الفتح ابن عبد السلام، وعلي بن بوزندار',"He journeyed to Baghdad in the year [6]23, and heard from al-Fath ibn 'Abd al-Salam and 'Ali ibn Burandaz.",'The printed book misspells the name here. His own entry has Burandaz.'),
(1148,'baghdad@626-626','siyar','ثم ارتحل إلى بغداد أيضا سنة ست وعشرين',"Then he journeyed to Baghdad again in the year [6]26."),
]
BOOK=dict(shirazi=('source/shafii/shirazi.txt','al-Shirazi',1),siyar=('source/openiti/siyar.txt',"Siyar A'lam al-Nubala'",25),tb=('source/openiti/baghdad.txt','Tarikh Baghdad',14),ti=('source/openiti/islam.txt','Tarikh al-Islam',15),sad=('source/openiti/ibnsad.txt',"Tabaqat Ibn Sa'd",8))   # file, name on the card, volumes
JUNK=re.compile(r'PageV\w+?P\d+|~:\w+:|\s*[(\[]¬?\d+[)\]]|\bms\d+\b|\n~~|\$\w*\$?|--- \w+|#+ \|+|[#|\[\]*]'); MARK=re.compile(r'PageV(\d+)P(\d+)'); TX={}; MK={}
E={e['i']:e['text'] for e in json.load(open('source/entries.json',encoding='utf8'))}; order=list(E)
def text(b):
    if b not in TX:   # one string without marks and line breaks, and where each letter stood
        t=' '.join(E[i] for i in order[order.index(int(b[1:])):][:12]) if b not in BOOK else  open(BOOK[b][0],encoding='utf8').read().partition('#META#Header#End#')[2]
        skip=bytearray(len(t)); keep=[]; ix=[]; last=' '
        for m in JUNK.finditer(t): skip[m.start():m.end()]=b'\1'*(m.end()-m.start())
        for k,c in enumerate(t):
            if skip[k]: c=' ' if t[k] in '\n#' or c.isspace() else ''
            if not c: continue
            c=' ' if c.isspace() else c
            if c==' ' and last==' ': continue
            keep.append(c); ix.append(k); last=c
        ms=[(m.start(),int(m[1]),int(m[2])) for m in MARK.finditer(t)]
        for k in range(1,len(ms)):   # Tarikh Baghdad has pages marked 0: numbered from the page before when the count fits the page after
            if ms[k][2] or ms[k][1] or not ms[k-1][2]: continue
            j=k
            while j<len(ms) and not ms[j][2]: j+=1
            if j<len(ms) and ms[j][1]==ms[k-1][1] and ms[j][2]-ms[k-1][2]==j-k+1:
                for n in range(k,j): ms[n]=(ms[n][0],ms[k-1][1],ms[k-1][2]+n-k+1)
        TX[b]=(t,''.join(keep),ix); MK[b]=ms
    return TX[b]
def find(b,q):
    t,s,ix=text(b); n=s.count(q); assert n==1 or n and b not in BOOK,(b,q,f'found {n} times')
    p=s.index(q); m=next((x for x in MK[b] if x[0]>=ix[p]),None); assert m and m[2],(b,q,'no page mark')   # the mark stands at the end of its page
    v,g=m[1:]
    if b=='ti':   # here the mark at the end of an entry gives the page it began on, and PageVXX inside it opens each next page
        inner=re.findall(r'PageVXXP(\d+)',t[t.rfind('\n### ',0,ix[p]):ix[p]]); g=int(inner[-1]) if inner else g
    at=f'Tadhkirat al-Huffaz, vol. {v}, p. {g}' if b not in BOOK else f'{BOOK[b][1]} {g}' if BOOK[b][2]==1 else f'{BOOK[b][1]}, vol. {v}, p. {g}'
    return dict(ar=s[p:p+len(q)],at=at)
out={}
for i,c,b,q,en,*note in CITES:
    x=out.setdefault(str(i),{}).setdefault(c,[]); x.append({k:v for k,v in dict(q=[find(b,z) for z in ([q] if isinstance(q,str) else q)],en=en,note=note[0] if note else '').items() if v})
json.dump(out,open('cites.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=0)
print(sum(len(c) for c in out.values()),'cities for',len(out),'scholars')
