#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_dictionary.py
--------------------
Single source of truth for the KhmerFlow romanized-Khmer -> Khmer script
dictionary. Run this script to regenerate:
  - dictionary.json   (canonical data file, used by app.js via fetch() when
                        served over http/https, and useful for a future API)
  - dictionary.js      (same data, embedded as a JS global, used as an
                        automatic offline fallback when the app is opened
                        directly as a file:// document, where fetch() of
                        local JSON is blocked by the browser's CORS policy)

Each entry:
  khmer     - the correct Khmer script rendering
  roman     - list of accepted romanized spellings / variants (lowercase)
  category  - one of the categories used for dictionary stats in the UI
  gloss     - short English gloss, for internal reference / future tooltip
              features only. KhmerFlow is a SCRIPT CONVERTER, not a
              translator, so gloss is never shown as a translation result.
"""

import json

# ---------------------------------------------------------------------------
# ENTRIES
# Format: (khmer, [roman variants...], category, gloss)
# ---------------------------------------------------------------------------
ENTRIES = []

def add(khmer, romans, category, gloss=""):
    ENTRIES.append({
        "khmer": khmer,
        "roman": [r.lower().strip() for r in romans],
        "category": category,
        "gloss": gloss
    })

# ---------------------- GREETINGS -----------------------------------------
add("សួស្តី", ["sousdey","suosdey","soursdey","sousday","susdey","sok sday"], "greetings", "hello")
add("ជំរាបសួរ", ["chumreap sour","chomreap sour","chumreabsour","johm reap sour"], "greetings", "hello (formal)")
add("ជំរាបលា", ["chumreap lea","chomreap lea","johm reap lear","chumreablea"], "greetings", "goodbye (formal)")
add("លាហើយ", ["lea heuy","leahery","lea hery","lea hoy"], "greetings", "bye")
add("សុខសប្បាយទេ", ["soksabay te","sok sabay te","soksabaite","sokk sabay te"], "greetings", "how are you")
add("សុខសប្បាយ", ["soksabay","sok sabay","suksabay","sokksabay"], "greetings", "fine / well")
add("សុខសប្បាយជាទេ", ["soksabay chea te","sok sabay chea te"], "greetings", "are you doing well")
add("អញ្ជើញ", ["anhchoeun","anh choeun","anhcheun"], "greetings", "please come/welcome")
add("សូមស្វាគមន៍", ["som svakum","sum svakum","som svakomn"], "greetings", "welcome")
add("រាត្រីសួស្តី", ["reatrey sousdey","reatrei sousdey"], "greetings", "good night")
add("អរុណសួស្តី", ["arun sousdey","aroun sousdey"], "greetings", "good morning")
add("ថ្ងៃនេះសុខសប្បាយទេ", ["thngai nis soksabay te"], "greetings", "are you well today")

# ---------------------- POLITENESS / COMMON PHRASES -------------------------
add("អរគុណ", ["arkun","akun","orkun","arkoun","or kun","aw kun","rkun"], "common", "thank you")
add("អរគុណច្រើន", ["arkun jraen","akun charoen","orkun chraen","arkun chran","rkun jrern"], "common", "thank you very much")
add("សុំទោស", ["som tos","somtos","som toh","somtous"], "common", "sorry / excuse me")
add("មិនអីទេ", ["min ei te","min ey te","minoy te","min eite"], "common", "it's ok / no worries")
add("សូម", ["som","sum","saum"], "common", "please")
add("បាទ", ["baat","bat","bart"], "common", "yes (male speaker)")
add("ចាស", ["chaa","chas","jah"], "common", "yes (female speaker)")
add("ទេ", ["te","teh"], "common", "no")
add("ទេទេ", ["te te","tete"], "common", "no no")
add("ឬទេ", ["reu te","rue te"], "common", "or not")
add("បាទ ចាស", ["baat chaa","bat chas","bart jah"], "common", "yes (polite)")
add("អត់ទេ", ["ot te","aot te","otte"], "common", "no / not at all")
add("អត់", ["ot","ort","art"], "common", "no / not")
add("អត់មាន", ["ot mean","aot mean","ot mean"], "common", "don't have")
add("អត់ដឹងទេ", ["ot dg te","aot ding te","ot deng te","ot derng te"], "common", "don't know")
add("ដឹង", ["dg","ding","deng","derng"], "common", "know")
add("ខ្ញុំអត់ដឹងទេ", ["khnhom ot deng te","knhom ot deng te","khnom ot deng te"], "common", "I don't know")
add("មិនអីទេ", ["mean ey te"], "common", "it's fine")
add("អត់អីទេ", ["ot ey te","aot ei te"], "common", "no problem")
add("យល់ព្រម", ["yol prom","yul prom"], "common", "agree")
add("យល់ស្រប", ["yol srop"], "common", "agree / consent")
add("ត្រូវហើយ", ["trov hery","trov heuy","trov hoy"], "common", "correct / right")
add("ខុសហើយ", ["khos hery","khos heuy"], "common", "wrong")
add("មិនអីទេ", ["mun ey te"], "common", "no worries")
add("ល្អ", ["laor","la or","laa","lor"], "common", "good")
add("ល្អណាស់", ["laor nas","la or nas","laa nas"], "common", "very good")
add("អាក្រក់", ["akrok","a krok"], "common", "bad")
add("អស្ចារ្យ", ["oschar","aschar","oscha"], "common", "amazing")
add("ពិតមែន", ["pit men","pitmen"], "common", "really / truly")
add("ពិតជា", ["pit chea","pitchea"], "common", "indeed / really")
add("ប្រហែលជា", ["prohael chea","prohel chea"], "common", "maybe")
add("ប្រហែល", ["prohael","prohel"], "common", "maybe / about")
add("ប្តូរចិត្ត", ["p'dau chet","pdao chet"], "common", "change one's mind")

# ---------------------- PRONOUNS -------------------------------------------
add("អា", ["ah"], "pronouns", "you (very casual/rude among close friends)")
add("ហែង", ["hg"], "pronouns", "you (very casual/rude among close friends)")
add("ខ្ញុំ", ["khnhom","knhom","khnom","knum","knyom","knom"], "pronouns", "I / me")
add("បង", ["bong","bang","borng"], "pronouns", "older sibling / you (informal)")
add("អូន", ["oun","own","aoun"], "pronouns", "younger sibling / you (affectionate)")
add("អ្នក", ["neak","niak","neark"], "pronouns", "you (neutral/formal)")
add("គាត់", ["koat","koath","kot"], "pronouns", "he / she")
add("វា", ["vea","via","vear"], "pronouns", "it / he (informal)")
add("យើង", ["yeung","yerng","yoeng"], "pronouns", "we / us")
add("ពួកគេ", ["puok ke","puokke","pourk ke"], "pronouns", "they")
add("លោក", ["look","loak"], "pronouns", "sir / Mr.")
add("លោកស្រី", ["look srey","loak srey"], "pronouns", "Mrs. / madam")
add("អ្នកនាង", ["neak neang","niak neang"], "pronouns", "Miss / lady")
add("ខ្លួន", ["khluon","khloun"], "pronouns", "oneself")
add("នេះ", ["nis","nih","ni"], "pronouns", "this")
add("នោះ", ["nuh","noh"], "pronouns", "that")
add("ទាំងអស់", ["teang os","teangors"], "pronouns", "all / everyone")

# ---------------------- FAMILY ----------------------------------------------
add("ម៉ែ", ["mai","mae","mer"], "family", "mom")
add("ឳពុក", ["ov puk","aupuk","avpok"], "family", "dad")
add("ប៉ា", ["paa","pa"], "family", "dad (casual)")
add("ម៉ាក់", ["mak","maak"], "family", "mom (casual)")
add("បង្កើត", ["bangkert"], "family", "give birth / parents (lit.)")
add("បងប្រុស", ["bong bros","bongpros"], "family", "older brother")
add("បងស្រី", ["bong srey","bongsrey"], "family", "older sister")
add("ប្អូនប្រុស", ["p'oun bros","poun pros"], "family", "younger brother")
add("ប្អូនស្រី", ["p'oun srey","poun srey"], "family", "younger sister")
add("យាយ", ["yeay","yay"], "family", "grandmother")
add("តា", ["ta"], "family", "grandfather")
add("មីង", ["ming"], "family", "aunt")
add("ពូ", ["pou","poo"], "family", "uncle")
add("កូន", ["kon","koun"], "family", "child")
add("កូនប្រុស", ["kon bros","koun pros"], "family", "son")
add("កូនស្រី", ["kon srey","koun srey"], "family", "daughter")
add("ប្តី", ["pdey","bdey"], "family", "husband")
add("ប្រពន្ធ", ["propon","prapon"], "family", "wife")
add("គ្រួសារ", ["kruosar","krousar"], "family", "family")
add("ក្មួយ", ["kmuoy","kmoy"], "family", "nephew / niece")

# ---------------------- NUMBERS --------------------------------------------
add("សូន្យ", ["soun","sunh","son"], "numbers", "zero")
add("មួយ", ["muoy","mouy"], "numbers", "one")
add("ពីរ", ["pii","pi","pir"], "numbers", "two")
add("បី", ["bei","bey"], "numbers", "three")
add("បួន", ["buon","bourn"], "numbers", "four")
add("ប្រាំ", ["pram"], "numbers", "five")
add("ប្រាំមួយ", ["pram muoy"], "numbers", "six")
add("ប្រាំពីរ", ["pram pii","pram pi"], "numbers", "seven")
add("ប្រាំបី", ["pram bei"], "numbers", "eight")
add("ប្រាំបួន", ["pram buon"], "numbers", "nine")
add("ដប់", ["dop"], "numbers", "ten")
add("ម្ភៃ", ["mphey","mphei"], "numbers", "twenty")
add("សាមសិប", ["samsep","sam sip"], "numbers", "thirty")
add("មួយរយ", ["muoy roy"], "numbers", "one hundred")
add("មួយពាន់", ["muoy poan"], "numbers", "one thousand")
add("មួយម៉ឺន", ["muoy meun"], "numbers", "ten thousand")

# ---------------------- TIME -------------------------------------------------
add("ថ្ងៃនេះ", ["thngai nis","thngainih"], "time", "today")
add("ម្សិលមិញ", ["msoel minh","msil minh"], "time", "yesterday")
add("ថ្ងៃស្អែក", ["thngai saek","thngai saik"], "time", "tomorrow")
add("ព្រឹក", ["prerk","prek"], "time", "morning")
add("ថ្ងៃត្រង់", ["thngai trong"], "time", "noon")
add("ល្ងាច", ["lngeach","lngiac"], "time", "evening")
add("យប់", ["yob","yub"], "time", "night")
add("ម៉ោង", ["maong","moung"], "time", "hour / o'clock")
add("នាទី", ["neatii","neati"], "time", "minute")
add("វិនាទី", ["vineatii"], "time", "second")
add("សប្តាហ៍", ["sabtah","saptah"], "time", "week")
add("ខែ", ["khae","khe"], "time", "month")
add("ឆ្នាំ", ["chhnam"], "time", "year")
add("ឥឡូវនេះ", ["eylov nis","eylov nih"], "time", "now")
add("បន្តិចទៀត", ["bantech tiet","banteic tiet"], "time", "in a moment")
add("ជាមុន", ["chea mun"], "time", "before / earlier")
add("បន្ទាប់ពី", ["bantoab pi"], "time", "after")

# ---------------------- DAYS ---------------------------------------------
add("ថ្ងៃច័ន្ទ", ["thngai chan"], "days", "Monday")
add("ថ្ងៃអង្គារ", ["thngai angkea"], "days", "Tuesday")
add("ថ្ងៃពុធ", ["thngai put"], "days", "Wednesday")
add("ថ្ងៃព្រហស្បតិ៍", ["thngai prohos","thngai prohoas"], "days", "Thursday")
add("ថ្ងៃសុក្រ", ["thngai sok"], "days", "Friday")
add("ថ្ងៃសៅរ៍", ["thngai sav","thngai sao"], "days", "Saturday")
add("ថ្ងៃអាទិត្យ", ["thngai atit"], "days", "Sunday")

# ---------------------- MONTHS ---------------------------------------------
add("មករា", ["makara"], "months", "January")
add("កុម្ភៈ", ["kompheak","kumpheak"], "months", "February")
add("មិនា", ["mina"], "months", "March")
add("មេសា", ["mesa"], "months", "April")
add("ឧសភា", ["osapha","usapha"], "months", "May")
add("មិថុនា", ["mithona"], "months", "June")
add("កក្កដា", ["kakada"], "months", "July")
add("សីហា", ["seiha","seyha"], "months", "August")
add("កញ្ញា", ["kanha"], "months", "September")
add("តុលា", ["tola"], "months", "October")
add("វិច្ឆិកា", ["vichhika"], "months", "November")
add("ធ្នូ", ["thnu"], "months", "December")

# ---------------------- FOOD -----------------------------------------------
add("បាយ", ["bay","baay"], "food", "rice / meal")
add("ម្ហូប", ["mhoub","mhop"], "food", "food / dish")
add("ទឹក", ["teuk","tuk"], "food", "water")
add("ទឹកដោះគោ", ["teuk daoh ko"], "food", "milk")
add("កាហ្វេ", ["kafei","kafe"], "food", "coffee")
add("តែ", ["tae","te"], "food", "tea")
add("ត្រី", ["trey","trei"], "food", "fish")
add("សាច់ជ្រូក", ["sach chrouk"], "food", "pork")
add("សាច់គោ", ["sach ko"], "food", "beef")
add("សាច់មាន់", ["sach moan"], "food", "chicken meat")
add("បន្លែ", ["banlae","bonlae"], "food", "vegetable")
add("ផ្លែឈើ", ["phlae cheu"], "food", "fruit")
add("អំបិល", ["ambel"], "food", "salt")
add("ស្ករ", ["skor"], "food", "sugar")
add("ម្ទេស", ["mtes"], "food", "chili")
add("ខ្ទឹមស", ["khtem sar"], "food", "garlic")
add("ភ្លុក", ["phluk"], "food", "noodle soup topping")
add("គុយទាវ", ["kuy teav","kuyteav"], "food", "noodle soup")
add("បាយសាច់ជ្រូក", ["bay sach chrouk"], "food", "rice with pork")
add("ឃ្លានបាយ", ["khlean bay"], "food", "hungry")
add("ស្រេកទឹក", ["srek teuk"], "food", "thirsty")
add("ឆ្ងាញ់", ["chhngañ","chhngain","chngan"], "food", "delicious")
add("ញ៉ាំ", ["nham","nyam"], "food", "eat")
add("ផឹក", ["phoek","phuk"], "food", "drink")
add("អាហារពេលព្រឹក", ["ahar pel prerk"], "food", "breakfast")
add("អាហារថ្ងៃត្រង់", ["ahar thngai trong"], "food", "lunch")
add("អាហារពេលល្ងាច", ["ahar pel lngeach"], "food", "dinner")

# ---------------------- VERBS -----------------------------------------------
add("ទៅ", ["tov","tow","dov"], "verbs", "go")
add("មក", ["mok","mork"], "verbs", "come")
add("ធ្វើ", ["thveu","thveuu","tver"], "verbs", "do / make")
add("និយាយ", ["niyeay","niyey","niyay"], "verbs", "speak / say")
add("ស្តាប់", ["sdap","stap"], "verbs", "listen")
add("មើល", ["merl","meul","mel"], "verbs", "look / watch")
add("ដឹង", ["deng","ding"], "verbs", "know")
add("យល់", ["yol","yul"], "verbs", "understand")
add("ចង់", ["chong","jong"], "verbs", "want")
add("ត្រូវការ", ["trov ka","trovkar"], "verbs", "need")
add("ស្រលាញ់", ["srolanh","sro lanh","sro laign"], "verbs", "love")
add("ចូលចិត្ត", ["chol chet","cholchit"], "verbs", "like")
add("ស្អប់", ["saop","saorb"], "verbs", "hate")
add("គេង", ["keng","keing"], "verbs", "sleep")
add("ភ្ញាក់", ["phnheak","phnyak"], "verbs", "wake up")
add("ដើរ", ["deu","der"], "verbs", "walk")
add("រត់", ["rot","roat"], "verbs", "run")
add("ធ្វើការ", ["thveu ka","thveukar"], "verbs", "work")
add("សិក្សា", ["sekksa","seksa"], "verbs", "study")
add("រៀន", ["rean","rien"], "verbs", "learn")
add("បង្រៀន", ["bangrean","bang rien"], "verbs", "teach")
add("សរសេរ", ["sorser","sarser"], "verbs", "write")
add("អាន", ["an","aan"], "verbs", "read")
add("លេង", ["leng","leing"], "verbs", "play")
add("ចាំ", ["cham","jam"], "verbs", "wait / remember")
add("ភ្លេច", ["phlech","plech"], "verbs", "forget")
add("ជួយ", ["chuoy","chouy"], "verbs", "help")
add("ជួប", ["chuob","choub"], "verbs", "meet")
add("ឃើញ", ["kheunh","khoeunh"], "verbs", "see")
add("ថតរូប", ["tot roub","tot rup"], "verbs", "take a photo")
add("ទិញ", ["tinh","teanh"], "verbs", "buy")
add("លក់", ["lok","luk"], "verbs", "sell")
add("ដេក", ["dek"], "verbs", "lie down / sleep")
add("ក្រោក", ["kraok","krok"], "verbs", "get up")
add("ចាក់", ["chak"], "verbs", "pour / inject")
add("ចង្អុល", ["changoul"], "verbs", "point")
add("ជិះ", ["chih"], "verbs", "ride")
add("បើកបរ", ["baok bor","baekbor"], "verbs", "drive")
add("ហែលទឹក", ["hael teuk"], "verbs", "swim")
add("ច្រៀង", ["chreang","chriang"], "verbs", "sing")
add("រាំ", ["ream","reaam"], "verbs", "dance")

# ---------------------- ADJECTIVES / FEELINGS --------------------------------
add("ធំ", ["thom","thum"], "adjectives", "big")
add("តូច", ["toch","touch"], "adjectives", "small")
add("វែង", ["veng","vaeng"], "adjectives", "long")
add("ខ្លី", ["khley","khlei"], "adjectives", "short")
add("ថ្លៃ", ["thlai"], "adjectives", "expensive")
add("ថោក", ["thaok","thok"], "adjectives", "cheap")
add("ក្តៅ", ["kdav","kdao"], "adjectives", "hot")
add("ត្រជាក់", ["trocheak","trojeak"], "adjectives", "cold")
add("ស្អាត", ["saat"], "adjectives", "beautiful / clean")
add("អាក្រក់", ["akrak","akrork"], "adjectives", "bad / ugly")
add("ឆាប់", ["chhap"], "adjectives", "fast")
add("យឺត", ["yeut"], "adjectives", "slow")
add("ស្រួល", ["sruol","srourl"], "adjectives", "comfortable / easy")
add("ពិបាក", ["pibak"], "adjectives", "difficult")
add("ងាយ", ["ngiay","ngeay"], "adjectives", "easy")
add("ជិត", ["chit"], "adjectives", "near")
add("ឆ្ងាយ", ["chhngay"], "adjectives", "far")
add("ថ្មី", ["thmei","thmey"], "adjectives", "new")
add("ចាស់", ["chas"], "adjectives", "old")
add("ស", ["sor"], "adjectives", "white")
add("ខ្មៅ", ["khmav","khmao"], "adjectives", "black")
add("ក្រហម", ["krahom"], "adjectives", "red")
add("ខៀវ", ["khiev","khiov"], "adjectives", "blue")
add("បៃតង", ["baiteng","baitong"], "adjectives", "green")
add("លឿង", ["leung","lerng"], "adjectives", "yellow")
add("ក្រៅ", ["kraov","krav"], "adjectives", "outside")
add("ក្នុង", ["knong","knung"], "adjectives", "inside")
add("សប្បាយចិត្ត", ["sabay chet","sabaychit"], "feelings", "happy")
add("ក្រៀមក្រំ", ["kriem krom"], "feelings", "sad")
add("ខឹង", ["kheung","khoeng"], "feelings", "angry")
add("ភ័យ", ["phey","phoy"], "feelings", "afraid")
add("អស់កម្លាំង", ["os komlang"], "feelings", "tired")
add("ធុញ", ["thonh","thuny"], "feelings", "bored")
add("រំភើប", ["romphoeb","rom phoeb"], "feelings", "excited")
add("ខ្វល់ខ្វាយ", ["khval khvay"], "feelings", "worried")
add("ខ្មាស់", ["khmas"], "feelings", "shy / embarrassed")
add("ស្រណោះ", ["sranoh"], "feelings", "miss (someone)")
add("ចង់គេង", ["chong keng"], "feelings", "sleepy")

# ---------------------- QUESTIONS --------------------------------------------
add("អ្វី", ["avei","avey","ei"], "questions", "what")
add("នៅឯណា", ["nov ae na","noveana"], "questions", "where")
add("ពេលណា", ["pel na"], "questions", "when")
add("ម៉េច", ["mech"], "questions", "how")
add("ហេតុអ្វី", ["het avei","het ey"], "questions", "why")
add("នរណា", ["norna"], "questions", "who")
add("ណា", ["na"], "questions", "which")
add("ប៉ុន្មាន", ["ponman","bonman"], "questions", "how many/much")
add("ទេ?", ["te?"], "questions", "question particle (yes/no)")
add("មែនទេ", ["men te"], "questions", "is that right / isn't it")
add("បានទេ", ["ban te"], "questions", "can I / is it ok")
add("អាចទេ", ["ach te"], "questions", "can you / is it possible")

# ---------------------- MESSENGER / INTERNET SLANG ---------------------------
add("ចា៎", ["cha"], "slang", "yeah (casual)")
add("អញ", ["anh"], "slang", "I (very casual/rude among close friends)")
add("ឯង", ["eng"], "slang", "you (very casual)")
add("អាចម៍", ["ah jam"], "slang", "damn / expletive (informal)")
add("ចា៎ស៎", ["chass"], "slang", "yes (casual emphatic)")
add("ហ្អែម", ["haem"], "slang", "cute (slang)")
add("តេស្តៗ", ["test test"], "slang", "testing")
add("ស្រលាញ់អូនណាស់", ["srolanh oun nas"], "slang", "love you so much (to a girl/younger)")
add("k", ["k","kk","okke"], "slang", "ok (chat shorthand)")
add("ចង់ជួប", ["chong chuob"], "slang", "want to meet")
add("555", ["hahaha","haha","555"], "slang", "laughing (5 sounds like 'ha' in Khmer)")
add("ថាមួយម៉ោង", ["tha muoy maong"], "slang", "said in a minute (chat)")
add("អត់ទាន់", ["ot toan","aot toan"], "slang", "not yet")
add("ទាន់ហើយ", ["toan hery","toan heuy"], "slang", "on time / just in time")
add("ឡូយ", ["lo-y","loy","looy"], "slang", "cool / awesome")
add("តេស្ត", ["test"], "slang", "test")
add("ចាំមីនិត", ["cham minit","cham 1 minute"], "slang", "wait a minute")
add("បាទ/ចាស", ["baat chas"], "slang", "yes (mixed politeness)")
add("អូខេ", ["okay","oke","ok"], "slang", "okay")
add("ចា៎ ចា៎", ["cha cha"], "slang", "yeah yeah")

# ---------------------- LOVE -------------------------------------------------
add("សេចក្តីស្រលាញ់", ["sechkdey srolanh"], "love", "love (noun)")
add("ស្រលាញ់បង", ["srolanh bong"], "love", "love you (to older person)")
add("ចង់រៀបការ", ["chong reab ka"], "love", "want to get married")
add("រៀបការ", ["reab ka","riebkar"], "love", "get married")
add("ស្នេហា", ["snea","snaha"], "love", "love / romance")
add("គូស្នេហ៍", ["ku snea"], "love", "lover / couple")
add("ក្រុមគ្រួសារថ្មី", ["krom kruosar thmey"], "love", "new family (newlyweds)")
add("ណាត់ជួប", ["nat chuob"], "love", "go on a date")
add("ស្រលាញ់ណាស់", ["srolanh nas"], "love", "love so much")

# ---------------------- SHOPPING --------------------------------------------
add("ថ្លៃប៉ុន្មាន", ["thlai ponman","thlai bonman"], "shopping", "how much does it cost")
add("ចង់ទិញ", ["chong tinh"], "shopping", "want to buy")
add("បន្ថយថ្លៃបានទេ", ["banthai thlai ban te"], "shopping", "can you lower the price")
add("ថោកជាងនេះបានទេ", ["thaok chieng nis ban te"], "shopping", "can it be cheaper")
add("ហាង", ["hang"], "shopping", "shop / store")
add("ផ្សារ", ["phsar","psar"], "shopping", "market")
add("លុយ", ["luy","loy"], "shopping", "money")
add("រូបិយប័ណ្ណ", ["roubeyapan"], "shopping", "currency")
add("ប្រាក់រៀល", ["prak riel"], "shopping", "riel (currency)")
add("ដុល្លារ", ["dollar","dola"], "shopping", "dollar")
add("បង់ប្រាក់", ["bong prak"], "shopping", "pay")
add("វិក័យប័ត្រ", ["vikeiya bat"], "shopping", "receipt / invoice")

# ---------------------- TRAVEL -----------------------------------------------
add("ព្រលានយន្តហោះ", ["prolean yun hos"], "travel", "airport")
add("ស្ថានីយ៍រថភ្លើង", ["sthany rot phleung"], "travel", "train station")
add("ម៉ូតូ", ["moto"], "travel", "motorbike")
add("តាក់ស៊ី", ["taxi","taksi"], "travel", "taxi")
add("ឡាន", ["lan"], "travel", "car")
add("ផ្លូវ", ["phlov","plov"], "travel", "road")
add("ស្ពាន", ["spean"], "travel", "bridge")
add("សណ្ឋាគារ", ["santhakea"], "travel", "hotel")
add("លិខិតឆ្លងដែន", ["likhet chhlong daen"], "travel", "passport")
add("ទិដ្ឋភាព", ["ditthaphap"], "travel", "visa/scenery")
add("ព្រំដែន", ["promdaen"], "travel", "border")
add("ទេសចរណ៍", ["tesochor"], "travel", "tourism")

# ---------------------- PLACES -----------------------------------------------
add("ផ្ទះ", ["phteah","phtear"], "places", "house")
add("សាលារៀន", ["sala rean"], "places", "school")
add("សាកលវិទ្យាល័យ", ["sakolvityaly"], "places", "university")
add("មន្ទីរពេទ្យ", ["montir pet"], "places", "hospital")
add("វត្ត", ["vott","vot"], "places", "temple / pagoda")
add("ភ្នំពេញ", ["phnom penh","phnompenh"], "places", "Phnom Penh")
add("សៀមរាប", ["siem reap","siemreap"], "places", "Siem Reap")
add("អង្គរវត្ត", ["angkor vott","angkor wat"], "places", "Angkor Wat")
add("ខេត្ត", ["khet"], "places", "province")
add("ទីក្រុង", ["ti krong"], "places", "city")
add("ភូមិ", ["phum"], "places", "village")
add("ការិយាល័យ", ["kareyalay"], "places", "office")
add("ធនាគារ", ["thnakea"], "places", "bank")
add("ស្ថានីយ៍ប៉ូលិស", ["sthany polis"], "places", "police station")
add("បន្ទប់ទឹក", ["bantub teuk"], "places", "bathroom / toilet")

# ---------------------- SCHOOL ------------------------------------------------
add("សាលា", ["sala"], "school", "school")
add("គ្រូ", ["kru"], "school", "teacher")
add("សិស្ស", ["seh","sess"], "school", "student")
add("សៀវភៅ", ["siev phov","sievphov"], "school", "book")
add("ខ្មៅដៃ", ["khmav dai"], "school", "pencil")
add("បិទបញ្ចប់", ["bet banhchob"], "school", "finish / close")
add("ការប្រលង", ["ka pralong"], "school", "exam")
add("ថ្នាក់", ["thnak"], "school", "class / grade")
add("វិញ្ញាសា", ["vinhnhea sa"], "school", "test paper")
add("កំណត់ត្រា", ["komnattra"], "school", "notes / record")
add("បណ្ណាល័យ", ["bannalay"], "school", "library")

# ---------------------- DAILY CONVERSATION -----------------------------------
add("អ្នកឈ្មោះអ្វី", ["neak chhmoh avei","niak chmuh avei"], "daily", "what is your name")
add("ខ្ញុំឈ្មោះ", ["khnhom chhmoh","knhom chhmuah"], "daily", "my name is")
add("អ្នកទៅណា", ["neak tov na"], "daily", "where are you going")
add("ញ៉ាំបាយហើយនៅ", ["nham bay hery nov"], "daily", "have you eaten yet")
add("ញ៉ាំបាយហើយ", ["nham bay hery"], "daily", "already ate")
add("តោះទៅ", ["taoh tov","toh tov"], "daily", "let's go")
add("រង់ចាំមួយភ្លែត", ["rong cham muoy phlaet"], "daily", "wait a moment")
add("អញ្ជើញចូល", ["anhchoeun chol"], "daily", "please come in")
add("សុំទោសមកយឺត", ["som tos mok yeut"], "daily", "sorry for being late")
add("ជូនពរ", ["chun por"], "daily", "wish / bless")
add("សូមជូនពរ", ["som chun por"], "daily", "wishing you well")
add("អបអរសាទរ", ["ab or sa tor"], "daily", "congratulations")
add("សុខភាពល្អ", ["sokhapheap laor"], "daily", "good health")
add("ធ្វើដំណើរឡប្រយ័ត្ន", ["thveu domnaeu robry pratyat"], "daily", "travel safely")

# ---------------------- COMMON EXPRESSIONS ------------------------------------
add("ជាការល្អ", ["chea ka laor"], "expressions", "that's good")
add("គ្មានបញ្ហា", ["kmean panha"], "expressions", "no problem")
add("មានបញ្ហា", ["mean panha"], "expressions", "there's a problem")
add("តោះ", ["taoh","toh"], "expressions", "let's / come on")
add("ចាំមើល", ["cham merl"], "expressions", "wait and see")
add("ថាម៉េច", ["tha mech"], "expressions", "what did you say")
add("អញ្ចឹង", ["anh cheung","anhchoeng"], "expressions", "so / like that")
add("អញ្ចឹងហើយ", ["anh cheung hery"], "expressions", "that's right / exactly")
add("ជាការពិត", ["chea ka pit"], "expressions", "that's true")

add("ខ្ញុំអត់ដឹងទេ", ["knhom ot deng te"], "common", "I don't know (dup safe)")

# ---------------------- ABBREVIATIONS -----------------------------------------
add("ខ្ញុំ", ["khj","kh"], "abbrev", "I (chat shorthand)")
add("សូមអភ័យទោស", ["s.a.t","sat"], "abbrev", "please forgive me (formal apology)")
add("សូមអរគុណ", ["t.q","tq"], "abbrev", "thank you (chat shorthand)")

# ---------------------- MORE NUMBERS -----------------------------------------
add("ដប់មួយ", ["dop muoy"], "numbers", "eleven")
add("ដប់ពីរ", ["dop pii"], "numbers", "twelve")
add("ដប់បី", ["dop bei"], "numbers", "thirteen")
add("ដប់បួន", ["dop buon"], "numbers", "fourteen")
add("ដប់ប្រាំ", ["dop pram"], "numbers", "fifteen")
add("ម្ភៃមួយ", ["mphey muoy"], "numbers", "twenty one")
add("សែសិប", ["saesep"], "numbers", "forty")
add("ហាសិប", ["hasep"], "numbers", "fifty")
add("ហុកសិប", ["hoksep"], "numbers", "sixty")
add("ចិតសិប", ["chetsep"], "numbers", "seventy")
add("ប៉ែតសិប", ["paetsep"], "numbers", "eighty")
add("កៅសិប", ["kaosep"], "numbers", "ninety")
add("ពីររយ", ["pii roy"], "numbers", "two hundred")
add("មួយលាន", ["muoy lean"], "numbers", "one million")
add("ទីមួយ", ["ti muoy"], "numbers", "first")
add("ទីពីរ", ["ti pii"], "numbers", "second (ordinal)")
add("ទីបី", ["ti bei"], "numbers", "third")

# ---------------------- BODY PARTS -------------------------------------------
add("ក្បាល", ["kbal"], "body", "head")
add("មុខ", ["mok","muk"], "body", "face")
add("ភ្នែក", ["phnaek"], "body", "eye")
add("ត្រចៀក", ["trocheak"], "body", "ear")
add("ច្រមុះ", ["chromoh"], "body", "nose")
add("មាត់", ["moat","mot"], "body", "mouth")
add("ដៃ", ["dai"], "body", "hand / arm")
add("ជើង", ["cheung","choeung"], "body", "leg / foot")
add("ពោះ", ["poh"], "body", "stomach")
add("ចង្កេះ", ["changkeh"], "body", "waist")
add("ដើម", ["daem"], "body", "back")
add("សក់", ["sok"], "body", "hair")
add("ធ្មេញ", ["thmenh"], "body", "teeth")
add("ក", ["kor"], "body", "neck")
add("ដួង​ចិត្ត", ["duong chet"], "body", "heart (feelings)")

# ---------------------- WEATHER ------------------------------------------------
add("ភ្លៀង", ["phleang","pliang"], "weather", "rain")
add("ថ្ងៃ", ["thngai"], "weather", "sun / day")
add("ខ្យល់", ["khyol"], "weather", "wind")
add("ព្យុះ", ["phyuh"], "weather", "storm")
add("ដុំពពក", ["dom popok"], "weather", "cloud")
add("ត្រជាក់ណាស់", ["trocheak nas"], "weather", "very cold")
add("ក្តៅណាស់", ["kdav nas"], "weather", "very hot")
add("រដូវវិល", ["rodov vil"], "weather", "rainy season")
add("រដូវប្រាំង", ["rodov prang"], "weather", "dry season")
add("អាកាសធាតុ", ["akas theat"], "weather", "climate / weather")

# ---------------------- CLOTHING ------------------------------------------------
add("សម្លៀកបំពាក់", ["samleak bampeak"], "clothing", "clothes")
add("អាវ", ["av"], "clothing", "shirt")
add("អាវយឺត", ["av yeut"], "clothing", "t-shirt")
add("ខោ", ["khao"], "clothing", "pants")
add("ស្បែកជើង", ["sbaek cheung"], "clothing", "shoes")
add("មួក", ["muok"], "clothing", "hat")
add("ខ្សែក", ["khsaek"], "clothing", "belt")

# ---------------------- ANIMALS -------------------------------------------------
add("ឆ្មា", ["chhma"], "animals", "cat")
add("ឆ្កែ", ["chhkae"], "animals", "dog")
add("មាន់", ["moan"], "animals", "chicken")
add("ជ្រូក", ["chrouk"], "animals", "pig")
add("គោ", ["ko"], "animals", "cow")
add("ត្រី", ["trei"], "animals", "fish (animal)")
add("សត្វ", ["sat"], "animals", "animal")
add("ដំរី", ["domrei"], "animals", "elephant")
add("សេះ", ["seh"], "animals", "horse")
add("សត្វស្វា", ["sat sva"], "animals", "monkey")

# ---------------------- MORE VERBS ------------------------------------------------
add("ចាប់ផ្តើម", ["chab phdaem","chapptaem"], "verbs", "start")
add("បញ្ចប់", ["banhchob"], "verbs", "finish / end")
add("បើក", ["baok"], "verbs", "open")
add("បិទ", ["bet"], "verbs", "close")
add("លះបង់", ["lah bong"], "verbs", "give up / sacrifice")
add("សម្រេចចិត្ត", ["samroch chet"], "verbs", "decide")
add("គិត", ["ket","kit"], "verbs", "think")
add("សួរ", ["suor"], "verbs", "ask")
add("ឆ្លើយ", ["chhloeuy"], "verbs", "answer")
add("ជឿ", ["cheu","chher"], "verbs", "believe")
add("សង្ស័យ", ["songsay"], "verbs", "doubt")
add("ព្យាយាម", ["phyeayeam"], "verbs", "try")
add("ជោគជ័យ", ["chok chey"], "verbs", "succeed")
add("បរាជ័យ", ["boracheay"], "verbs", "fail")
add("ស្វាគមន៍", ["svakumn"], "verbs", "welcome (verb)")
add("ណែនាំ", ["naenam"], "verbs", "introduce / recommend")
add("ចាំបាច់", ["cham bach"], "verbs", "necessary / must")
add("អនុញ្ញាត", ["anonhnhat"], "verbs", "allow / permit")
add("ហាមឃាត់", ["ham khat"], "verbs", "forbid")
add("ថែទាំ", ["thae team"], "verbs", "take care of")
add("ថែរក្សា", ["thae reaksa"], "verbs", "preserve / maintain")
add("សម្អាត", ["samat"], "verbs", "clean")
add("បោក", ["baok pdeak"], "verbs", "wash / deceive")
add("ជួសជុល", ["chuos chol"], "verbs", "repair")
add("កសាង", ["kasang"], "verbs", "build")
add("បំផ្លាញ", ["bomphlanh"], "verbs", "destroy")
add("ចាក់សោ", ["chak so"], "verbs", "lock")
add("រកឃើញ", ["rok kheunh"], "verbs", "find")
add("ស្វែងរក", ["svaeng rok"], "verbs", "search for")
add("ជ្រើសរើស", ["chreus reus"], "verbs", "choose")
add("ចែករំលែក", ["chaek romlaek"], "verbs", "share")
add("ផ្ញើ", ["phnhoeu"], "verbs", "send")
add("ទទួល", ["totuol"], "verbs", "receive")
add("ត្រឡប់", ["tralob"], "verbs", "return")
add("សន្យា", ["sanya"], "verbs", "promise")

# ---------------------- MORE ADJECTIVES ---------------------------------------
add("សំខាន់", ["somkhan"], "adjectives", "important")
add("ពិសេស", ["piseh","pises"], "adjectives", "special")
add("ធម្មតា", ["thommada"], "adjectives", "normal / usual")
add("ចំណាស់", ["chamnas"], "adjectives", "elderly / senior")
add("ក្មេង", ["kmeng"], "adjectives", "young")
add("សុភាព", ["sopheap"], "adjectives", "polite")
add("ឆ្កួត", ["chhkuot"], "adjectives", "crazy")
add("ខ្លាំង", ["khlang"], "adjectives", "strong / intense")
add("ទន់ខ្សោយ", ["ton khsaoy"], "adjectives", "weak")
add("ស្អាតបាត", ["saat bat"], "adjectives", "neat and tidy")
add("កខ្វក់", ["kakhvak"], "adjectives", "dirty")
add("ស្ងប់ស្ងាត់", ["sngob sngat"], "adjectives", "quiet")
add("រំខាន", ["romkhan"], "adjectives", "noisy / disruptive")
add("ប៉ិនប្រសប់", ["pen prosorb"], "adjectives", "skillful")
add("ល្ងង់", ["lngong"], "adjectives", "silly / foolish")
add("ឈ្លាសវៃ", ["chhlas vai"], "adjectives", "clever")
add("សុភាពរាបសារ", ["sopheap reab sa"], "adjectives", "humble")
add("អាត្មានិយម", ["atma niyum"], "adjectives", "selfish")
add("សប្បុរស", ["sabaros"], "adjectives", "kind / generous")
add("ត្រង់", ["trong"], "adjectives", "honest / straight")

# ---------------------- MORE PLACES ------------------------------------------
add("អាកាសយានដ្ឋាន", ["akasyeantathan"], "places", "airport (formal)")
add("ចត្តរស់", ["chattoros"], "places", "roundabout / intersection")
add("សួនច្បារ", ["suon chhbar"], "places", "garden / park")
add("បឹង", ["boeng"], "places", "lake")
add("ទន្លេ", ["tonle"], "places", "river")
add("ភ្នំ", ["phnom"], "places", "mountain")
add("សមុទ្រ", ["samot"], "places", "sea")
add("កោះ", ["koh"], "places", "island")
add("ព្រៃ", ["prey","prei"], "places", "forest")
add("ចាំបល់", ["cham bal"], "places", "checkpoint")
add("ស្ថានទូត", ["sthan tut"], "places", "embassy")
add("រោងភាពយន្ត", ["rong phapyun"], "places", "cinema")
add("ភោជនីយដ្ឋាន", ["phochoniyathan"], "places", "restaurant")
add("កាហ្វេស្តូល", ["kafe stol"], "places", "coffee shop")

# ---------------------- MORE SCHOOL -----------------------------------------
add("សាកលវិទ្យាល័យ", ["universiti"], "school", "university (loanword)")
add("សញ្ញាបត្រ", ["sanhnhabat"], "school", "diploma / certificate")
add("អាហារូបករណ៍", ["aharuborkar"], "school", "scholarship")
add("វិញ្ញាបនបត្រ", ["vinhnheabannabat"], "school", "certificate")
add("លំហាត់", ["lomhat"], "school", "exercise / homework")
add("កិច្ចការផ្ទះ", ["ketka phteah"], "school", "homework")
add("ថ្នាក់ទី", ["thnak ti"], "school", "grade level")
add("បណ្ឌិត", ["banthet"], "school", "doctorate / scholar")
add("សាស្រ្តាចារ្យ", ["sastachar"], "school", "professor")

# ---------------------- MORE ABBREVIATIONS / SLANG ----------------------------
add("អាតេវ", ["atv"], "slang", "casual filler (chat)")
add("អូខេអូខេ", ["okok","ok ok"], "slang", "ok ok")
add("ចា៎បង", ["cha bong"], "slang", "yes, older sibling (casual)")
add("អត់ចេះ", ["ot che","aot ches"], "slang", "don't know how")
add("អត់ចង់", ["ot chong","aot chong"], "slang", "don't want to")
add("ចង់ណាស់", ["chong nas"], "slang", "really want to")
add("ព្រម", ["prom"], "slang", "agree / sure")
add("អត់ព្រម", ["ot prom","aot prom"], "slang", "disagree / won't")
add("ថ្មីៗ", ["thmei thmei"], "slang", "recently / brand new")
add("ដូចគ្នា", ["doch knea"], "slang", "same / same here")
add("ខុសគ្នា", ["khos knea"], "slang", "different")
add("ម៉េចដែរ", ["mech dae"], "slang", "how about it / how's it going")
add("សុខសប្បាយណាស់", ["soksabay nas"], "slang", "doing great")
add("ថតឡូយ", ["tot loy"], "slang", "cool photo (slang)")
add("ជិតដល់ហើយ", ["chit dol hery"], "slang", "almost there")
add("អត់ទាន់ចប់", ["ot toan chob"], "slang", "not finished yet")

# ---------------------- COUNTRIES --------------------------------------------
add("កម្ពុជា", ["kampuchea", "kampuchear", "kampuja"], "country", "Cambodia")
add("ថៃ", ["thai", "prates thai"], "country", "Thailand")
add("វៀតណាម", ["viet nam", "vietnam", "yiet nam"], "country", "Vietnam")
add("ឡាវ", ["lao", "laos"], "country", "Laos")
add("សិង្ហបុរី", ["singkapor", "singapore", "singkapore"], "country", "Singapore")
add("ម៉ាឡេស៊ី", ["maley", "malaysia", "malaysi"], "country", "Malaysia")
add("ឥណ្ឌូណេស៊ី", ["indo", "indonesia"], "country", "Indonesia")
add("ហ្វីលីពីន", ["filipin", "philippines", "philipines"], "country", "Philippines")
add("ចិន", ["chen", "chin", "china"], "country", "China")
add("ជប៉ុន", ["japun", "japon", "japan"], "country", "Japan")
add("កូរ៉េខាងត្បូង", ["kore", "koray", "south korea", "korea"], "country", "South Korea")
add("សហរដ្ឋអាមេរិក", ["amerika", "amerik", "america", "usa", "us"], "country", "United States")
add("កាណាដា", ["kanada", "canada"], "country", "Canada")
add("អង់គ្លេស", ["angkles", "england"], "country", "England")
add("បារាំង", ["barang", "france"], "country", "France")
add("អាល្លឺម៉ង់", ["alemang", "germany"], "country", "Germany")
add("អូស្ត្រាលី", ["ostrali", "australia"], "country", "Australia")

# ---------------------- CURSE / INSULTS ----------------------------
add("អាឆ្កែ", ["ah chkae", "achkae", "a chkea"], "curse", "bastard (lit. dog)")
add("អាចុយម៉្រាយ", ["ah choy mray", "achuoy mray", "achuoymray", "ah joy mray", "ah jmr"], "curse", "motherf***er")
add("អាស្វា", ["ah sva", "asva"], "curse", "monkey (insult)")
add("អាឡប់", ["ah lob", "alob", "ah lop"], "curse", "idiot")
add("ល្ងង់", ["ah lgong", "ah long", "ah lngong"], "curse", "stupid")
add("ឆ្កួត", ["ah chkout", "ah chkuot"], "curse", "crazy")
add("ចង្រៃ", ["jongrai", "changrai", "jongray"], "curse", "damn / cursed")
add("អាក្បត់", ["ah akbot", "ah kbot", "ah k'bot"], "curse", "traitor")
add("អាម៉េច", ["ah amech", "ah a mech", "ah mix", "ah mex"], "curse", "jerk")
add("អាឆ្កួត", ["ah chkout", "ah chkuot"], "curse", "crazy idiot")
add("អាប្រកាច់", ["ah pkach", "ah p'kach"], "curse", "you seizure")
add("អាអាចម៍", ["ah ach"], "curse", "you shit")
add("ចុយម្រាយ", ["jmr", "joy mray"], "curse", "motherfucker")
add("កន្ដួយម៉ែ", ["kdm", "kdoy mea", "kdouy mea"], "curse", "pussy")
add("ក្ដ", ["kdor", "k'dor"], "curse", "dick")
add("ក្ដួយ", ["kduy", "k'duy","kdouy","k'douy"], "curse", "pussy")

# ---------------------------------------------------------------------------
# AUTO-EXPAND VARIANTS
# Romanized Khmer has no single standard spelling system, so the same word is
# commonly typed many different ways. Rather than hand-typing every possible
# spelling, we generate additional plausible variants from each hand-written
# one using common substitution patterns real typists use, then dedupe.
# ---------------------------------------------------------------------------
import re

SUBSTITUTIONS = [
    ("kh", "k"), ("ph", "p"), ("th", "t"), ("ch", "c"),
    ("ou", "u"), ("ei", "ey"), ("ao", "o"), ("aa", "a"),
    ("oo", "u"), ("ee", "i"), ("v", "w"), ("y", "i"),
    ("j", "ch"), ("q", "k"),
]

def expand_variants(word):
    """Generate a set of plausible alternate spellings for a single word."""
    out = set()
    for old, new in SUBSTITUTIONS:
        if old in word:
            out.add(word.replace(old, new))
        if new in word:
            out.add(word.replace(new, old))
    collapsed = re.sub(r'(.)\1+', r'\1', word)
    if collapsed != word:
        out.add(collapsed)
    out.discard(word)
    return out

# Apply expansion to every entry (single word variants only - keep multi-word
# phrases as hand-written to avoid nonsense combinations)
for e in ENTRIES:
    extra = set()
    for r in e["roman"]:
        if " " not in r:
            extra |= expand_variants(r)
    for v in extra:
        if v and v not in e["roman"] and len(v) >= 2:
            e["roman"].append(v)

print(f"Total entries: {len(ENTRIES)}")
total_variants = sum(len(e["roman"]) for e in ENTRIES)
print(f"Total roman variants: {total_variants}")

# ---------------------------------------------------------------------------
# WRITE dictionary.json
# ---------------------------------------------------------------------------
data = {
    "meta": {
        "name": "KhmerFlow Dictionary",
        "version": "1.0.0",
        "description": "Romanized Khmer -> Khmer script conversion dictionary",
        "entryCount": len(ENTRIES),
        "variantCount": total_variants
    },
    "entries": ENTRIES
}

with open("dictionary.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# ---------------------------------------------------------------------------
# WRITE dictionary.js (offline fallback, identical data as a JS global)
# ---------------------------------------------------------------------------
js_content = (
    "// dictionary.js\n"
    "// AUTO-GENERATED offline fallback copy of dictionary.json.\n"
    "// Loaded via a normal <script> tag so KhmerFlow works instantly when the\n"
    "// app is opened directly as a file (file://), where fetch() of local JSON\n"
    "// is blocked by browser CORS rules. When served over http/https, app.js\n"
    "// prefers fetching dictionary.json directly and only uses this as a fallback.\n"
    "// DO NOT EDIT BY HAND - regenerate with build_dictionary.py\n"
    "window.__KHMERFLOW_DICTIONARY__ = " + json.dumps(data, ensure_ascii=False) + ";\n"
)

with open("dictionary.js", "w", encoding="utf-8") as f:
    f.write(js_content)

print("Wrote dictionary.json and dictionary.js")
