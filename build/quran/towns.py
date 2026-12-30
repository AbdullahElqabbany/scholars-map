# towns the reciters lived in that the map did not have: key|Arabic|English|lon,lat   (~: a village whose exact site is not known, set beside the town the book names)
TOWNS='''unayzah|عنيزة|'Unayzah|43.99,26.09
region:sicily|صقلية|Sicily|14.0,37.5
biskra|بسكرة|Biskra|5.73,34.85
bursa|برصة|Bursa|29.06,40.18
jamidah|الجامدة|al-Jamidah|46.20,32.00 ~wasit
ubeda|أبدة|Ubeda|-3.37,38.01
sarifin|صريفين|Sarifin|44.25,33.92 ~ukbara
sarifin-wasit|صريفين|Sarifin|46.05,32.35 ~wasit
quesada|قيجطة|Quesada|-3.07,37.84
baeza|بياسة|Baeza|-3.47,37.99
badajoz|بطليوس|Badajoz|-6.97,38.88
bataih|البطائح|al-Bata'ih|46.90,31.40
wadi-al-safra|وادي الصفراء|Wadi al-Safra'|39.05,23.95
guadix|وادي آش|Guadix|-3.14,37.30
nawjabadh|نوجاباذ|Nawjabadh|64.50,39.82 ~bukhara
nahr-al-malik|نهر الملك|Nahr al-Malik|44.40,33.05 ~baghdad
melilla|مليلة|Melilla|-2.94,35.29
malij|مليج|Malij|30.98,30.60
maryut|مريوط|Maryut|29.75,30.95
lorca|لورقة|Lorca|-1.70,37.67
region:luristan|لرستان|Luristan|48.30,33.40
karbala|كربلاء|Karbala'|44.03,32.62
qayniyah|قينية|Qayniyah|36.28,33.50 ~damascus
qabis|قابس|Qabis|10.10,33.88
anah|عانة|'Anah|41.98,34.37
shiniz|شينيز|Shiniz|50.35,29.95
sharmaqan|شرمقان|Sharmaqan|58.05,38.05 ~nasa
susanjird|سوسنجرد|Susanjird|44.50,33.45 ~baghdad
suhayl|سهيل|Suhayl|-4.62,36.54
safaqis|سفاقس|Safaqis|10.76,34.74
ranbuyah|رنبويه|Ranbuyah|51.40,35.50 ~rayy
rihab|رحاب|Rihab|36.09,32.32
jiruft|جيرفت|Jiruft|57.74,28.67
tawzar|توزر|Tawzar|8.13,33.92
tawwaz|توز|Tawwaz|51.25,29.40
baysan|بيسان|Baysan|35.50,32.50
barqah|برقة|Barqah|20.90,32.50
batirqan|باطرقان|Batirqan|51.75,32.72 ~isfahan
muhawwal|المحول|al-Muhawwal|44.28,33.32 ~baghdad
awana|أوانا|Awana|44.20,33.89 ~ukbara
ihnas|أهناس|Ihnas|30.93,29.08
arsuf|أرسوف|Arsuf|34.81,32.19
murbaytar|مربيطر|Murbaytar|-0.27,39.68
famiyah|فامية|Famiyah|36.22,33.42 ~damascus
region:upper-egypt|الصعيد|Upper Egypt|32.30,26.20'''
TOWNS={a:(b,c,tuple(float(x) for x in d.split()[0].split(','))) for a,b,c,d in (l.split('|') for l in TOWNS.split('\n'))}
# the same town as the map already writes it
SAME={'القدس':'jerusalem','الصالحية':'damascus','الإسكندرية':'alexandria','جنجة':'janzah','فيروزآباذ':'firuzabad','شقر':'jazirat-shuqr','شغب':'bada','أذفو':'adfu','قلعة جعبر':'jabar','المعرة':'maarrah','أطرابلس المغرب':'tripoli-maghrib',
 'قنطرة بردان':'baghdad','باب الطاق':'baghdad','قاسيون':'damascus','الثغر':'alexandria','كربلا':'karbala','حلوان':'hulwan','كش':'kish','المهجم':'mahjam','صقلية':'region:sicily','لرستان':'region:luristan','الصعيد':'region:upper-egypt','الصعيد الأعلى':'region:upper-egypt'}
# not placed: the place is not known to us, or the entry names only a wide land
SKIP={'بلد العناب','مطخشارش','الشارشوك','الجرش','المشرق','الجبال'}
