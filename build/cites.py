# sentences for homes that a scholar's own entry in Tadhkirat al-Huffaz does not name -> cites.json (read by merge.py)
# Each quote is looked up in the text of its book, cut out of it as it stands, and gets its page from there. The run stops on one it cannot find.
# python cites.py
import json,re,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
# (number, city, book, exact words, English, note). A book is T and the entry's number for Tadhkirat al-Huffaz, or a key of BOOK.
CITES=[
(4,'madinah','T4','قال دخلت المدينة التمس العلم والشرف فرأيت رجلا عليه بردان له ضفيرتان واضعا يده على عاتق عمر فقلت من هذا فقالوا علي بن أبي طالب',"[Qays ibn 'Ubad] said: I entered Madinah seeking knowledge and honour, and saw a man in two cloaks, with two braids, his hand on 'Umar's shoulder. I said, who is this? They said, 'Ali ibn Abi Talib."),
(4,'kufah','T10','قال أبو إسحاق سمعت الأسود يقول لم أر بالكوفة أعلم من علي وأبي موسى',"Abu Ishaq said: I heard al-Aswad say, I saw no one in Kufah with more knowledge than 'Ali and Abu Musa."),
(5,'kufah','shirazi','أن عمر رضي الله عنه كتب إلى أهل الكوفة : أما بعد فإني قد بعثت إليكم عمارا أميرا',"'Umar, may Allah be pleased with him, wrote to the people of Kufah: I have sent you 'Ammar as governor."),
(5,'kufah','T5','إني قد بعثت إليكم عمار بن ياسر أميرا وعبد الله بن مسعود معلما ووزيرا',"I have sent you 'Ammar ibn Yasir as governor, and 'Abd Allah ibn Mas'ud as teacher and minister."),
(6,'madinah','T6','توفي بالمدينة في قول الهيثم بن عدي وغيره سنة تسع عشرة',"He passed away in Madinah, as al-Haytham ibn 'Adi and others say, in the year 19."),
(13,'madinah','shirazi','ومنهم أم المؤمنين عائشة بنت أبي بكر الصديق، رضوان الله عليها: ماتت سنة ثمان ، وقيل سنة سبع وخمسين، بالمدينة',"And among them the Mother of the Believers 'A'ishah bint Abi Bakr al-Siddiq, may Allah be pleased with her. She passed away in Madinah in the year 58, and it is said 57."),
(18,'madinah','shirazi','كان ابن عباس وابن عمر وأبو سعيد الخدري وأبو هريرة وجابر بن عبد الله ورافع بن خديج وسلمة بن الأكوع وأبو واقد الليثي وعبد الله بن بحينة مع أشباه لهم من أصحاب رسول الله صلى الله عليه وسلم يفتون بالمدينة',"Ibn 'Abbas, Ibn 'Umar, Abu Sa'id al-Khudri, Abu Hurayrah, Jabir ibn 'Abd Allah, Rafi' ibn Khadij, Salamah ibn al-Akwa', Abu Waqid al-Laythi, 'Abd Allah ibn Buhaynah and others like them among the Companions of the Messenger of Allah ﷺ used to give fatwa in Madinah."),
(23,'basrah','shirazi','وآخر من مات من الصحابة بالبصرة أنس بن مالك',"The last of the Companions to pass away in Basrah was Anas ibn Malik."),
(34,'madinah','T34','توفى سنة ثمانين بالمدينة رحمه الله تعالى',"He passed away in Madinah in the year 80, may Allah the Exalted have mercy on him."),
(74,'basrah','T177','بادر إلى البصرة لتدرك الحسن وابن سيرين قال فانطلقت فإذا الحسن قد مات وعدت بن سيرين وهو مريض',"[Yahya ibn Abi Kathir told al-Awza'i:] Hurry to Basrah, so that you reach al-Hasan and Ibn Sirin. He said: So I set out, and found that al-Hasan had passed away, and I visited Ibn Sirin while he was ill."),
(97,'region:sham','T157','وقال الزبيدي أقمت بالرصافة مع الزهري عشر سنين',"Al-Zubaydi said: I stayed in al-Rusafah with al-Zuhri for ten years.",'Al-Rusafah is in al-Sham.'),
(124,'madinah','T153','وسعد بن إبراهيم قاضي المدينة',"and Sa'd ibn Ibrahim, qadi of Madinah."),
(273,'baghdad','shirazi','أبو يوسف يعقوب بن إبراهيم : مات ببغداد سنة اثنتين وثمانين ومائة',"Abu Yusuf Ya'qub ibn Ibrahim. He passed away in Baghdad in the year 182."),
(363,'baghdad','T363','مات في أول سنة ثمان ومائتين ببغداد رحمه الله تعالى',"He passed away in Baghdad at the start of the year 208, may Allah the Exalted have mercy on him."),
(393,'basrah','T393','قال لي المأمون من تركت بالبصرة فوصفت له مشايخ منهم سليمان بن حرب',"[Yahya ibn Aktham said:] Al-Ma'mun said to me, whom did you leave in Basrah? So I described some shaykhs to him, among them Sulayman ibn Harb."),
(448,'baghdad','T448','وقال بن سعد مات بالكرخ في المحرم سنة سبع وعشرين ومائتين',"Ibn Sa'd said: He passed away in al-Karkh in al-Muharram of the year 227.",'Al-Karkh is a quarter of Baghdad.'),
(766,'baghdad','T726','والمتقن أبو محمد الهيثم بن خلف بن محمد الدوري ثم البغدادي',"and the precise Abu Muhammad al-Haytham ibn Khalaf ibn Muhammad al-Duri, then al-Baghdadi [of Baghdad]."),
(900,'nishapur','T900','أبو علي الحسين بن محمد بن أحمد بن محمد بن الحسين بن عيسى بن ماسرجس الماسرجسي النيسابوري صاحب المسند الأكبر',"Abu 'Ali al-Husayn ibn Muhammad ibn Ahmad ibn Muhammad ibn al-Husayn ibn 'Isa ibn Masarjis al-Masarjisi al-Naysaburi [of Nishapur], author of the largest Musnad."),
(981,'cordoba','T981','لم نر مثل بن الفرضي بقرطبة في سعة الرواية وحفظ الحديث ومعرفة الرجال',"[Abu Marwan ibn Hayyan said:] In Cordoba we saw no one like Ibn al-Faradi in breadth of narration, memorising hadith and knowledge of the narrators."),
(1080,'cordoba','T1111','ولقي بقرطبة أبا القاسم بن بقى وأبا الحسن بن مغيث وابن مكي والحافظ أبا جعفر البطروجى',"In Cordoba he [Ibn 'Ubayd Allah al-Hajri] met Abu al-Qasim ibn Baqi, Abu al-Hasan ibn Mughith, Ibn Makki and the hafiz Abu Ja'far al-Bitruji."),
(1117,'harran','T1133','وعبد القادر الرهاوي بحران',"[Ibn Nuqtah heard from] 'Abd al-Qadir al-Ruhawi in Harran."),
]
BOOK=dict(shirazi=('source/shafii/shirazi.txt','al-Shirazi',1))   # file, name on the card, volumes
JUNK=re.compile(r'PageV\d+P\d+|~:\w+:|\s*\(¬?\d+\)|\bms\d+\b|\n~~|### [|$]+|\n#|[\[\]]'); MARK=re.compile(r'PageV(\d+)P(\d+)'); TX={}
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
        TX[b]=(t,''.join(keep),ix)
    return TX[b]
def find(b,q):
    t,s,ix=text(b); n=s.count(q); assert n==1 or n and b not in BOOK,(b,q,f'found {n} times')
    p=s.index(q); m=MARK.search(t,ix[p]); assert m,(b,q,'no page mark')   # the mark stands at the end of its page
    v,g=int(m[1]),int(m[2])
    at=f'Tadhkirat al-Huffaz, vol. {v}, p. {g}' if b not in BOOK else f'{BOOK[b][1]} {g}' if BOOK[b][2]==1 else f'{BOOK[b][1]}, vol. {v}, p. {g}'
    return dict(ar=s[p:p+len(q)],at=at)
out={}
for i,c,b,q,en,*note in CITES:
    x=out.setdefault(str(i),{}).setdefault(c,[]); x.append({k:v for k,v in dict(q=[find(b,q)],en=en,note=note[0] if note else '').items() if v})
json.dump(out,open('cites.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=0)
print(sum(len(c) for c in out.values()),'cities for',len(out),'scholars')
