# -*- coding: utf-8 -*-



"""



Vedic Numerology Calculation & Prediction Engine



Implements authentic mathematical formulas, Dasha cycles (MD, AD, PD),



Natal Grid generation, Yogas detection, Positive/Negative vibrations,



and domain-specific predictions (Finance, Property, Vehicle, Education, Travel, Litigation, Health).



"""







from datetime import date, datetime, timedelta



from typing import Dict, List, Any, Tuple, Optional



from vedic_translations import (



    UI_TEXT, PLANET_INFO, NUMBER_QUALITIES, NUMBER_PRECAUTIONS,



    VIBRATION_DETAILS, AUSPICIOUS_YOGAS_DEFINITIONS, INAUSPICIOUS_YOGAS_DEFINITIONS, YOGA_DEFINITIONS, PROFESSIONS_INFO,



    NUMBER_REMEDIES, GENERAL_REMEDIES, CONSULTANT_INFO



)







# Chaldean / Cheiro Letter Vibration Values for Name Numerology



CHALDEAN_MAP = {



    'A': 1, 'I': 1, 'J': 1, 'Q': 1, 'Y': 1,



    'B': 2, 'K': 2, 'R': 2,



    'C': 3, 'G': 3, 'L': 3, 'S': 3,



    'D': 4, 'M': 4, 'T': 4,



    'E': 5, 'H': 5, 'N': 5, 'X': 5,



    'U': 6, 'V': 6, 'W': 6,



    'O': 7, 'Z': 7,



    'F': 8, 'P': 8



}







def calculate_name_number(name: str) -> int:



    """Calculates Name Number (Namank) using classical Chaldean reduction."""



    cleaned = "".join(c.upper() for c in name if c.isalpha())



    if not cleaned:



        return 1



    total = sum(CHALDEAN_MAP.get(c, 0) for c in cleaned)



    return reduce_to_single_digit(total)







def evaluate_name_harmony(namank: int, bn: int, dn: int, lang: str) -> Dict[str, str]:



    """Evaluates whether the client's current name spelling vibrates in harmony with BN and DN."""



    p_info = PLANET_INFO[bn]["en"]



    friendly = [int(x.strip()) for x in p_info["friendly_nums"].split(",")]



    enemy = [int(x.strip()) for x in p_info["enemy_nums"].split(",")]



    



    if namank in friendly or namank == dn:



        status = "harmonious"



        text = {



            "en": f"Name Number {namank} is highly harmonious with Root Number {bn} and Destiny Number {dn}. Attracts luck and natural goodwill.",



            "hi": f"नामांक {namank} आपके मूलांक {bn} व भाग्यांक {dn} के साथ पूर्ण सामंजस्य में है। यह नाम सौभाग्य और प्रतिष्ठा को आकर्षित करता है।",



            "gu": f"નામાંક {namank} આપના મૂળાંક {bn} અને ભાગ્યાંક {dn} સાથે ઉત્તમ સુમેળમાં છે. આ નામ કુદરતી પ્રગતિ અને ભાગ્યોદય લાવે છે.",

            "kn": f"ಹೆಸರು ಸಂಖ್ಯೆ {namank} ರೂಟ್ ಸಂಖ್ಯೆ {bn} ಮತ್ತು ಡೆಸ್ಟಿನಿ ಸಂಖ್ಯೆ {dn} ನೊಂದಿಗೆ ಹೆಚ್ಚು ಸಾಮರಸ್ಯವನ್ನು ಹೊಂದಿದೆ. ಅದೃಷ್ಟ ಮತ್ತು ನೈಸರ್ಗಿಕ ಸದ್ಭಾವನೆಯನ್ನು ಆಕರ್ಷಿಸುತ್ತದೆ.",
            "mr": f"नाव क्रमांक {namank} हे रूट क्रमांक {bn} आणि डेस्टिनी क्रमांक {dn} सह अत्यंत सुसंवादी आहे. नशीब आणि नैसर्गिक सद्भावना आकर्षित करते."



        }



    elif namank in enemy:



        status = "conflict"



        text = {



            "en": f"Name Number {namank} presents mild friction with Root Number {bn}. Harmonizing name spelling to a friendly vibration (such as 1, 5, or 6) is recommended.",



            "hi": f"नामांक {namank} आपके मूलांक {bn} के साथ थोड़ा विरोधाभासी है। नाम की स्पेलिंग में आंशिक सुधार (1, 5 या 6 पर) करने की सलाह दी जाती है।",



            "gu": f"નામાંક {namank} આપના મૂળાંક {bn} સાથે સામાન્ય ઘર્ષણ દર્શાવે છે. નામના સ્પેલિંગમાં સામાન્ય ફેરફાર કરી શુભ અંક પર સેટ કરવાની સલાહ છે.",

            "kn": f"ಹೆಸರು ಸಂಖ್ಯೆ {namank} ರೂಟ್ ಸಂಖ್ಯೆ {bn} ನೊಂದಿಗೆ ಸೌಮ್ಯ ಘರ್ಷಣೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ. ಹೆಸರಿನ ಕಾಗುಣಿತವನ್ನು ಸ್ನೇಹಿ ಕಂಪನಕ್ಕೆ ಸಮನ್ವಯಗೊಳಿಸುವುದು (ಉದಾಹರಣೆಗೆ 1, 5, ಅಥವಾ 6) ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.",
            "mr": f"नाव क्रमांक {namank} रूट क्रमांक {bn} सह सौम्य घर्षण सादर करतो. नावाच्या स्पेलिंगला अनुकूल कंपन (जसे की 1, 5, किंवा 6) मध्ये सुसंवाद साधण्याची शिफारस केली जाते."



        }



    else:



        status = "neutral"



        text = {



            "en": f"Name Number {namank} maintains a steady, neutral vibration with your planetary chart. Stable and supportive.",



            "hi": f"नामांक {namank} आपके ग्रहीय चक्र के साथ स्थिर व तटस्थ स्पंदन बनाए रखता है। यह संतुलित प्रगति प्रदान करता है।",



            "gu": f"નામાંક {namank} આપના ગ્રહીય ચક્ર સાથે સંતુલિત અને તટસ્થ સ્પંદન જાળવે છે. સ્થિર પરિણામો આપે છે.",

            "kn": f"ಹೆಸರು ಸಂಖ್ಯೆ {namank} ನಿಮ್ಮ ಗ್ರಹಗಳ ಚಾರ್ಟ್‌ನೊಂದಿಗೆ ಸ್ಥಿರವಾದ, ತಟಸ್ಥ ಕಂಪನವನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. ಸ್ಥಿರ ಮತ್ತು ಬೆಂಬಲ.",
            "mr": f"नाव क्रमांक {namank} तुमच्या ग्रह चार्टसह स्थिर, तटस्थ कंपन राखतो. स्थिर आणि आश्वासक."



        }



        



    return {



        "status": status,



        "text": text.get(lang, text["en"])



    }







def reduce_to_single_digit(n: int) -> int:



    """Reduces any positive integer to a single digit 1-9 by summing digits."""



    while n > 9:



        n = sum(int(d) for d in str(n))



    return n







def calculate_basic_number(day: int) -> int:



    """Basic Number (Moolank / Root Number): sum of digits of the birth day."""



    return reduce_to_single_digit(day)







def calculate_destiny_number(day: int, month: int, year: int) -> int:



    """Destiny Number (Bhagyank / Life Path): sum of all digits of DD + MM + YYYY."""



    total = sum(int(d) for d in f"{day:02d}{month:02d}{year:04d}")



    return reduce_to_single_digit(total)







def get_day_number(weekday_idx: int) -> int:



    """



    Vedic weekday code for Antardasha:



    Monday=0 -> Mon=2



    Tuesday=1 -> Tue=9



    Wednesday=2 -> Wed=5



    Thursday=3 -> Thu=3



    Friday=4 -> Fri=6



    Saturday=5 -> Sat=8



    Sunday=6 -> Sun=1



    """



    mapping = {



        0: 2,  # Monday



        1: 9,  # Tuesday



        2: 5,  # Wednesday



        3: 3,  # Thursday



        4: 6,  # Friday



        5: 8,  # Saturday



        6: 1   # Sunday



    }



    return mapping.get(weekday_idx, 1)







def calculate_vedic_grid(day: int, month: int, year: int) -> Dict[str, Any]:



    """



    Computes the 3x3 Vedic Birth Grid (Natal Grid).



    Standard Vedic placement rules from Course Level 1 & 2:



    1. Day: If single digit (1-9) or 10,20,30 -> count single digit (1-9).



            If compound (11-29 except 20, or 31) -> count both digits.



    2. Month: 1-9 count once; 10 count '1'; 11 count '1','1'; 12 count '1','2'.



    3. Year: Century excluded! Only last two digits counted (e.g. 1982 -> 8, 2).



    4. Basic Number: If compound day, BN is added to grid.



    5. Destiny Number: ALWAYS added to grid.



    """



    digits: List[int] = []



    



    # 1. Day of birth



    if day in [10, 20, 30]:



        digits.append(day // 10)



    elif day < 10:



        digits.append(day)



    else:



        # Compound day: enter both digits



        digits.extend([int(d) for d in str(day)])



        



    # 2. Month of birth



    for d in str(month):



        val = int(d)



        if val > 0:



            digits.append(val)



            



    # 3. Year of birth (Exclude century: take last 2 digits)



    yr_str = f"{year:04d}"[-2:]



    for d in yr_str:



        val = int(d)



        if val > 0:



            digits.append(val)



            



    # 4. Basic Number (if compound day, add BN to grid)



    bn = calculate_basic_number(day)



    if day not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30]:



        digits.append(bn)



        



    # 5. Destiny Number (always added)



    dn = calculate_destiny_number(day, month, year)



    digits.append(dn)



    



    # Count occurrences of 1 through 9



    counts = {i: digits.count(i) for i in range(1, 10)}



    



    # Vedic 3x3 Grid Layout:



    # [ 3 ] [ 1 ] [ 9 ]



    # [ 6 ] [ 7 ] [ 5 ]



    # [ 2 ] [ 8 ] [ 4 ]



    grid_cells = [



        {"num": 3, "count": counts[3], "str": "3" * counts[3] if counts[3] > 0 else "-"},



        {"num": 1, "count": counts[1], "str": "1" * counts[1] if counts[1] > 0 else "-"},



        {"num": 9, "count": counts[9], "str": "9" * counts[9] if counts[9] > 0 else "-"},



        {"num": 6, "count": counts[6], "str": "6" * counts[6] if counts[6] > 0 else "-"},



        {"num": 7, "count": counts[7], "str": "7" * counts[7] if counts[7] > 0 else "-"},



        {"num": 5, "count": counts[5], "str": "5" * counts[5] if counts[5] > 0 else "-"},



        {"num": 2, "count": counts[2], "str": "2" * counts[2] if counts[2] > 0 else "-"},



        {"num": 8, "count": counts[8], "str": "8" * counts[8] if counts[8] > 0 else "-"},



        {"num": 4, "count": counts[4], "str": "4" * counts[4] if counts[4] > 0 else "-"},



    ]



    



    return {



        "digits": digits,



        "counts": counts,



        "cells": grid_cells,



        "bn": bn,



        "dn": dn



    }







def evaluate_vibrations(counts: Dict[int, int], dn: int) -> Dict[int, str]:



    """



    Evaluates Positive (+) or Negative (-) vibration for each number 1-9.



    Rules from Advanced Vedic Numerology Level 2:



    - 1: Single 1 or multiple 1 with DN1 = +1; multiple 1 without DN1 = -1.



    - 2: Single 2 = +2; 22 = -2; 222+ = extreme -2.



    - 3: Single 3 = +3; multiple 3 = -3.



    - 4: Even 4s (44, 4444) = +4; odd 4s (4, 444) = -4.



    - 5: Single 5 = +5; multiple 5 = -5.



    - 6: Single 6 or multiple with DN6 = +6; multiple without DN6 = -6.



    - 7: Single 7 = +7; multiple 7 = -7.



    - 8: Even 8s (88, 8888) = +8; odd 8s (8, 888) = -8.



    - 9: Single 9 = +9; multiple 9 = -9.



    """



    vibrations = {}



    for num in range(1, 10):



        c = counts.get(num, 0)



        if c == 0:



            vibrations[num] = "absent"



            continue



            



        if num == 1:



            if c == 1 or dn == 1:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 2:



            if c == 1:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 3:



            if c == 1:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 4:



            if c % 2 == 0:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 5:



            if c == 1:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 6:



            if c == 1 or dn == 6:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 7:



            if c == 1:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 8:



            if c % 2 == 0:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



        elif num == 9:



            if c == 1:



                vibrations[num] = "+"



            else:



                vibrations[num] = "-"



                



    return vibrations







def build_vibrations_analysis(



    natal_counts: Dict[int, int],



    dasha_counts: Dict[int, int],



    dn: int,



    lang: str = "en"



) -> Dict[str, Any]:



    """



    Computes both Active Dasha Period Vibrations and Lifetime Natal Baseline Vibrations,



    detecting any dynamic karmic shifts (e.g. 8 turning from - to + via 88, 9 turning from + to - via 99,



    or 7 newly activated via Dasha).



    """



    natal_vib = evaluate_vibrations(natal_counts, dn)



    period_vib = evaluate_vibrations(dasha_counts, dn)



    



    active_period_list = []



    has_shifts = False



    shifts_count = 0



    



    # 1. Build Active Dasha Period List



    for num in range(1, 10):



        dc = dasha_counts.get(num, 0)



        if dc == 0:



            continue



            



        nc = natal_counts.get(num, 0)



        pt = period_vib.get(num, "+")



        nt = natal_vib.get(num, "absent")



        



        # Determine shift status



        if nt == "absent":



            shift_status = "newly_activated"



            shift_badge = UI_TEXT[lang]["shift_newly_activated"]



            has_shifts = True



            shifts_count += 1



        elif nt == "-" and pt == "+":



            shift_status = "neg_to_pos"



            shift_badge = UI_TEXT[lang]["shift_neg_to_pos"]



            has_shifts = True



            shifts_count += 1



        elif nt == "+" and pt == "-":



            shift_status = "pos_to_neg"



            shift_badge = UI_TEXT[lang]["shift_pos_to_neg"]



            has_shifts = True



            shifts_count += 1



        else:



            shift_status = "stable"



            shift_badge = UI_TEXT[lang]["shift_stable"]



            



        # Specific explanatory reasons for common shifts



        shift_reason = ""



        if num == 8 and shift_status == "neg_to_pos":



            shift_reason = {



                "en": "Inborn single 8 is challenging (-8), causing struggles and delays. However, the active Dasha introduces an additional 8, forming an Even 8 (88). Classical Vedic texts confirm that double 8 diminishes negativity, eliminates depression, and strongly triggers massive financial breakthroughs and sharp intuition for this active period.",



                "hi": "जन्म चक्र में एकल 8 कठिन (-8) फलदायी होता है, किंतु वर्तमान दशा प्रभाव से यह सम संख्या (88) बन गया है। वैदिक अंकशास्त्र के अनुसार 88 बनने से शनि का अवसाद व विष समाप्त होता है; यह अवधि विपुल धन लाभ, अचल संपत्ति और अटूट कर्मठता प्रदान करने वाली शुभ (+) बन गई है।",



                "gu": "જન્મ કુંડળીમાં એકલ 8 પડકારરૂપ (-8) હોય છે, પરંતુ વર્તમાન દશાના પ્રભાવથી બેવડો 8 (88) બન્યો છે. વૈદિક નિયમ મુજબ 88 બનવાથી શનિનો વિષાદ શાંત થાય છે; આ સમયગાળો અઢળક આર્થિક પ્રગતિ અને સ્થાવર મિલકત અપાવનારો શુભ (+) બન્યો છે.",

                "kn": 'ಜನ್ಮಜಾತ ಏಕ 8 ಸವಾಲಾಗಿದೆ (-8), ಹೋರಾಟಗಳು ಮತ್ತು ವಿಳಂಬಗಳನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ. ಆದಾಗ್ಯೂ, ಸಕ್ರಿಯ ದಶಾ ಹೆಚ್ಚುವರಿ 8 ಅನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ, ಇದು ಸಮ 8 (88) ಅನ್ನು ರೂಪಿಸುತ್ತದೆ. ಡಬಲ್ 8 ಋಣಾತ್ಮಕತೆಯನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ, ಖಿನ್ನತೆಯನ್ನು ನಿವಾರಿಸುತ್ತದೆ ಮತ್ತು ಈ ಸಕ್ರಿಯ ಅವಧಿಗೆ ಬೃಹತ್ ಆರ್ಥಿಕ ಪ್ರಗತಿಗಳು ಮತ್ತು ತೀಕ್ಷ್ಣವಾದ ಅಂತಃಪ್ರಜ್ಞೆಯನ್ನು ಬಲವಾಗಿ ಪ್ರಚೋದಿಸುತ್ತದೆ ಎಂದು ಶಾಸ್ತ್ರೀಯ ವೈದಿಕ ಪಠ್ಯಗಳು ದೃಢಪಡಿಸುತ್ತವೆ.',
                "mr": 'जन्मजात एकल 8 आव्हानात्मक (-8) आहे, ज्यामुळे संघर्ष आणि विलंब होतो. तथापि, सक्रिय दशा अतिरिक्त 8 सादर करते, सम 8 (88) बनवते. शास्त्रीय वैदिक ग्रंथ पुष्टी करतात की दुहेरी 8 नकारात्मकता कमी करते, नैराश्य दूर करते आणि या सक्रिय कालावधीसाठी मोठ्या आर्थिक प्रगती आणि तीक्ष्ण अंतर्ज्ञान मजबूत करते.'



            }.get(lang, "")



        elif num == 9 and shift_status == "pos_to_neg":



            shift_reason = {



                "en": "Inborn single 9 is positive (+9). In this active Dasha period, the infusion of another 9 creates Multiple 9s (99). The excessive Martian heat overpowers patience, turning this frequency challenging (-9); native must avoid volcanic temper outbursts, drive cautiously, and maintain disciplined communication during this period.",



                "hi": "जन्म चक्र में एकल 9 सकारात्मक (+9) होता है। वर्तमान दशा प्रभाव से दोहरे 9 (99) की सक्रियता से मंगल की उग्र अग्नि अत्यधिक तीव्र हो गई है, जिससे यह अवधि कठिन (-) हो गई है। जातक को इस वर्ष क्रोध पर नियंत्रण, शांत वाणी और रक्तचाप की सतर्कता रखनी चाहिए।",



                "gu": "જન્મ કુંડળીમાં એકલ 9 સકારાત્મક (+9) હોય છે. વર્તમાન દશાના પ્રભાવથી બેવડો 9 (99) બનવાથી મંગળની અગ્નિ અતિશય વધી ગઈ છે, જેથી આ સમયગાળો પડકારરૂપ (-) બન્યો છે. ક્રોધ પર સંયમ રાખવો અને શાંત વાણી રાખવી હિતાવહ છે.",

                "kn": 'ಜನ್ಮಜಾತ ಏಕ 9 ಧನಾತ್ಮಕವಾಗಿದೆ (+9). ಈ ಸಕ್ರಿಯ ದಶಾ ಅವಧಿಯಲ್ಲಿ, ಮತ್ತೊಂದು 9 ರ ದ್ರಾವಣವು ಬಹು 9ಗಳನ್ನು (99) ರಚಿಸುತ್ತದೆ. ಅತಿಯಾದ ಮಂಗಳದ ಶಾಖವು ತಾಳ್ಮೆಯನ್ನು ಮೀರಿಸುತ್ತದೆ, ಈ ಆವರ್ತನವನ್ನು ಸವಾಲಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ (-9); ಸ್ಥಳೀಯರು ಜ್ವಾಲಾಮುಖಿ ಉದ್ವೇಗವನ್ನು ತಪ್ಪಿಸಬೇಕು, ಎಚ್ಚರಿಕೆಯಿಂದ ಚಾಲನೆ ಮಾಡಬೇಕು ಮತ್ತು ಈ ಅವಧಿಯಲ್ಲಿ ಶಿಸ್ತುಬದ್ಧ ಸಂವಹನವನ್ನು ನಿರ್ವಹಿಸಬೇಕು.',
                "mr": 'जन्मजात एकल 9 सकारात्मक (+9) आहे. या सक्रिय दशा कालावधीत, आणखी 9 चे ओतणे एकाधिक 9 (99) तयार करते. मंगळावरील अत्याधिक उष्णता सहनशीलतेवर मात करते, ही वारंवारता आव्हानात्मक बनते (-9); या कालावधीत स्थानिकांनी ज्वालामुखीचा प्रकोप टाळला पाहिजे, सावधपणे वाहन चालवावे आणि शिस्तबद्ध संप्रेषण राखले पाहिजे.'



            }.get(lang, "")



        elif num == 4 and shift_status == "neg_to_pos":



            shift_reason = {



                "en": "Natal odd 4 is volatile (-4). Under this active Dasha, an even number of 4s (44) is established. Classical texts state that double 4 diminishes Bandhan and legal hurdles, enables swift health recovery, and unlocks breakthrough technical innovations.",



                "hi": "जन्म चक्र में एकल 4 अशांत (-4) होता है। वर्तमान दशा में सम संख्या 4 (44) बनने से बंधन, मुकदमेबाजी व कानूनी बाधाएं शिथिल होती हैं तथा स्वास्थ्य लाभ व क्रांतिकारी बौद्धिक नवाचार का मार्ग खुलता है।",



                "gu": "જન્મ કુંડળીમાં એકલ 4 અશાંત (-4) હોય છે. દશાથી બેવડો 4 (44) બનવાથી બંધન કે કાનૂની અડચણો હળવી બને છે અને ઝડપી મુક્તિ તથા ટેકનિકલ સફળતાનો માર્ગ ખુલે છે.",

                "kn": 'ನಟಾಲ್ ಬೆಸ 4 ಬಾಷ್ಪಶೀಲವಾಗಿದೆ (-4). ಈ ಸಕ್ರಿಯ ದಶಾ ಅಡಿಯಲ್ಲಿ, 4 ಗಳ (44) ಸಮ ಸಂಖ್ಯೆಯನ್ನು ಸ್ಥಾಪಿಸಲಾಗಿದೆ. ಡಬಲ್ 4 ಬಂಧನ ಮತ್ತು ಕಾನೂನು ಅಡೆತಡೆಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ, ತ್ವರಿತ ಆರೋಗ್ಯ ಚೇತರಿಕೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ತಾಂತ್ರಿಕ ಆವಿಷ್ಕಾರಗಳನ್ನು ಅನ್ಲಾಕ್ ಮಾಡುತ್ತದೆ ಎಂದು ಶಾಸ್ತ್ರೀಯ ಪಠ್ಯಗಳು ಹೇಳುತ್ತವೆ.',
                "mr": 'जन्मजात विषम 4 अस्थिर (-4) आहे. या सक्रिय दशा अंतर्गत, 4s (44) ची सम संख्या स्थापित केली आहे. शास्त्रीय ग्रंथ सांगतात की दुहेरी 4 बंधन आणि कायदेशीर अडथळे कमी करते, जलद आरोग्य पुनर्प्राप्ती सक्षम करते आणि तांत्रिक नवकल्पना अनलॉक करते.'



            }.get(lang, "")



        elif num == 5 and shift_status == "pos_to_neg":



            shift_reason = {



                "en": "Inborn single 5 is a balanced merchant (+5). Under active Dasha, multiple 5s (55) hyper-accelerate nervous calculation, causing insomnia and temptation to cut ethical corners (-5); native must practice mindful grounding and honest bookkeeping.",



                "hi": "जन्म चक्र में एकल 5 श्रेष्ठ व्यापारिक बुद्धि देता है। वर्तमान दशा में दोहरे 5 (55) से अत्यधिक मानसिक उद्वेग, अनिद्रा और अति-चतुराई से नुकसान का जोखिम (-5) रहता है; अतः सट्टेबाजी से बचें।",



                "gu": "જન્મ કુંડળીમાં એકલ 5 સારો વેપારી છે. દશામાં 55 બનવાથી માનસિક અતિશય અશાંતિ, અનિદ્રા અને વધુ પડતી ચાલાકીથી નુકસાન થવાની સંભાવના (-5) રહે છે.",

                "kn": 'ಇನ್ಬಾರ್ನ್ ಸಿಂಗಲ್ 5 ಸಮತೋಲಿತ ವ್ಯಾಪಾರಿ (+5). ಸಕ್ರಿಯ ದಶಾ ಅಡಿಯಲ್ಲಿ, ಬಹು 5 ಸೆ (55) ಹೈಪರ್-ಆಕ್ಸಿಲರೇಟ್ ನರಗಳ ಲೆಕ್ಕಾಚಾರ, ನಿದ್ರಾಹೀನತೆ ಮತ್ತು ನೈತಿಕ ಮೂಲೆಗಳನ್ನು ಕತ್ತರಿಸಲು ಪ್ರಲೋಭನೆಯನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ (-5); ಸ್ಥಳೀಯರು ಎಚ್ಚರಿಕೆಯಿಂದ ಗ್ರೌಂಡಿಂಗ್ ಮತ್ತು ಪ್ರಾಮಾಣಿಕ ಬುಕ್ಕೀಪಿಂಗ್ ಅನ್ನು ಅಭ್ಯಾಸ ಮಾಡಬೇಕು.',
                "mr": 'जन्मजात एकल 5 एक संतुलित व्यापारी (+5) आहे. सक्रिय दशा अंतर्गत, मल्टिपल 5s (55) हायपर-एक्सिलरेट नर्वस कॅल्क्युलेशन, ज्यामुळे निद्रानाश आणि नैतिक कोपरे कापण्याचा मोह होतो (-5); नेटिव्हने सजग ग्राउंडिंग आणि प्रामाणिक बुककीपिंगचा सराव केला पाहिजे.'



            }.get(lang, "")



        elif shift_status == "newly_activated":



            shift_reason = {



                "en": f"Number {num} is absent in the permanent inborn matrix. Under this active Dasha cycle, this planetary frequency is temporarily infused ({dc}x), awakening its distinct qualities for this phase.",



                "hi": f"अंक {num} जन्म चक्र में अनुपस्थित है। वर्तमान दशा चक्र के माध्यम से यह ग्रहीय ऊर्जा तात्कालिक रूप से ({dc} बार) जाग्रत हुई है, जो इस अवधि में अपना विशेष प्रभाव प्रदान करेगी।",



                "gu": f"અંક {num} જન્મ કુંડળીમાં ગેરહાજર છે. વર્તમાન દશા ચક્ર દ્વારા આ ગ્રહીય ઉર્જા તાત્કાલિક રીતે ({dc} વાર) સક્રિય થઈ છે, જે આ સમયગાળા દરમિયાન વિશેષ પ્રભાવ આપશે.",

                "kn": f"ಶಾಶ್ವತ ಜನ್ಮಜಾತ ಮ್ಯಾಟ್ರಿಕ್ಸ್‌ನಲ್ಲಿ {num} ಸಂಖ್ಯೆ ಇರುವುದಿಲ್ಲ. ಈ ಸಕ್ರಿಯ ದಶಾ ಚಕ್ರದ ಅಡಿಯಲ್ಲಿ, ಈ ಗ್ರಹಗಳ ಆವರ್ತನವನ್ನು ತಾತ್ಕಾಲಿಕವಾಗಿ ತುಂಬಿಸಲಾಗುತ್ತದೆ ( {dc} x), ಈ ಹಂತಕ್ಕೆ ಅದರ ವಿಶಿಷ್ಟ ಗುಣಗಳನ್ನು ಜಾಗೃತಗೊಳಿಸುತ್ತದೆ.",
                "mr": f"कायमस्वरूपी जन्मजात मॅट्रिक्समध्ये {num} संख्या अनुपस्थित आहे. या सक्रिय दशा चक्रांतर्गत, ही ग्रहांची वारंवारता तात्पुरती अंतर्भूत केली जाते ( {dc} x), या टप्प्यासाठी त्याचे वेगळे गुण जागृत करतात."



            }.get(lang, "")







        desc_key = "pos" if pt == "+" else "neg"



        desc_text = VIBRATION_DETAILS[num][desc_key][lang]



        



        active_period_list.append({



            "number": num,



            "count": dc,



            "natal_count": nc,



            "type": pt,



            "type_label": UI_TEXT[lang]["positive"] if pt == "+" else UI_TEXT[lang]["negative"],



            "natal_type": nt,



            "natal_type_label": (UI_TEXT[lang]["positive"] if nt == "+" else UI_TEXT[lang]["negative"]) if nt != "absent" else "Absent in Natal",



            "is_transformed": shift_status in ["neg_to_pos", "pos_to_neg", "newly_activated"],



            "shift_status": shift_status,



            "shift_badge": shift_badge,



            "shift_reason": shift_reason,



            "text": desc_text



        })



        



    # 2. Build Inborn Natal Baseline List



    natal_baseline_list = []



    for num in range(1, 10):



        nc = natal_counts.get(num, 0)



        if nc == 0:



            continue



        nt = natal_vib.get(num, "+")



        desc_key = "pos" if nt == "+" else "neg"



        desc_text = VIBRATION_DETAILS[num][desc_key][lang]



        natal_baseline_list.append({



            "number": num,



            "count": nc,



            "type": nt,



            "type_label": UI_TEXT[lang]["positive"] if nt == "+" else UI_TEXT[lang]["negative"],



            "text": desc_text



        })



        



    return {



        "active_period": active_period_list,



        "natal_baseline": natal_baseline_list,



        "has_shifts": has_shifts,



        "shifts_count": shifts_count,



        "disclaimer": UI_TEXT[lang]["vibrations_disclaimer"]



    }







def calculate_mahadasha_timeline(bn: int, dob: date, target_date: date) -> Dict[str, Any]:



    """



    Calculates the Mahadasha timeline starting from DOB with BN.



    Duration of MD = number itself (1=1yr, 2=2yrs ... 9=9yrs). Total cycle = 45 years.



    Sequence: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 (cyclic).



    """



    periods = []



    curr_start = dob



    curr_num = bn



    age_acc = 0



    



    # Generate MD periods for 90 years (2 complete 45-year cycles)



    for idx in range(18):



        duration_years = curr_num



        try:



            curr_end = date(curr_start.year + duration_years, curr_start.month, curr_start.day)



        except ValueError:



            # Handle Feb 29



            curr_end = date(curr_start.year + duration_years, curr_start.month, curr_start.day - 1)



            



        periods.append({



            "cycle": 1 if idx < 9 else 2,



            "number": curr_num,



            "duration": duration_years,



            "start_age": age_acc,



            "end_age": age_acc + duration_years,



            "start": curr_start,



            "end": curr_end,



            "start_str": curr_start.strftime("%d/%m/%Y"),



            "end_str": curr_end.strftime("%d/%m/%Y"),



            "start_dash": curr_start.strftime("%d-%m-%Y"),



            "end_dash": curr_end.strftime("%d-%m-%Y"),



            "is_active": curr_start <= target_date < curr_end



        })



        age_acc += duration_years



        curr_start = curr_end



        curr_num = (curr_num % 9) + 1







    active_md = next((p for p in periods if p["is_active"]), periods[0])



    return {



        "periods": periods[:10],



        "all_periods": periods,



        "active_md": active_md



    }







def calculate_antardasha(dob: date, target_date: date) -> Dict[str, Any]:



    """



    Antardasha (AD): 1-year period from last birthday to next birthday.



    Formula: reduce(Date + Month + Last2DigitsOfLastBirthdayYear + DayNumber)



    """



    # Find most recent birthday on or before target_date



    candidate_bday_year = target_date.year



    try:



        candidate_bday = date(candidate_bday_year, dob.month, dob.day)



    except ValueError:



        candidate_bday = date(candidate_bday_year, dob.month, dob.day - 1)



        



    if candidate_bday > target_date:



        last_bday_year = candidate_bday_year - 1



        try:



            last_bday = date(last_bday_year, dob.month, dob.day)



        except ValueError:



            last_bday = date(last_bday_year, dob.month, dob.day - 1)



    else:



        last_bday_year = candidate_bday_year



        last_bday = candidate_bday



        



    try:



        next_bday = date(last_bday_year + 1, dob.month, dob.day)



    except ValueError:



        next_bday = date(last_bday_year + 1, dob.month, dob.day - 1)



        



    weekday_code = get_day_number(last_bday.weekday())



    yr_2digits = last_bday_year % 100



    



    ad_sum = dob.day + dob.month + yr_2digits + weekday_code



    ad_number = reduce_to_single_digit(ad_sum)



    



    return {



        "ad_number": ad_number,



        "start": last_bday,



        "end": next_bday,



        "start_str": last_bday.strftime("%d/%m/%Y"),



        "end_str": next_bday.strftime("%d/%m/%Y"),



        "last_bday_year": last_bday_year,



        "weekday_code": weekday_code



    }







def calculate_pratyantar_dasha(ad_number: int, ad_start: date, target_date: date, ad_end: date = None) -> Dict[str, Any]:



    """



    Pratyantar Dasha (PD):



    Year has 9 sub-periods starting from AD number.



    Duration of each sub-period = Root Number * 8 days.



    (Sum of 1*8 + 2*8 + ... + 9*8 = 360 days).



    Plus an adjustment period covering remaining days up to ad_end.



    """



    pd_periods = []



    curr_start = ad_start



    curr_num = ad_number



    



    for _ in range(9):



        span_days = curr_num * 8



        curr_end = curr_start + timedelta(days=span_days)



        is_active = curr_start <= target_date < curr_end



        pd_periods.append({



            "number": curr_num,



            "duration_days": span_days,



            "start": curr_start,



            "end": curr_end,



            "start_str": curr_start.strftime("%d/%m/%Y"),



            "end_str": curr_end.strftime("%d/%m/%Y"),



            "start_dash": curr_start.strftime("%d-%m-%Y"),



            "end_dash": (curr_end - timedelta(days=1)).strftime("%d-%m-%Y"),



            "is_active": is_active,



            "is_adjustment": False



        })



        curr_start = curr_end



        curr_num = (curr_num % 9) + 1







    full_periods = list(pd_periods)



    if ad_end and curr_start < ad_end:



        adj_days = (ad_end - curr_start).days



        is_active_adj = curr_start <= target_date < ad_end



        full_periods.append({



            "number": ad_number,



            "duration_days": adj_days,



            "start": curr_start,



            "end": ad_end,



            "start_str": curr_start.strftime("%d/%m/%Y"),



            "end_str": ad_end.strftime("%d/%m/%Y"),



            "start_dash": curr_start.strftime("%d-%m-%Y"),



            "end_dash": (ad_end - timedelta(days=1)).strftime("%d-%m-%Y"),



            "is_active": is_active_adj,



            "is_adjustment": True



        })







    active_pd = next((p for p in full_periods if p["is_active"]), pd_periods[0])



    return {



        "periods": pd_periods,



        "full_periods": full_periods,



        "active_pd": active_pd



    }











def calculate_lifetime_antardasha(dob: date, target_date: date, md_all_periods: list) -> list:



    """



    Computes 90 years of Antardasha (Ages 1..90) from each birthday to the day before next birthday.



    """



    rows = []



    for age in range(1, 91):



        yr = dob.year + age - 1



        try:



            bday_start = date(yr, dob.month, dob.day)



        except ValueError:



            bday_start = date(yr, dob.month, dob.day - 1)



        try:



            next_bday = date(yr + 1, dob.month, dob.day)



        except ValueError:



            next_bday = date(yr + 1, dob.month, dob.day - 1)



        bday_end = next_bday - timedelta(days=1)







        weekday_code = get_day_number(bday_start.weekday())



        yr_2digits = yr % 100



        ad_num = reduce_to_single_digit(dob.day + dob.month + yr_2digits + weekday_code)







        # Find MD active at bday_start



        md_num = md_all_periods[0]["number"]



        for p in md_all_periods:



            if p["start"] <= bday_start < p["end"]:



                md_num = p["number"]



                break







        rows.append({



            "age": age,



            "year": yr,



            "from_date": bday_start,



            "to_date": bday_end,



            "from_str": bday_start.strftime("%d-%m-%Y"),



            "to_str": bday_end.strftime("%d-%m-%Y"),



            "md": md_num,



            "ad": ad_num,



            "is_active": bday_start <= target_date < next_bday



        })



    return rows











def calculate_number_power(



    counts_no_pd: Dict[int, int],



    bn: int,



    dn: int,



    vibes: Dict[int, str],



) -> Dict[str, Any]:



    """



    Computes exact Number Power % (total 100%) from Natal + MD + AD (excluding PD):



    - Destiny Number (DN) = 40%



    - Root / Basic Number (BN) = 30% (if BN == DN, combined = 70%)



    - Remaining 30% divided equally among all other distinct numbers present.



    - Destiny Number is NEVER negative for Career & Finance.



    """



    present = sorted([n for n, c in counts_no_pd.items() if c > 0])



    others = [n for n in present if n not in (bn, dn)]



    weights: Dict[int, float] = {}







    if bn == dn:



        if others:



            weights[dn] = 70.0



            each = round(30.0 / len(others), 1)



            for n in others:



                weights[n] = each



        else:



            weights[dn] = 100.0



    else:



        if others:



            weights[dn] = 40.0



            weights[bn] = 30.0



            each = round(30.0 / len(others), 1)



            for n in others:



                weights[n] = each



        else:



            # Only BN & DN present: 40/70 and 30/70 normalized to 100%



            weights[dn] = round(40.0 * 100.0 / 70.0, 1)



            weights[bn] = round(30.0 * 100.0 / 70.0, 1)







    pos_power = round(sum(w for n, w in weights.items() if vibes.get(n) == "+"), 1)



    neg_power = round(sum(w for n, w in weights.items() if vibes.get(n) == "-"), 1)



    # Destiny number is NEVER negative for Career & Finance



    career_pos_power = round(sum(w for n, w in weights.items() if (vibes.get(n) == "+" or n == dn)), 1)







    return {



        "weights": weights,



        "dn": dn,



        "bn": bn,



        "dn_power": weights.get(dn, 40.0),



        "bn_power": weights.get(bn, 30.0),



        "other_count": len(others),



        "pos_power": pos_power,



        "neg_power": neg_power,



        "career_finance_pos_power": min(100.0, career_pos_power),



    }











def build_md_ad_power_impact(



    md: int,



    ad: int,



    vibes: Dict[int, str],



    power_info: Dict[str, Any],



    lang: str = "en",



) -> List[Dict[str, Any]]:



    """



    Explains the real-life impact of active MD & AD based on their Polarity (+/-)



    and their exact Grid Power % (Major 30-70%, Moderate 15-29%, Mild <15%).



    """



    from vedic_translations import PLANET_INFO, VIBRATION_DETAILS



    dn = power_info["dn"]



    weights = power_info["weights"]



    out = []



    seen = []



    for role_lbl, num in (("MD", md), ("AD", ad)):



        if num in seen:



            # If MD == AD, merge label as MD & AD



            if out:



                out[0]["role"] = "MD & AD"



            continue



        seen.append(num)



        pol = vibes.get(num, "neutral")



        pwr = weights.get(num, 10.0)



        planet = PLANET_INFO[num][lang]["planet"]



        if pwr >= 30:



            lvl = {"en": "Major Impact", "hi": "प्रमुख प्रभाव", "gu": "મોટો પ્રભાવ", "kn": 'ಪ್ರಮುಖ ಪರಿಣಾಮ', "mr": 'प्रमुख प्रभाव'}[lang]



        elif pwr >= 15:



            lvl = {"en": "Moderate Impact", "hi": "मध्यम प्रभाव", "gu": "મધ્યમ પ્રભાવ", "kn": 'ಮಧ್ಯಮ ಪರಿಣಾಮ', "mr": 'मध्यम प्रभाव'}[lang]



        else:



            lvl = {"en": "Mild / Supporting Impact", "hi": "हल्का / सहायक प्रभाव", "gu": "હળવો / સહાયક પ્રભાવ", "kn": 'ಸೌಮ್ಯ / ಪೋಷಕ ಪರಿಣಾಮ', "mr": 'सौम्य / सहाय्यक प्रभाव'}[lang]







        is_pos = (pol == "+")



        vib_txt = VIBRATION_DETAILS[num]["pos" if is_pos else "neg"][lang]



        if num == dn and not is_pos:



            career_note = {



                "en": f" (Career & Finance remain protected because Destiny No. {dn} [{pwr}%] is never negative for Career & Finance.)",



                "hi": f" (करियर व वित्त सुरक्षित हैं क्योंकि भाग्यांक {dn} [{pwr}%] करियर/धन के लिए कभी नकारात्मक नहीं होता।)",



                "gu": f" (કરિયર અને નાણાં સુરક્ષિત છે કારણ કે ભાગ્યાંક {dn} [{pwr}%] કરિયર/ધન માટે ક્યારેય નકારાત્મક નથી.)",

                "kn": f"(ವೃತ್ತಿ ಮತ್ತು ಹಣಕಾಸು ಸಂರಕ್ಷಿತವಾಗಿ ಉಳಿಯುತ್ತದೆ ಏಕೆಂದರೆ ಡೆಸ್ಟಿನಿ ಸಂಖ್ಯೆ {dn} [ {pwr} %] ವೃತ್ತಿ ಮತ್ತು ಹಣಕಾಸುಗಳಿಗೆ ಎಂದಿಗೂ ಋಣಾತ್ಮಕವಾಗಿಲ್ಲ.)",
                "mr": f"(करिअर आणि फायनान्स सुरक्षित राहतात कारण डेस्टिनी क्र. {dn} [ {pwr} %] करिअर आणि फायनान्ससाठी कधीही नकारात्मक नसते.)"



            }[lang]



        elif is_pos:



            career_note = {



                "en": f" With {pwr}% grid power, this brings a {lvl.lower()} positive influence on daily life, opportunities & progress.",



                "hi": f" {pwr}% शक्ति के साथ यह जीवन व कार्यों में {lvl.lower()} शुभ परिणाम देता है।",



                "gu": f" {pwr}% પાવર સાથે આ જીવન અને કાર્યોમાં {lvl.lower()} શુભ પરિણામ આપે છે.",

                "kn": f"{pwr} % ಗ್ರಿಡ್ ಶಕ್ತಿಯೊಂದಿಗೆ, ಇದು ದೈನಂದಿನ ಜೀವನ, ಅವಕಾಶಗಳು ಮತ್ತು ಪ್ರಗತಿಯ ಮೇಲೆ {lvl.lower()} ಧನಾತ್ಮಕ ಪ್ರಭಾವವನ್ನು ತರುತ್ತದೆ.",
                "mr": f"{pwr} % ग्रिड पॉवरसह, हे दैनंदिन जीवन, संधी आणि प्रगतीवर {lvl.lower()} सकारात्मक प्रभाव आणते."



            }[lang]



        else:



            career_note = {



                "en": f" Because its power is {pwr}% ({lvl.lower()}), its challenges are felt at {pwr}% intensity — stay mindful in this planet's areas.",



                "hi": f" इसकी शक्ति {pwr}% ({lvl.lower()}) होने से इसकी चुनौतियाँ {pwr}% तीव्रता से अनुभव होंगी — सावधानी रखें।",



                "gu": f" તેનો પાવર {pwr}% ({lvl.lower()}) હોવાથી તેના પડકારો {pwr}% અસરથી અનુભવાશે — સાવચેતી રાખવી.",

                "kn": f"ಅದರ ಶಕ್ತಿ {pwr} % ( {lvl.lower()} ) ಆಗಿರುವುದರಿಂದ, ಅದರ ಸವಾಲುಗಳನ್ನು {pwr} % ತೀವ್ರತೆಯಲ್ಲಿ ಅನುಭವಿಸಲಾಗುತ್ತದೆ - ಈ ಗ್ರಹದ ಪ್ರದೇಶಗಳಲ್ಲಿ ಜಾಗರೂಕರಾಗಿರಿ.",
                "mr": f"कारण तिची शक्ती {pwr} % ( {lvl.lower()} ) आहे, तिची आव्हाने {pwr} % तीव्रतेने जाणवतात — या ग्रहाच्या भागात सावध रहा."



            }[lang]







        out.append({



            "role": role_lbl,



            "num": num,



            "planet": planet,



            "power": pwr,



            "level": lvl,



            "is_positive": is_pos,



            "summary": vib_txt + career_note,



        })



    return out











def calculate_nine_year_grids_and_outlook(



    natal_counts: Dict[int, int], bn: int, dn: int, lifetime_ad: list, lang: str, forward_only: bool = False



) -> list:



    """



    Builds 9-year window centered on the running Antardasha year (or starting from



    the running year when forward_only=True), with overlaid 3x3 Vedic grids



    and outlook tags (Money, Assets, Travel, Disputes, Health).



    """



    active_idx = next((i for i, r in enumerate(lifetime_ad) if r["is_active"]), 0)



    if forward_only:



        start_idx = max(0, min(len(lifetime_ad) - 9, active_idx))



    else:



        start_idx = max(0, min(len(lifetime_ad) - 9, active_idx - 4))



    window = lifetime_ad[start_idx : start_idx + 9]







    grid_order = [3, 1, 9, 6, 7, 5, 2, 8, 4]



    labels = {



        "en": {"mixed": "Mixed", "tight": "Tight", "up": "Up", "likely": "Likely", "friction": "Friction", "body_mind": "Body, mind", "mind": "Mind", "body": "Body"},



        "hi": {"mixed": "मिश्रित", "tight": "कठिन", "up": "उत्तम", "likely": "संभावित", "friction": "मतभेद", "body_mind": "तन, मन", "mind": "मन", "body": "शरीर"},



        "gu": {"mixed": "મિશ્ર", "tight": "કઠિન", "up": "ઉત્તમ", "likely": "સંભવિત", "friction": "મતભેદ", "body_mind": "તન, મન", "mind": "મન", "body": "શરીર"},

        "kn": {

        "mixed": 'ಮಿಶ್ರಿತ',

        "tight": 'ಬಿಗಿಯಾದ',

        "up": 'ಮೇಲಕ್ಕೆ',

        "likely": 'ಸಾಧ್ಯತೆ',

        "friction": 'ಘರ್ಷಣೆ',

        "body_mind": 'ದೇಹ, ಮನಸ್ಸು',

        "mind": 'ಮನಸ್ಸು',

        "body": 'ದೇಹ'

    },
        "mr": {
        "mixed": 'मिश्र',
        "tight": 'घट्ट',
        "up": 'वर',
        "likely": 'बहुधा',
        "friction": 'घर्षण',
        "body_mind": 'शरीर, मन',
        "mind": 'मन',
        "body": 'शरीर'
    }



    }[lang]







    natal_vibes = evaluate_vibrations(natal_counts, dn)



    natal_yogas = detect_active_yogas(natal_counts, natal_vibes, lang)



    natal_aus_titles = {y.get("name", "") for y in natal_yogas.get("auspicious", [])}



    natal_inaus_titles = {y.get("name", "") for y in natal_yogas.get("inauspicious", [])}







    result = []



    for row in window:



        md = row["md"]



        ad = row["ad"]



        comb_counts = dict(natal_counts)



        comb_counts[md] = comb_counts.get(md, 0) + 1



        comb_counts[ad] = comb_counts.get(ad, 0) + 1







        cells = []



        for num in grid_order:



            nat_c = natal_counts.get(num, 0)



            add_c = (1 if md == num else 0) + (1 if ad == num else 0)



            cells.append({



                "num": num,



                "natal_str": str(num) * nat_c if nat_c > 0 else "",



                "transit_str": str(num) * add_c if add_c > 0 else "",



            })







        vibes = evaluate_vibrations(comb_counts, dn)



        yr_power = calculate_number_power(comb_counts, bn, dn, vibes)



        yr_md_ad_impact = build_md_ad_power_impact(md, ad, vibes, yr_power, lang)



        for cell in cells:



            cell["power"] = yr_power["weights"].get(cell["num"], 0)



        pos_nums = {n for n, v in vibes.items() if v == "+"}



        neg_nums = {n for n, v in vibes.items() if v == "-"}







        # Outlook heuristics aligned with Vedic grid vibrations (DN is never negative for Career & Finance)



        has_money_pos = (



            any(n in pos_nums for n in (1, 5, 6, 8))



            or (md in (1, 5, 6, dn))



            or (ad in (1, 5, 6, dn))



            or yr_power["career_finance_pos_power"] >= 55



        )



        has_money_neg = any(n in (md, ad) and n in neg_nums and n != dn for n in (1, 5, 8, 9))



        if has_money_pos and has_money_neg:



            money = ("mixed", labels["mixed"])



        elif has_money_pos and not has_money_neg:



            money = ("up", labels["up"])



        elif has_money_neg:



            money = ("tight", labels["tight"])



        else:



            money = ("none", "–")







        assets = ("likely", labels["likely"]) if (8 in pos_nums and (8 in (md, ad) or 6 in (md, ad))) or (6 in pos_nums and 6 in (md, ad)) else ("none", "–")



        travel = ("likely", labels["likely"]) if (4 in (md, ad) or 7 in (md, ad) or 5 in (md, ad)) and (4 in comb_counts and comb_counts[4] > 0) else ("none", "–")



        disputes = ("friction", labels["friction"]) if (4 in (md, ad) and 4 in neg_nums) or (8 in (md, ad) and 9 in (md, ad)) else ("none", "–")







        body_risk = any(n in (md, ad) and n in neg_nums for n in (1, 8, 9))



        mind_risk = any(n in (md, ad) and n in neg_nums for n in (2, 4, 7, 9))



        if body_risk and mind_risk:



            health = ("body_mind", labels["body_mind"])



        elif body_risk:



            health = ("body", labels["body"])



        elif mind_risk:



            health = ("mind", labels["mind"])



        else:



            health = ("none", "–")







        # Filter Good & Bad items strictly to THIS year's active MD and AD numbers



        md_ad_unique = []



        for n in (md, ad):



            if n not in md_ad_unique:



                md_ad_unique.append(n)







        good_items = [



            {



                "num": n,



                "planet": PLANET_INFO[n][lang]["planet"],



                "desc": VIBRATION_DETAILS[n]["pos"][lang],



                "is_transit": True,



                "power": yr_power["weights"].get(n, 0),



            }



            for n in md_ad_unique if n in pos_nums



        ]



        bad_items = [



            {



                "num": n,



                "planet": PLANET_INFO[n][lang]["planet"],



                "desc": VIBRATION_DETAILS[n]["neg"][lang],



                "is_transit": True,



                "power": yr_power["weights"].get(n, 0),



            }



            for n in md_ad_unique if n in neg_nums



        ]







        # Check ALL 2-digit / 3-digit Yogas & Combinations activated specifically by MD or AD in this year's grid



        def _has(*nums: int) -> bool:



            return all(comb_counts.get(x, 0) > 0 for x in nums) and any(x in (md, ad) for x in nums)







        COMBO_DEFS = [



            ("3-1-9", (3, 1, 9), True, {



                "en": "3-1-9 Imperial Raj Yog", "hi": "3-1-9 राजयोग", "gu": "3-1-9 રાજયોગ",

                "kn": '3-1-9 ಇಂಪೀರಿಯಲ್ ರಾಜ್ ಯೋಗ್',
                "mr": '3-1-9 शाही राजयोग'}, {



                "en": "MD/AD activates Jupiter-Sun-Mars alignment for leadership, recognition & big breakthroughs.",



                "hi": "MD/AD से गुरु-सूर्य-मंगल का राजयोग सक्रिय — नेतृत्व, मान-सम्मान और बड़ी सफलता।",



                "gu": "MD/AD થી ગુરુ-સૂર્ય-મંગળનો રાજયોગ સક્રિય — નેતૃત્વ, માન-સન્માન અને મોટી સફળતા.",

                "kn": 'MD/AD ನಾಯಕತ್ವ, ಗುರುತಿಸುವಿಕೆ ಮತ್ತು ದೊಡ್ಡ ಪ್ರಗತಿಗಳಿಗಾಗಿ ಗುರು-ಸೂರ್ಯ-ಮಂಗಳ ಜೋಡಣೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುತ್ತದೆ.',
                "mr": 'MD/AD नेतृत्व, ओळख आणि मोठ्या यशासाठी गुरू-सूर्य-मंगळ संरेखन सक्रिय करते.'}),



            ("6-5", (6, 5), True, {



                "en": "6-5 Laxmi & Business Yoga", "hi": "6-5 लक्ष्मी व व्यापार योग", "gu": "6-5 લક્ષ્મી અને વ્યાપાર યોગ",

                "kn": '6-5 ಲಕ್ಷ್ಮಿ ಮತ್ತು ವ್ಯಾಪಾರ ಯೋಗ',
                "mr": '६-५ लक्ष्मी आणि व्यवसाय योग'}, {



                "en": "Venus-Mercury activation boosts cash flow, luxury, branding, and client growth.",



                "hi": "शुक्र-बुध योग से धन प्रवाह, सुख-सुविधा और व्यापारिक विस्तार मिलता है।",



                "gu": "શુક્ર-બુધ યોગથી ધન પ્રવાહ, સુખ-સુવિધા અને વ્યાપારિક વૃદ્ધિ મળે છે.",

                "kn": 'ಶುಕ್ರ-ಬುಧ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ನಗದು ಹರಿವು, ಐಷಾರಾಮಿ, ಬ್ರ್ಯಾಂಡಿಂಗ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಬೆಳವಣಿಗೆಯನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ.',
                "mr": 'शुक्र-बुध सक्रियता रोख प्रवाह, लक्झरी, ब्रँडिंग आणि क्लायंटची वाढ वाढवते.'}),



            ("1-5", (1, 5), True, {



                "en": "1-5 Budh-Aditya Yoga", "hi": "1-5 बुधादित्य योग", "gu": "1-5 બુધાદિત્ય યોગ",

                "kn": '1-5 ಬುದ್ಧ-ಆದಿತ್ಯ ಯೋಗ',
                "mr": '१०-२० बुद्ध-आदित्य योग'}, {



                "en": "Sun-Mercury activation sharpens intellect, authority, communication & career rise.",



                "hi": "सूर्य-बुध योग से बुद्धि, संवाद कौशल, पदोन्नति और प्रतिष्ठा बढ़ती है।",



                "gu": "સૂર્ય-બુધ યોગથી બુદ્ધિ, સંવાદ કુશળતા, પ્રમોશન અને પ્રતિષ્ઠા વધે છે.",

                "kn": 'ಸೂರ್ಯ-ಬುಧ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಬುದ್ಧಿಶಕ್ತಿ, ಅಧಿಕಾರ, ಸಂವಹನ ಮತ್ತು ವೃತ್ತಿಜೀವನದ ಏರಿಕೆಯನ್ನು ತೀಕ್ಷ್ಣಗೊಳಿಸುತ್ತದೆ.',
                "mr": 'सूर्य-बुध सक्रियता बुद्धी, अधिकार, संप्रेषण आणि करिअरमध्ये वाढ होते.'}),



            ("3-5", (3, 5), True, {



                "en": "3-5 Wisdom & Wealth Yoga", "hi": "3-5 ज्ञान व धन योग", "gu": "3-5 જ્ઞાન અને ધન યોગ",

                "kn": '3-5 ಬುದ್ಧಿವಂತಿಕೆ ಮತ್ತು ಸಂಪತ್ತು ಯೋಗ',
                "mr": '3-5 बुद्धी आणि संपत्ती योग'}, {



                "en": "Jupiter-Mercury activation favors consulting, education, finance & expansion.",



                "hi": "गुरु-बुध योग शिक्षा, सलाहकार कार्य, वित्त और विस्तार के लिए उत्तम है।",



                "gu": "ગુરુ-બુધ યોગ શિક્ષણ, સલાહકાર કાર્ય, નાણાં અને વિસ્તાર માટે ઉત્તમ છે.",

                "kn": 'ಗುರು-ಬುಧ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಸಲಹಾ, ಶಿಕ್ಷಣ, ಹಣಕಾಸು ಮತ್ತು ವಿಸ್ತರಣೆಗೆ ಅನುಕೂಲಕರವಾಗಿದೆ.',
                "mr": 'बृहस्पति-बुध सक्रियता सल्ला, शिक्षण, वित्त आणि विस्तारासाठी अनुकूल आहे.'}),



            ("1-6", (1, 6), True, {



                "en": "1-6 Status & Comfort Yoga", "hi": "1-6 प्रतिष्ठा व सुख योग", "gu": "1-6 પ્રતિષ્ઠા અને સુખ યોગ",

                "kn": '1-6 ಸ್ಥಿತಿ ಮತ್ತು ಸೌಕರ್ಯ ಯೋಗ',
                "mr": '1-6 स्थिती आणि आराम योग'}, {



                "en": "Sun-Venus activation brings lifestyle upgrades, charisma & creative leadership.",



                "hi": "सूर्य-शुक्र योग से जीवनशैली में उन्नति, आकर्षण और नेतृत्व क्षमता बढ़ती है।",



                "gu": "સૂર્ય-શુક્ર યોગથી જીવનશૈલીમાં પ્રગતિ, આકર્ષણ અને નેતૃત્વ વધે છે.",

                "kn": 'ಸೂರ್ಯ-ಶುಕ್ರ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಜೀವನಶೈಲಿ ನವೀಕರಣಗಳು, ವರ್ಚಸ್ಸು ಮತ್ತು ಸೃಜನಶೀಲ ನಾಯಕತ್ವವನ್ನು ತರುತ್ತದೆ.',
                "mr": 'सूर्य-शुक्र सक्रियता जीवनशैली सुधारणा, करिष्मा आणि सर्जनशील नेतृत्व आणते.'}),



            ("5-9", (5, 9), True, {



                "en": "5-9 Sharp Execution Yoga", "hi": "5-9 तेज कार्यक्षमता योग", "gu": "5-9 ઝડપી સફળતા યોગ",

                "kn": '5-9 ಶಾರ್ಪ್ ಎಕ್ಸಿಕ್ಯೂಶನ್ ಯೋಗ',
                "mr": '5-9 तीव्र अंमलबजावणी योग'}, {



                "en": "Mercury-Mars activation drives bold commercial action, sales & quick results.",



                "hi": "बुध-मंगल योग से साहसिक व्यापारिक निर्णय और तेज़ परिणाम मिलते हैं।",



                "gu": "બુધ-મંગળ યોગથી સાહસિક વ્યાપારિક નિર્ણયો અને ઝડપી પરિણામો મળે છે.",

                "kn": 'ಬುಧ-ಮಂಗಳ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ದಿಟ್ಟ ವಾಣಿಜ್ಯ ಕ್ರಿಯೆ, ಮಾರಾಟ ಮತ್ತು ತ್ವರಿತ ಫಲಿತಾಂಶಗಳನ್ನು ನೀಡುತ್ತದೆ.',
                "mr": 'बुध-मंगळ सक्रियता धाडसी व्यावसायिक क्रिया, विक्री आणि जलद परिणाम देते.'}),



            ("2-6", (2, 6), True, {



                "en": "6-2 Harmony & Luxury Yoga", "hi": "6-2 सुख व सौंदर्य योग", "gu": "6-2 સુખ અને સૌંદર્ય યોગ",

                "kn": '6-2 ಸಾಮರಸ್ಯ ಮತ್ತು ಐಷಾರಾಮಿ ಯೋಗ',
                "mr": '6-2 सुसंवाद आणि लक्झरी योग'}, {



                "en": "Moon-Venus activation enhances artistic sense, hospitality, comfort & family warmth (keep emotions balanced).",



                "hi": "चंद्र-शुक्र योग कला, सुख-सुविधा और पारिवारिक स्नेह बढ़ाता है (भावनात्मक संतुलन रखें)।",



                "gu": "ચંદ્ર-શુક્ર યોગ કલા, સુખ-સુવિધા અને પારિવારિક સ્નેહ વધારે છે (ભાવનાત્મક સંતુલન રાખવું).",

                "kn": 'ಚಂದ್ರ-ಶುಕ್ರ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಕಲಾತ್ಮಕ ಪ್ರಜ್ಞೆ, ಆತಿಥ್ಯ, ಸೌಕರ್ಯ ಮತ್ತು ಕುಟುಂಬದ ಉಷ್ಣತೆಯನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ (ಭಾವನೆಗಳನ್ನು ಸಮತೋಲನದಲ್ಲಿಡಿ).',
                "mr": 'चंद्र-शुक्र सक्रियता कलात्मक भावना, आदरातिथ्य, आराम आणि कौटुंबिक उबदारपणा वाढवते (भावना संतुलित ठेवा).'}),



            ("9-4", (9, 4), False, {



                "en": "9-4 Bandhan / Risk Yoga", "hi": "9-4 बंधन / जोखिम योग", "gu": "9-4 બંધન / જોખમ યોગ",

                "kn": '9-4 ಬಂಧನ್ / ಅಪಾಯ ಯೋಗ',
                "mr": '9-4 बंधन / जोखीम योग'}, {



                "en": "Mars-Rahu activation warns against impulsive anger, accidents, legal disputes & hasty deals.",



                "hi": "मंगल-राहु योग से क्रोध, दुर्घटना, कानूनी विवाद और जल्दबाज़ी से बचना आवश्यक है।",



                "gu": "મંગળ-રાહુ યોગથી ગુસ્સો, અકસ્માત, કોર્ટ-કચેરી અને ઉતાવળિયા સોદાથી બચવું જરૂરી છે.",

                "kn": 'ಮಂಗಳ-ರಾಹು ಕ್ರಿಯಾಶೀಲತೆಯು ಹಠಾತ್ ಕೋಪ, ಅಪಘಾತಗಳು, ಕಾನೂನು ವಿವಾದಗಳು ಮತ್ತು ಆತುರದ ವ್ಯವಹಾರಗಳ ವಿರುದ್ಧ ಎಚ್ಚರಿಸುತ್ತದೆ.',
                "mr": 'मंगळ-राहू सक्रियता आवेगपूर्ण राग, अपघात, कायदेशीर विवाद आणि घाईघाईने व्यवहारांविरुद्ध चेतावणी देते.'}),



            ("2-8", (2, 8), False, {



                "en": "2-8 Vish (Stress) Yoga", "hi": "2-8 विष (मानसिक तनाव) योग", "gu": "2-8 વિષ (માનસિક તણાવ) યોગ",

                "kn": '2-8 ವಿಷ (ಒತ್ತಡ) ಯೋಗ',
                "mr": '2-8 विष (ताण) योग'}, {



                "en": "Moon-Saturn activation can trigger overthinking, emotional heaviness, and slow progress — practice patience.",



                "hi": "चंद्र-शनि योग से मानसिक चिंता, भावनात्मक दबाव और काम में देरी हो सकती है — धैर्य रखें।",



                "gu": "ચંદ્ર-શનિ યોગથી માનસિક ચિંતા, ભાવનાત્મક દબાણ અને વિલંબ થઈ શકે — ધીરજ રાખવી.",

                "kn": 'ಚಂದ್ರ-ಶನಿ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಅತಿಯಾಗಿ ಯೋಚಿಸುವುದು, ಭಾವನಾತ್ಮಕ ಭಾರ ಮತ್ತು ನಿಧಾನಗತಿಯ ಪ್ರಗತಿಯನ್ನು ಪ್ರಚೋದಿಸುತ್ತದೆ - ತಾಳ್ಮೆಯನ್ನು ಅಭ್ಯಾಸ ಮಾಡಿ.',
                "mr": 'चंद्र-शनि सक्रियतेमुळे अतिविचार, भावनिक जडपणा आणि मंद प्रगती होऊ शकते — संयमाचा सराव करा.'}),



            ("8-9", (8, 9), False, {



                "en": "8-9 Saturn-Mars Friction", "hi": "8-9 शनि-मंगल संघर्ष योग", "gu": "8-9 શનિ-મંગળ સંઘર્ષ યોગ",

                "kn": '8-9 ಶನಿ-ಮಂಗಳ ಘರ್ಷಣೆ',
                "mr": '8-9 शनि-मंगळ घर्षण'}, {



                "en": "Saturn-Mars activation warns of workplace friction, legal/property stress, and physical strain.",



                "hi": "शनि-मंगल योग कार्यक्षेत्र में तनाव, संपत्ति/कानूनी विवाद और शारीरिक थकान दे सकता है।",



                "gu": "શનિ-મંગળ યોગ કાર્યક્ષેત્રમાં તણાવ, મિલકત/કાનૂની વિવાદ અને શારીરિક થાક આપી શકે છે.",

                "kn": 'ಶನಿ-ಮಂಗಳ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಕೆಲಸದ ಸ್ಥಳದ ಘರ್ಷಣೆ, ಕಾನೂನು/ಆಸ್ತಿ ಒತ್ತಡ ಮತ್ತು ದೈಹಿಕ ಒತ್ತಡದ ಬಗ್ಗೆ ಎಚ್ಚರಿಸುತ್ತದೆ.',
                "mr": 'शनि-मंगळ सक्रियता कामाच्या ठिकाणी घर्षण, कायदेशीर/मालमत्ता तणाव आणि शारीरिक ताण याबद्दल चेतावणी देते.'}),



            ("1-9", (1, 9), False, {



                "en": "1-9 Agni / Ego Clash Yoga", "hi": "1-9 अग्नि / अहंकार योग", "gu": "1-9 અગ્નિ / અહંકાર યોગ",

                "kn": '1-9 ಅಗ್ನಿ / ಅಹಂಕಾರದ ಘರ್ಷಣೆ ಯೋಗ',
                "mr": '1-9 अग्नी / अहंकार संघर्ष योग'}, {



                "en": "Sun-Mars activation raises heat, ego clashes with seniors/family, and blood-pressure stress — stay calm.",



                "hi": "सूर्य-मंगल योग से क्रोध, उच्चाधिकारियों/परिवार से अहंकार टकराव और तनाव बढ़ सकता है।",



                "gu": "સૂર્ય-મંગળ યોગથી ગુસ્સો, ઉપરી/પરિવાર સાથે અહંકારનો ટકરાવ અને તણાવ વધી શકે છે.",

                "kn": 'ಸೂರ್ಯ-ಮಂಗಳ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಶಾಖವನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ, ಹಿರಿಯರು/ಕುಟುಂಬದೊಂದಿಗೆ ಅಹಂಕಾರ ಘರ್ಷಣೆಗಳು ಮತ್ತು ರಕ್ತದೊತ್ತಡದ ಒತ್ತಡ - ಶಾಂತವಾಗಿರಿ.',
                "mr": 'सूर्य-मंगळ सक्रियता उष्णता वाढवते, वरिष्ठ/कुटुंबातील अहंकाराचा संघर्ष आणि रक्तदाब तणाव — शांत रहा.'}),



            ("2-9", (2, 9), False, {



                "en": "2-9 Emotional Volatility Yoga", "hi": "2-9 भावनात्मक आवेश योग", "gu": "2-9 ભાવનાત્મક આવેશ યોગ",

                "kn": '2-9 ಭಾವನಾತ್ಮಕ ಚಂಚಲತೆಯ ಯೋಗ',
                "mr": '2-9 भावनिक अस्थिरता योग'}, {



                "en": "Moon-Mars activation creates mood swings, impulsive speech, and restless sleep — think before reacting.",



                "hi": "चंद्र-मंगल योग से आवेश, तीखी वाणी और बेचैनी हो सकती है — सोच-समझकर बोलें।",



                "gu": "ચંદ્ર-મંગળ યોગથી આવેશ, ઉગ્ર વાણી અને બેચેની થઈ શકે — વિચારીને બોલવું.",

                "kn": 'ಚಂದ್ರ-ಮಂಗಳ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಮೂಡ್ ಸ್ವಿಂಗ್, ಹಠಾತ್ ಮಾತು ಮತ್ತು ಪ್ರಕ್ಷುಬ್ಧ ನಿದ್ರೆಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ - ಪ್ರತಿಕ್ರಿಯಿಸುವ ಮೊದಲು ಯೋಚಿಸಿ.',
                "mr": 'चंद्र-मंगळ सक्रियता मूड स्विंग, आवेगपूर्ण भाषण आणि अस्वस्थ झोप निर्माण करते — प्रतिक्रिया देण्यापूर्वी विचार करा.'}),



            ("1-8", (1, 8), False, {



                "en": "1-8 Authority Clash Yoga", "hi": "1-8 सूर्य-शनि विरोध योग", "gu": "1-8 સૂર્ય-શનિ વિરોધ યોગ",

                "kn": '1-8 ಅಧಿಕಾರ ಘರ್ಷಣೆ ಯೋಗ',
                "mr": '1-8 अधिकार संघर्ष योग'}, {



                "en": "Sun-Saturn activation warns against ego friction with authorities, father, or government compliance.",



                "hi": "सूर्य-शनि योग से अधिकारियों/पिता से मतभेद और सरकारी नियमों में सावधानी आवश्यक है।",



                "gu": "સૂર્ય-શનિ યોગથી ઉપરી/પિતા સાથે મતભેદ અને સરકારી નિયમોમાં સાવચેતી જરૂરી છે.",

                "kn": 'ಸೂರ್ಯ-ಶನಿ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯು ಅಧಿಕಾರಿಗಳು, ತಂದೆ ಅಥವಾ ಸರ್ಕಾರದ ಅನುಸರಣೆಯೊಂದಿಗೆ ಅಹಂಕಾರದ ಘರ್ಷಣೆಯ ವಿರುದ್ಧ ಎಚ್ಚರಿಸುತ್ತದೆ.',
                "mr": 'सूर्य-शनि सक्रियता अधिकारी, वडील किंवा सरकारी अनुपालनाशी अहंकार घर्षण विरुद्ध चेतावणी देते.'}),



            ("5-4", (5, 4), False, {



                "en": "5-4 Contract / Illusion Yoga", "hi": "5-4 बुध-राहु भ्रम योग", "gu": "5-4 બુધ-રાહુ ભ્રમ યોગ",

                "kn": '5-4 ಒಪ್ಪಂದ / ಭ್ರಮೆ ಯೋಗ',
                "mr": '5-4 करार / भ्रम योग'}, {



                "en": "Mercury-Rahu activation requires double-checking contracts, digital security, and avoiding get-rich-quick traps.",



                "hi": "बुध-राहु योग में अनुबंधों को ध्यान से पढ़ें और शॉर्टकट निवेश से बचें।",



                "gu": "બુધ-રાહુ યોગમાં કરારો ધ્યાનથી વાંચવા અને શોર્ટકટ રોકાણથી બચવું.",

                "kn": 'ಬುಧ-ರಾಹು ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಗೆ ಎರಡು ಬಾರಿ ಪರಿಶೀಲಿಸುವ ಒಪ್ಪಂದಗಳು, ಡಿಜಿಟಲ್ ಭದ್ರತೆ ಮತ್ತು ತ್ವರಿತವಾಗಿ ಶ್ರೀಮಂತರಾಗುವುದನ್ನು ತಪ್ಪಿಸುವ ಅಗತ್ಯವಿದೆ.',
                "mr": 'बुध-राहू सक्रियतेसाठी करारांची दुहेरी-तपासणी, डिजिटल सुरक्षितता आणि द्रुत-श्रीमंत-सापळे टाळणे आवश्यक आहे.'}),



        ]







        def _yoga_power_meta(nums_list) -> Tuple[float, str, str]:



            tot_p = round(sum(yr_power["weights"].get(x, 0) for x in set(nums_list)), 1)



            if tot_p >= 50:



                lvl = {"en": "Strong Impact", "hi": "प्रबल प्रभाव", "gu": "પ્રબળ પ્રભાવ", "kn": 'ಬಲವಾದ ಪರಿಣಾಮ', "mr": 'मजबूत प्रभाव'}[lang]



                note = {



                    "en": f" (Combined Power: {tot_p}% — Strong Impact on life this year.)",



                    "hi": f" (कुल शक्ति: {tot_p}% — इस वर्ष जीवन पर प्रबल प्रभाव।)",



                    "gu": f" (કુલ પાવર: {tot_p}% — આ વર્ષે જીવન પર પ્રબળ અસર.)",

                    "kn": f"(ಸಂಯೋಜಿತ ಶಕ್ತಿ: {tot_p} % - ಈ ವರ್ಷ ಜೀವನದ ಮೇಲೆ ಬಲವಾದ ಪರಿಣಾಮ.)",
                    "mr": f"(एकत्रित शक्ती: {tot_p} % — या वर्षी जीवनावर जोरदार प्रभाव.)"



                }[lang]



            elif tot_p >= 25:



                lvl = {"en": "Moderate Impact", "hi": "मध्यम प्रभाव", "gu": "મધ્યમ પ્રભાવ", "kn": 'ಮಧ್ಯಮ ಪರಿಣಾಮ', "mr": 'मध्यम प्रभाव'}[lang]



                note = {



                    "en": f" (Combined Power: {tot_p}% — Moderate Impact this year.)",



                    "hi": f" (कुल शक्ति: {tot_p}% — इस वर्ष मध्यम प्रभाव।)",



                    "gu": f" (કુલ પાવર: {tot_p}% — આ વર્ષે મધ્યમ અસર.)",

                    "kn": f"(ಸಂಯೋಜಿತ ಶಕ್ತಿ: {tot_p} % - ಈ ವರ್ಷ ಮಧ್ಯಮ ಪರಿಣಾಮ.)",
                    "mr": f"(एकत्रित शक्ती: {tot_p} % — या वर्षी मध्यम प्रभाव.)"



                }[lang]



            else:



                lvl = {"en": "Mild / Low Impact", "hi": "हल्का प्रभाव", "gu": "હળવો પ્રભાવ", "kn": 'ಸೌಮ್ಯ / ಕಡಿಮೆ ಪರಿಣಾಮ', "mr": 'सौम्य / कमी प्रभाव'}[lang]



                note = {



                    "en": f" (Combined Power: {tot_p}% — Mild / Low Impact because neither number is Root/Destiny.)",



                    "hi": f" (कुल शक्ति: {tot_p}% — हल्का प्रभाव क्योंकि इसमें मूलांक/भाग्यांक नहीं हैं।)",



                    "gu": f" (કુલ પાવર: {tot_p}% — હળવી અસર કારણ કે તેમાં મૂળાંક/ભાગ્યાંક નથી.)",

                    "kn": f"(ಸಂಯೋಜಿತ ಶಕ್ತಿ: {tot_p} % - ಸೌಮ್ಯ / ಕಡಿಮೆ ಪರಿಣಾಮ ಏಕೆಂದರೆ ಎರಡೂ ಸಂಖ್ಯೆಗಳು ರೂಟ್/ಡೆಸ್ಟಿನಿ ಅಲ್ಲ.)",
                    "mr": f"(एकत्रित शक्ती: {tot_p} % — सौम्य/कमी प्रभाव कारण दोन्हीही संख्या रूट/डेस्टिनी नाही.)"



                }[lang]



            return tot_p, lvl, note







        new_aus_yogas = []



        new_inaus_yogas = []



        for cid, nums_req, is_good, title_map, desc_map in COMBO_DEFS:



            if not _has(*nums_req):



                continue



            # 1-9 / 2-9 / 6-2 depend on whether the active MD/AD numbers carry negative vibration



            if cid in ("1-9", "2-9") and not any(x in neg_nums for x in nums_req):



                continue



            yp, ylvl, ynote = _yoga_power_meta(nums_req)



            if cid == "2-6" and (2 in neg_nums and comb_counts.get(2, 0) >= 3):



                # 6-2 turns challenging when Moon (2) is overloaded (222+) & negative



                new_inaus_yogas.append({



                    "title": {"en": "6-2 Emotional Sensitivity (222+)", "hi": "6-2 भावनात्मक संवेदनशीलता", "gu": "6-2 ભાવનાત્મક સંવેદનશીલતા", "kn": '6-2 ಭಾವನಾತ್ಮಕ ಸೂಕ್ಷ್ಮತೆ (222+)', "mr": '६-२ भावनिक संवेदनशीलता (२२२+)'}[lang],



                    "desc": {"en": "Venus + overloaded Moon (222+) can cause emotional over-attachment, moodiness, or domestic friction.", "hi": "शुक्र + अधिक चंद्र (222+) से भावनात्मक अस्थिरता और घरेलू संवेदनशीलता बढ़ सकती है।", "gu": "શુક્ર + વધુ ચંદ્ર (222+) થી ભાવનાત્મક અસ્થિરતા અને ઘરેલું સંવેદનશીલતા વધી શકે છે.", "kn": 'ಶುಕ್ರ + ಓವರ್\u200cಲೋಡ್ ಮಾಡಿದ ಚಂದ್ರ (222+) ಭಾವನಾತ್ಮಕ ಅತಿಯಾದ ಬಾಂಧವ್ಯ, ಚಿತ್ತಸ್ಥಿತಿ ಅಥವಾ ದೇಶೀಯ ಘರ್ಷಣೆಗೆ ಕಾರಣವಾಗಬಹುದು.', "mr": 'शुक्र + अतिभारित चंद्र (222+) भावनिक अति-संलग्नता, मूडनेस किंवा घरगुती घर्षण होऊ शकते.'}[lang] + ynote,



                    "remedy": "",



                    "power": yp,



                    "level": ylvl,



                })



                continue



            entry = {"title": title_map[lang], "desc": desc_map[lang] + ynote, "remedy": "", "power": yp, "level": ylvl}



            if is_good:



                new_aus_yogas.append(entry)



            else:



                new_inaus_yogas.append(entry)







        # Also flag extreme transit amplification (e.g., 222+ or 1111+) caused by MD/AD



        for n in md_ad_unique:



            if comb_counts.get(n, 0) >= 3:



                yp, ylvl, ynote = _yoga_power_meta([n])



                new_inaus_yogas.append({



                    "title": {"en": f"Amplified {str(n)*comb_counts[n]} Energy", "hi": f"तीव्र {str(n)*comb_counts[n]} प्रभाव", "gu": f"તીવ્ર {str(n)*comb_counts[n]} પ્રભાવ", "kn": f"ವರ್ಧಿತ {str(n)*comb_counts[n]} ಶಕ್ತಿ", "mr": f"विस्तारित {str(n)*comb_counts[n]} ऊर्जा"}[lang],



                    "desc": {"en": f"MD/AD pushes Number {n} ({PLANET_INFO[n][lang]['planet']}) to {comb_counts[n]}x repetition — avoid excess of this planet's traits.", "hi": f"MD/AD से अंक {n} की {comb_counts[n]} बार आवृत्ति — संतुलन बनाए रखें।", "gu": f"MD/AD થી અંક {n} ની {comb_counts[n]} વખત આવૃત્તિ — સંતુલન જાળવવું.", "kn": f"MD/AD ಸಂಖ್ಯೆ {n} ( {PLANET_INFO[n][lang]['planet']} ) ಅನ್ನು {comb_counts[n]} x ಪುನರಾವರ್ತನೆಗೆ ತಳ್ಳುತ್ತದೆ - ಈ ಗ್ರಹದ ಗುಣಲಕ್ಷಣಗಳ ಹೆಚ್ಚಿನದನ್ನು ತಪ್ಪಿಸಿ.", "mr": f"MD/AD संख्या {n} ( {PLANET_INFO[n][lang]['planet']} ) ला {comb_counts[n]} x पुनरावृत्तीवर ढकलते — या ग्रहाच्या वैशिष्ट्यांचा जास्त प्रमाणात वापर टाळा."}[lang] + ynote,



                    "remedy": "",



                    "power": yp,



                    "level": ylvl,



                })







        new_aus_yogas.sort(key=lambda y: -y["power"])



        new_inaus_yogas.sort(key=lambda y: -y["power"])







        GOOD_HINTS = {



            1: {"en": "Leadership/Career", "hi": "नेतृत्व/करियर", "gu": "નેતૃત્વ/કરિયર", "kn": 'ನಾಯಕತ್ವ/ವೃತ್ತಿ', "mr": 'नेतृत्व/करिअर'},



            2: {"en": "Peace/Intuition", "hi": "शांति/संबंध", "gu": "શાંતિ/સંબંધ", "kn": 'ಶಾಂತಿ / ಅಂತಃಪ್ರಜ್ಞೆ', "mr": 'शांतता/अंतर्ज्ञान'},



            3: {"en": "Wisdom/Growth", "hi": "ज्ञान/वृद्धि", "gu": "જ્ઞાન/વૃદ્ધિ", "kn": 'ಬುದ್ಧಿವಂತಿಕೆ/ಬೆಳವಣಿಗೆ', "mr": 'शहाणपण/वाढ'},



            4: {"en": "Hard Work/Tech", "hi": "मेहनत/तकनीक", "gu": "મહેનત/ટેકનિક", "kn": 'ಹಾರ್ಡ್ ವರ್ಕ್/ಟೆಕ್', "mr": 'कठोर परिश्रम/टेक'},



            5: {"en": "Business/Cashflow", "hi": "व्यापार/धन", "gu": "વેપાર/ધન", "kn": 'ವ್ಯಾಪಾರ/ನಗದು ಹರಿವು', "mr": 'व्यवसाय/रोख प्रवाह'},



            6: {"en": "Luxury/Family", "hi": "सुख/परिवार", "gu": "સુખ/પરિવાર", "kn": 'ಐಷಾರಾಮಿ/ಕುಟುಂಬ', "mr": 'लक्झरी/कुटुंब'},



            7: {"en": "Spiritual/Research", "hi": "अध्यात्म/शोध", "gu": "અધ્યાત્મ/સંશોધન", "kn": 'ಆಧ್ಯಾತ್ಮಿಕ/ಸಂಶೋಧನೆ', "mr": 'अध्यात्मिक/संशोधन'},



            8: {"en": "Assets/Authority", "hi": "संपत्ति/अधिकार", "gu": "મિલકત/સત્તા", "kn": 'ಸ್ವತ್ತುಗಳು/ಪ್ರಾಧಿಕಾರ', "mr": 'मालमत्ता/अधिकारी'},



            9: {"en": "Courage/Action", "hi": "साहस/ऊर्जा", "gu": "સાહસ/ઊર્જા", "kn": 'ಧೈರ್ಯ/ಆಕ್ಷನ್', "mr": 'धैर्य/कृती'},



        }



        BAD_HINTS = {



            1: {"en": "Ego/Overwork", "hi": "अहंकार/तनाव", "gu": "અહંકાર/તણાવ", "kn": 'ಅಹಂ / ಅತಿಯಾದ ಕೆಲಸ', "mr": 'अहंकार / जास्त काम'},



            2: {"en": "Mood/Overthinking", "hi": "भावनात्मक उतार", "gu": "ભાવનાત્મક તણાવ", "kn": 'ಮೂಡ್ / ಅತಿಯಾಗಿ ಯೋಚಿಸುವುದು', "mr": 'मूड/अतिविचार'},



            3: {"en": "Overspending/Ego", "hi": "अतिव्यय/दिखावा", "gu": "વધુ ખર્ચ", "kn": 'ಅತಿಯಾದ ಖರ್ಚು/ಅಹಂಕಾರ', "mr": 'जादा खर्च/अहंकार'},



            4: {"en": "Sudden Hurdles", "hi": "अचानक बाधा", "gu": "અચાનક અવરોધ", "kn": 'ಹಠಾತ್ ಅಡಚಣೆಗಳು', "mr": 'अचानक अडथळे'},



            5: {"en": "Restlessness", "hi": "अस्थिरता", "gu": "અસ્થિરતા", "kn": 'ಚಡಪಡಿಕೆ', "mr": 'अस्वस्थता'},



            6: {"en": "Domestic Friction", "hi": "घरेलू मतभेद", "gu": "ઘરેલું મતભેદ", "kn": 'ದೇಶೀಯ ಘರ್ಷಣೆ', "mr": 'घरगुती घर्षण'},



            7: {"en": "Isolation/Doubt", "hi": "भ्रम/एकांत", "gu": "ભ્રમ/ચિંતા", "kn": 'ಪ್ರತ್ಯೇಕತೆ/ಅನುಮಾನ', "mr": 'अलगाव/शंका'},



            8: {"en": "Delays/Pressure", "hi": "देरी/दबाव", "gu": "વિલંબ/દબાણ", "kn": 'ವಿಳಂಬಗಳು/ಒತ್ತಡ', "mr": 'विलंब/दबाव'},



            9: {"en": "Anger/Disputes", "hi": "क्रोध/विवाद", "gu": "ગુસ્સો/વિવાદ", "kn": 'ಕೋಪ/ವಿವಾದಗಳು', "mr": 'राग/विवाद'},



        }







        good_tags = [f"★ {y['title']} ({y['power']}%)" for y in new_aus_yogas[:2]]



        for n in md_ad_unique:



            if n in pos_nums:



                good_tags.append(f"+{n} {GOOD_HINTS[n][lang]} ({yr_power['weights'].get(n, 0)}%)")



        if assets[0] != "none":



            good_tags.append({"en": "Property", "hi": "संपत्ति", "gu": "મિલકત", "kn": 'ಆಸ್ತಿ', "mr": 'मालमत्ता'}[lang])



        if travel[0] != "none":



            good_tags.append({"en": "Travel", "hi": "यात्रा", "gu": "પ્રવાસ", "kn": 'ಪ್ರಯಾಣ', "mr": 'प्रवास'}[lang])



        good_summary = ", ".join(good_tags[:3]) if good_tags else {"en": "Neutral transit — focus on routine", "hi": "सामान्य गोचर वर्ष", "gu": "સામાન્ય ગોચર વર્ષ", "kn": 'ತಟಸ್ಥ ಸಾರಿಗೆ - ದಿನಚರಿಯ ಮೇಲೆ ಕೇಂದ್ರೀಕರಿಸಿ', "mr": 'तटस्थ पारगमन - नित्यक्रमावर लक्ष केंद्रित करा'}[lang]







        bad_tags = [f"⚠ {y['title']} ({y['power']}%)" for y in new_inaus_yogas[:2]]



        for n in md_ad_unique:



            if n in neg_nums:



                bad_tags.append(f"-{n} {BAD_HINTS[n][lang]} ({yr_power['weights'].get(n, 0)}%)")



        if disputes[0] != "none":



            bad_tags.append({"en": "Disputes", "hi": "विवाद", "gu": "વિવાદ", "kn": 'ವಿವಾದಗಳು', "mr": 'वाद'}[lang])



        if health[0] != "none":



            bad_tags.append({"en": f"Health ({health[1]})", "hi": f"स्वास्थ्य ({health[1]})", "gu": f"સ્વાસ્થ્ય ({health[1]})", "kn": f"ಆರೋಗ್ಯ ( {health[1]} )", "mr": f"आरोग्य ( {health[1]} )"}[lang])



        bad_summary = ", ".join(bad_tags[:3]) if bad_tags else {"en": "Smooth & balanced MD/AD", "hi": "संतुलित एवं शांत MD/AD", "gu": "સંતુલિત અને શાંત MD/AD", "kn": 'ಸ್ಮೂತ್ ಮತ್ತು ಸಮತೋಲಿತ MD/AD', "mr": 'गुळगुळीत आणि संतुलित MD/AD'}[lang]







        result.append({



            **row,



            "cells": cells,



            "money": money,



            "assets": assets,



            "travel": travel,



            "disputes": disputes,



            "health": health,



            "good_summary": good_summary,



            "bad_summary": bad_summary,



            "good_items": good_items,



            "bad_items": bad_items,



            "new_aus_yogas": new_aus_yogas,



            "new_inaus_yogas": new_inaus_yogas,



            "number_power": yr_power,



            "md_ad_impact": yr_md_ad_impact,



        })



    return result







def detect_active_yogas(counts: Dict[int, int], vibrations: Dict[int, str], lang: str) -> Dict[str, Any]:



    """



    Identifies all active Auspicious Yogas (Shubh Yogas) and



    Inauspicious Yogas / Doshas (Ashubh Yogas with remedies) in the chart.



    """



    auspicious = []



    inauspicious = []



    



    # ---------------- 1. Auspicious Yogas Detection ----------------



    # Check 3-1-9, 1-7-8, 6-5 Raj Yog first



    has_319 = all(counts.get(n, 0) > 0 for n in [3, 1, 9])



    has_178 = all(counts.get(n, 0) > 0 for n in [1, 7, 8])



    has_65 = all(counts.get(n, 0) > 0 for n in [6, 5])



    



    if has_319 or has_178 or has_65:



        name_map = {



            "en": "Imperial Raj Yog (Supreme Sovereign Grace)",



            "hi": "साम्राज्य राजयोग (सर्वोच्च ग्रहीय कृपा एवं सत्ता)",



            "gu": "સામ્રાજ્ય રાજયોગ (સર્વોચ્ચ ગ્રહીય કૃપા અને સત્તા)",

            "kn": 'ಇಂಪೀರಿಯಲ್ ರಾಜ್ ಯೋಗ್ (ಸರ್ವೋಚ್ಚ ಸಾರ್ವಭೌಮ ಅನುಗ್ರಹ)',
            "mr": 'शाही राजयोग (सर्वोच्च सार्वभौम कृपा)'



        }



        tag_map = {



            "en": "Imperial Sovereignty • Supreme Auspiciousness",



            "hi": "राजयोग संप्रभुता • सर्वोच्च शुभता",



            "gu": "રાજયોગ સાર્વભૌમત્વ • સર્વોચ્ચ શુભતા",

            "kn": 'ಸಾಮ್ರಾಜ್ಯಶಾಹಿ ಸಾರ್ವಭೌಮತ್ವ • ಸರ್ವೋಚ್ಚ ಮಂಗಳಕರ',
            "mr": 'शाही सार्वभौमत्व • सर्वोच्च शुभता'



        }



        desc_map = {



            "en": "Rare Imperial Raj Yog alignment grants elevated societal honor, unyielding administrative authority, and immense luxury during favorable Dasha cycles.",



            "hi": "जन्म चक्र में राजयोग का निर्माण जातक को समाज में सर्वोच्च मान-सम्मान, प्रशासनिक अधिकार और अनुकूल दशाओं में असीम ऐश्वर्य व वैभव प्रदान करता है।",



            "gu": "જન્મ કુંડળીમાં રાજયોગનું નિર્માણ જાતકને સમાજમાં ઉચ્ચ મોભો, વહીવટી સત્તા અને સાનુકૂળ દશાઓમાં ભવ્ય ઐશ્વર્ય તથા સંપત્તિ પ્રદાન કરે છે.",

            "kn": 'ಅಪರೂಪದ ಇಂಪೀರಿಯಲ್ ರಾಜ್ ಯೋಗ್ ಜೋಡಣೆಯು ಉನ್ನತ ಸಾಮಾಜಿಕ ಗೌರವ, ಮಣಿಯದ ಆಡಳಿತಾತ್ಮಕ ಅಧಿಕಾರ ಮತ್ತು ಅನುಕೂಲಕರ ದಶಾ ಚಕ್ರಗಳಲ್ಲಿ ಅಪಾರ ಐಷಾರಾಮಿಗಳನ್ನು ನೀಡುತ್ತದೆ.',
            "mr": 'दुर्मिळ इम्पीरियल राज योग संरेखन उन्नत सामाजिक सन्मान, अथक प्रशासकीय अधिकार आणि अनुकूल दशा चक्रादरम्यान प्रचंड लक्झरी प्रदान करते.'



        }



        auspicious.append({



            "id": "raj_yog",



            "name": name_map.get(lang, name_map["en"]),



            "tag": tag_map.get(lang, tag_map["en"]),



            "desc": desc_map.get(lang, desc_map["en"]),



            "numbers": [1, 8] if has_178 else ([3, 1, 9] if has_319 else [6, 5]),



            "category": "auspicious"



        })







    # Check all Auspicious Yogas



    for yoga_id, yoga in AUSPICIOUS_YOGAS_DEFINITIONS.items():



        req_numbers = yoga["numbers"]



        is_present = all(counts.get(n, 0) > 0 for n in req_numbers)



        if not is_present:



            continue



            



        # Additional absence conditions for specific pairs based on course texts



        if yoga_id == "combination_1_7" and counts.get(8, 0) > 0:



            continue



        if yoga_id == "combination_3_1" and counts.get(9, 0) > 0:



            continue



        if yoga_id == "combination_1_2" and (counts.get(6, 0) > 0 or counts.get(3, 0) > 0):



            continue



        if yoga_id == "combination_9_5" and counts.get(4, 0) > 0:



            continue



        if yoga_id == "combination_6_7" and counts.get(5, 0) > 0:



            continue



        if yoga_id == "combination_6_2" and counts.get(3, 0) > 0:



            continue



            



        tags = [yoga["tag"].get(lang, yoga["tag"]["en"])]



        constituent_vibes = [vibrations.get(n, "+") for n in req_numbers]



        if all(v == "+" for v in constituent_vibes):



            tags.append("Superior (+)" if lang == "en" else ("श्रेष्ठ (+)" if lang == "hi" else "શ્રેષ્ઠ (+)"))



        elif any(v == "-" for v in constituent_vibes):



            tags.append("Mixed Vibrations" if lang == "en" else ("मिश्रित ऊर्जा" if lang == "hi" else "મિશ્રિત ઉર્જા"))



            



        auspicious.append({



            "id": yoga_id,



            "name": yoga["name"].get(lang, yoga["name"]["en"]),



            "tag": " • ".join(tags),



            "desc": yoga["desc"].get(lang, yoga["desc"]["en"]),



            "numbers": req_numbers,



            "category": "auspicious"



        })







    # ---------------- 2. Inauspicious Yogas (Doshas) Detection ----------------



    # 1. Bandhan Yog (9-4 with missing 5)



    if counts.get(9, 0) > 0 and counts.get(4, 0) > 0 and counts.get(5, 0) == 0:



        c4 = counts.get(4, 0)



        c9 = counts.get(9, 0)



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["bandhan_yog_94"]



        desc = item["desc"].get(lang, item["desc"]["en"])



        if c4 % 2 == 0:



            desc += " [Even 4s active: negative effects diminished; recovery and relief are swift.]" if lang == "en" else (" [सम संख्या में 4 (44) होने से दोष का प्रभाव काफी कम होता है और राहत शीघ्र मिलती है।]" if lang == "hi" else " [બેવડા 4 (44) હોવાથી દોષની અસર ઘટે છે અને મુક્તિ ઝડપથી મળે છે.]")



        elif c9 >= 2:



            desc += " [Double 9 active: anger and legal risks are aggravated.]" if lang == "en" else (" [दोहरा 9 होने से मंगल कमजोर होकर उग्रता व संकट को बढ़ाता है।]" if lang == "hi" else " [બેવડો 9 હોવાથી ગુસ્સો અને કાનૂની જોખમ વધે છે.]")



        inauspicious.append({



            "id": "bandhan_yog_94",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": desc,



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [9, 4],



            "category": "inauspicious"



        })







    # 2. Bandhan Yog (5-4 with missing 9)



    if counts.get(5, 0) > 0 and counts.get(4, 0) > 0 and counts.get(9, 0) == 0:



        c4 = counts.get(4, 0)



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["bandhan_yog_54"]



        desc = item["desc"].get(lang, item["desc"]["en"])



        if c4 % 2 == 0:



            desc += " [Even 4s present: dispute intensity reduced.]" if lang == "en" else (" [सम संख्या 4 (44) होने से विवाद का प्रभाव कम होता है।]" if lang == "hi" else " [બેવડા 4 થી વિવાદની અસર ઓછી રહે છે.]")



        inauspicious.append({



            "id": "bandhan_yog_54",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": desc,



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [5, 4],



            "category": "inauspicious"



        })







    # 3. Apaman Yog (1-8 with missing 7)



    if counts.get(1, 0) > 0 and counts.get(8, 0) > 0 and counts.get(7, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["apaman_yog_18"]



        inauspicious.append({



            "id": "apaman_yog_18",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [1, 8],



            "category": "inauspicious"



        })







    # 4. Vish Yog (2-8 with missing 4)



    if counts.get(2, 0) > 0 and counts.get(8, 0) > 0 and counts.get(4, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["vish_yog_28"]



        desc = item["desc"].get(lang, item["desc"]["en"])



        if counts.get(8, 0) >= 2:



            desc += " [Double 8 (88) present: emotional resilience improves substantially.]" if lang == "en" else (" [दोहरा 8 (88) उपस्थित होने से मानसिक दृढ़ता में सुधार होता है।]" if lang == "hi" else " [બેવડો 8 (88) હોવાથી માનસિક મનોબળ સુધરે છે.]")



        inauspicious.append({



            "id": "vish_yog_28",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": desc,



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [2, 8],



            "category": "inauspicious"



        })







    # 5. Hava Mahal Yog (8-4 with missing 2)



    if counts.get(8, 0) > 0 and counts.get(4, 0) > 0 and counts.get(2, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["hava_mahal_84"]



        inauspicious.append({



            "id": "hava_mahal_84",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [8, 4],



            "category": "inauspicious"



        })







    # 6. Plastic Love Yog (7-5 with missing 6)



    if counts.get(7, 0) > 0 and counts.get(5, 0) > 0 and counts.get(6, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["plastic_love_75"]



        inauspicious.append({



            "id": "plastic_love_75",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [7, 5],



            "category": "inauspicious"



        })







    # 7. Agni Sangharsh (1-9 with missing 3)



    if counts.get(1, 0) > 0 and counts.get(9, 0) > 0 and counts.get(3, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["agni_sangharsh_19"]



        inauspicious.append({



            "id": "agni_sangharsh_19",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [1, 9],



            "category": "inauspicious"



        })







    # 8. Kalaha Yog (66 with 2)



    if counts.get(6, 0) >= 2 and counts.get(2, 0) == 1:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["kalaha_yog_66_2"]



        inauspicious.append({



            "id": "kalaha_yog_66_2",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [6, 2],



            "category": "inauspicious"



        })







    # 9. Slow Mind Yog (99 with 5, missing 4)



    if counts.get(9, 0) >= 2 and counts.get(5, 0) == 1 and counts.get(4, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["slow_mind_99_5"]



        inauspicious.append({



            "id": "slow_mind_99_5",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [9, 5],



            "category": "inauspicious"



        })







    # 10. Hyper-Mercury Ati-Chaturya (Multiple 5s with 9, missing 4)



    if counts.get(5, 0) >= 2 and counts.get(9, 0) >= 1 and counts.get(4, 0) == 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["chaturya_fraud_55_9"]



        inauspicious.append({



            "id": "chaturya_fraud_55_9",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": item["desc"].get(lang, item["desc"]["en"]),



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [5, 9],



            "category": "inauspicious"



        })







    # 11. Action Plane Turbulence (2-8-4 all present)



    if counts.get(2, 0) > 0 and counts.get(8, 0) > 0 and counts.get(4, 0) > 0:



        item = INAUSPICIOUS_YOGAS_DEFINITIONS["turbulence_plane_284"]



        desc = item["desc"].get(lang, item["desc"]["en"])



        if counts.get(4, 0) >= 2 or counts.get(8, 0) >= 2:



            desc += " [Double 4 or 8 present: significantly cushions the volatility.]" if lang == "en" else (" [दोहरा 4 या 8 उपस्थित होने से उतार-चढ़ाव काफी हद तक शांत होता है।]" if lang == "hi" else " [બેવડો 4 કે 8 હોવાથી ઉતાર-ચઢાવ ઘણો અંકુશમાં રહે છે.]")



        inauspicious.append({



            "id": "turbulence_plane_284",



            "name": item["name"].get(lang, item["name"]["en"]),



            "tag": item["tag"].get(lang, item["tag"]["en"]),



            "desc": desc,



            "remedy": item["remedy"].get(lang, item["remedy"]["en"]),



            "numbers": [2, 8, 4],



            "category": "inauspicious"



        })







    all_yogas = auspicious + inauspicious



    return {



        "auspicious": auspicious,



        "inauspicious": inauspicious,



        "all": all_yogas



    }







def generate_life_predictions(



    bn: int, dn: int, counts: Dict[int, int], vibrations: Dict[int, str],



    active_yogas: List[Dict[str, Any]], active_md: int, active_ad: int, lang: str



) -> Dict[str, Dict[str, Any]]:



    """



    Generates domain-specific predictions for:



    1. Finance & Wealth



    2. Property & Real Estate



    3. Vehicles



    4. Education & Intellectual Strengths



    5. Travel & Foreign Settlement



    6. Litigation, Disputes & Court Cases



    7. Marriage, Harmony & Relationships



    8. Health & Physical Well-being



    """



    preds = {}



    



    # ---------------- 1. Finance & Wealth ----------------



    # Standard of living (+1, +5, +8, DN 6)



    sol_score = 0



    if vibrations.get(1) == "+": sol_score += 1



    if vibrations.get(5) == "+": sol_score += 1



    if vibrations.get(8) == "+": sol_score += 1



    if dn == 6: sol_score += 1



    



    # MD/AD beneficial check: +3, +5, +6, +8



    is_beneficial_dasha = active_md in [3, 5, 6, 8] or active_ad in [3, 5, 6, 8]



    is_challenging_dasha = active_md in [4, 8, 9] and vibrations.get(active_md) == "-"



    



    if lang == "hi":



        fin_tier = "उत्कृष्ट (उच्चतम जीवन स्तर)" if sol_score >= 2 else ("मध्यम एवं प्रगतिशील" if sol_score == 1 else "परिश्रम साध्य एवं संतुलित")



        fin_desc = f"आपके वैदिक चक्र में मानक जीवन स्तर का स्तर {fin_tier} है। "



        if is_beneficial_dasha:



            fin_desc += f"वर्तमान में सक्रिय दशा चक्र (महादशा {active_md} एवं अंतर्दशा {active_ad}) धन संचय, नए व्यापारिक अनुबंध और वित्तीय स्थिरता के लिए अत्यंत अनुकूल है। "



        else:



            fin_desc += f"वर्तमान समय में वित्तीय निवेशों में सतर्कता बरतें; अचानक किए गए सट्टेबाजी या जोखिम भरे निवेश से बचें। "



        if counts.get(8, 0) >= 2 and vibrations.get(8) == "+":



            fin_desc += "अंक 8 की दोहरी उपस्थिति (88) अचल संपत्ति, दीर्घकालिक निवेश और विशाल वित्तीय साम्राज्य निर्माण का सशक्त संकेत देती है।"



        elif counts.get(2, 0) >= 1:



            fin_desc += "अंक 2 की उपस्थिति के कारण तरल धन के प्रवाह में उतार-चढ़ाव संभव है; नियमित बचत की आदत बनाए रखें।"



    elif lang == "gu":



        fin_tier = "ઉત્કૃષ્ટ (ઉચ્ચ જીવનધોરણ)" if sol_score >= 2 else ("મધ્યમ અને પ્રગતિશીલ" if sol_score == 1 else "પરિશ્રમ આધારિત અને સંતુલિત")



        fin_desc = f"આપના વૈદિક ચક્ર મુજબ જીવનધોરણનું સ્તર {fin_tier} છે. "



        if is_beneficial_dasha:



            fin_desc += f"હાલમાં સક્રિય દશા ચક્ર (મહાદશા {active_md} અને અંતર્દશા {active_ad}) નાણાકીય બચત, વેપાર વૃદ્ધિ અને આર્થિક મજબૂતી માટે ખૂબ શુભ છે. "



        else:



            fin_desc += f"હાલના સમયમાં નાણાકીય રોકાણોમાં સાવચેતી રાખવી; સટ્ટાકીય કે ઉતાવળા જોખમી રોકાણોથી દૂર રહેવું. "



        if counts.get(8, 0) >= 2 and vibrations.get(8) == "+":



            fin_desc += "અંક 8 ની બેવડી હાજરી (88) સ્થાવર મિલકતો, દીર્ઘકાલીન રોકાણ અને વિરાટ આર્થિક સામ્રાજ્ય નિર્માણની મજબૂત સંભાવના દર્શાવે છે."



        elif counts.get(2, 0) >= 1:



            fin_desc += "અંક 2 ની હાજરીને કારણે રોકડ નાણાંના પ્રવાહમાં વધ-ઘટ થઈ શકે છે; નિયમિત બચત કરવાની ટેવ પાડવી."



    else:



        fin_tier = "High (Affluent Standard of Living)" if sol_score >= 2 else ("Moderate & Progressive" if sol_score == 1 else "Labor-Driven & Balanced")



        fin_desc = f"Your Vedic chart reflects a financial lifestyle baseline of: {fin_tier}. "



        if is_beneficial_dasha:



            fin_desc += f"Currently active Dasha periods (MD {active_md} and AD {active_ad}) strongly favor wealth creation, lucrative business expansion, and liquidity. "



        else:



            fin_desc += f"Exercise disciplined prudence in capital investments during the current phase; avoid uncalculated speculations. "



        if counts.get(8, 0) >= 2 and vibrations.get(8) == "+":



            fin_desc += "The double activation of Number 8 (88) creates tremendous potential for immovable assets, industrial growth, and generational wealth."



        elif counts.get(2, 0) >= 1:



            fin_desc += "Presence of Number 2 indicates fluctuating cash liquidity; maintaining automated conservative savings is highly advised."







    preds["finance"] = {



        "title": UI_TEXT[lang]["pred_finance"],



        "tier": fin_tier,



        "desc": fin_desc



    }



    



    # ---------------- 2. Property & Real Estate ----------------



    has_pos_1 = vibrations.get(1) == "+"



    has_pos_8 = vibrations.get(8) == "+"



    has_neg_1 = vibrations.get(1) == "-"



    prop_favorable_now = (active_md in [1, 5, 6, 8] or active_ad in [1, 5, 4, 8])



    



    if lang == "hi":



        prop_status = "अत्यधिक प्रबल (भूमि-भवन सुख)" if (has_pos_1 or has_pos_8) else "परिश्रम उपरांत मध्यम योग"



        prop_desc = f"संपत्ति अर्जन का योग: {prop_status}। "



        if has_pos_8:



            prop_desc += "अंक 8 की शुभ ऊर्जा आपको स्वतंत्र भूखंड, मकान अथवा व्यावसायिक संपत्ति का स्थायी स्वामित्व प्रदान करती है। "



        if has_neg_1:



            prop_desc += "चार्ट में -1 स्पंदन होने के कारण संपत्ति क्रय करते समय जीवनसाथी या माता के संयुक्त नाम पर रजिस्ट्री कराना अति शुभ व निर्विवाद रहेगा। "



        if prop_favorable_now:



            prop_desc += f"वर्तमान दशा चक्र (MD {active_md} / AD {active_ad}) नई संपत्ति के क्रय अथवा निर्माण कार्य प्रारंभ करने हेतु अत्यंत अनुकूल समय है।"



    elif lang == "gu":



        prop_status = "અત્યંત પ્રબળ (જમીન-મકાન સુખ)" if (has_pos_1 or has_pos_8) else "પરિશ્રમ બાદ મધ્યમ યોગ"



        prop_desc = f"મિલકત પ્રાપ્તિનો યોગ: {prop_status}. "



        if has_pos_8:



            prop_desc += "અંક 8 ની શુભ ઊર્જા આપને સ્વતંત્ર પ્લોટ, મકાન કે કોમર્શિયલ મિલકતનું કાયમી માલિકીપણું આપે છે. "



        if has_neg_1:



            prop_desc += "કુંડળીમાં -1 સ્પંદન હોવાથી મિલકત ખરીદતી વખતે પત્ની કે માતાના સંયુક્ત નામે દસ્તાવેજ કરવો જેથી કૌટુંબિક વિવાદો ટળે. "



        if prop_favorable_now:



            prop_desc += f"હાલનું દશા ચક્ર (MD {active_md} / AD {active_ad}) નવું મકાન ખરીદવા કે બાંધકામ શરૂ કરવા માટે ઉત્તમ તક પૂરી પાડે છે."



    else:



        prop_status = "Highly Favorable (Strong Real Estate Potential)" if (has_pos_1 or has_pos_8) else "Moderate (Requires Sustained Effort)"



        prop_desc = f"Real Estate Acquisition Potential: {prop_status}. "



        if has_pos_8:



            prop_desc += "Auspicious activation of Number 8 grants enduring mastery over land, commercial spaces, and residential assets. "



        if has_neg_1:



            prop_desc += "Due to -1 vibration, purchasing properties in joint ownership with your spouse or mother is recommended to avoid unnecessary disputes. "



        if prop_favorable_now:



            prop_desc += f"The currently active Dasha cycle (MD {active_md} / AD {active_ad}) marks a prime window for acquiring property or initiating construction."







    preds["property"] = {



        "title": UI_TEXT[lang]["pred_property"],



        "status": prop_status,



        "desc": prop_desc



    }



    



    # ---------------- 3. Vehicle Acquisition ----------------



    has_6 = counts.get(6, 0) > 0



    has_4 = counts.get(4, 0) > 0



    veh_active_now = active_md in [6, 4, 5] or active_ad in [6, 4, 5]



    



    if lang == "hi":



        veh_desc = "शुक्र (6) और राहु (4) वाहन सुख के प्रमुख कारक हैं। "



        if veh_active_now:



            veh_desc += f"वर्तमान दशा चक्र (MD {active_md} / AD {active_ad}) नए वाहन के क्रय और उन्नयन (अपग्रेड) के लिए बहुत शुभ है। "



        else:



            veh_desc += "वाहन क्रय करते समय अपनी शुभ संख्या (5, 6 या 1) के कुल योग वाली वाहन नंबर प्लेट का चयन करें। "



        veh_desc += "वाहन चलाते समय गति नियंत्रण रखें और गति में अचानक ब्रेक या उतावलेपन से बचें।"



    elif lang == "gu":



        veh_desc = "શુક્ર (6) અને રાહુ (4) વાહન સુખના મુખ્ય કારક છે. "



        if veh_active_now:



            veh_desc += f"હાલનું દશા ચક્ર (MD {active_md} / AD {active_ad}) નવું વાહન ખરીદવા અને અપગ્રેડ કરવા માટે ખૂબ અનુકૂળ સમય છે. "



        else:



            veh_desc += "વાહન ખરીદતી વખતે આપના અનુકૂળ અંકો (5, 6 અથવા 1) ના સરવાળાવાળી નંબર પ્લેટ પસંદ કરવી હિતાવહ છે. "



        veh_desc += "વાહન ચલાવતી વખતે અતિ-ઝડપ ટાળવી અને ટ્રાફિક નિયમોનું ચુસ્ત પાલન કરવું."



    else:



        veh_desc = "Venus (6) and Rahu (4) are prime catalysts for automobile acquisition. "



        if veh_active_now:



            veh_desc += f"The current Dasha period (MD {active_md} / AD {active_ad}) represents an auspicious window for purchasing or upgrading personal vehicles. "



        else:



            veh_desc += "When registering a new vehicle, choose a license plate number whose digits sum to your friendly numbers (5, 6, or 1). "



        veh_desc += "Maintain defensive driving discipline and avoid aggressive speeding."







    preds["vehicle"] = {



        "title": UI_TEXT[lang]["pred_vehicle"],



        "desc": veh_desc



    }



    



    # ---------------- 4. Education, Career & Profession (Always guided by Destiny Number) ----------------



    edu_prof = PROFESSIONS_INFO[dn][lang]



    if lang == "hi":



        edu_desc = f"करियर और व्यवसाय का मार्गदर्शन सदैव भाग्यांक {dn} (Destiny Number) पर आधारित होता है, क्योंकि भाग्यांक करियर व वित्त के लिए कभी नकारात्मक नहीं होता। आपकी बौद्धिक क्षमता में मूलांक {bn} की ऊर्जा भी सहायक है। सर्वाधिक अनुकूल करियर व व्यावसायिक क्षेत्र: {edu_prof}"



    elif lang == "gu":



        edu_desc = f"કરિયર અને વ્યવસાયનું માર્ગદર્શન હંમેશા ભાગ્યાંક {dn} (Destiny Number) પર આધારિત હોય છે, કારણ કે ભાગ્યાંક કરિયર અને નાણાં માટે ક્યારેય નકારાત્મક નથી. મૂળાંક {bn} તમારી વિચારશક્તિને ટેકો આપે છે. સૌથી યોગ્ય કરિયર અને વ્યવસાય ક્ષેત્રો: {edu_prof}"



    elif lang == "kn":

        edu_desc = f"Career & professional direction is always guided by Destiny Number {dn} (as Destiny Number is never negative for Career & Finance), supported by your Root Number {bn} mindset. Best aligned career & business fields: {edu_prof}"

    elif lang == "mr":
        edu_desc = f"करिअर आणि व्यावसायिक दिशा नेहमीच डेस्टिनी नंबर {dn} द्वारे मार्गदर्शन केले जाते (कारण डेस्टिनी नंबर करिअर आणि फायनान्ससाठी कधीही नकारात्मक नसतो), तुमच्या रूट क्रमांक {bn} मानसिकतेद्वारे समर्थित. सर्वोत्तम संरेखित करिअर आणि व्यवसाय क्षेत्र: {edu_prof}"
    else:



        edu_desc = f"Career & professional direction is always guided by Destiny Number {dn} (as Destiny Number is never negative for Career & Finance), supported by your Root Number {bn} mindset. Best aligned career & business fields: {edu_prof}"







    preds["education"] = {



        "title": UI_TEXT[lang]["pred_education"],



        "desc": edu_desc



    }



    



    # ---------------- 5. Travel & Foreign Settlement ----------------



    has_7 = counts.get(7, 0) > 0



    is_dn_7 = dn == 7



    travel_active_now = active_md in [7, 4, 5] or active_ad in [7, 4, 5]



    



    if lang == "hi":



        if is_dn_7:



            travel_desc = "भाग्यांक 7 होने के कारण आपका जीवन विदेश गमन, विदेशी व्यापार अथवा सुदूर स्थानों पर स्थायी निवास (पीआर/नागरिकता) के लिए अत्यधिक प्रबल है।"



        elif has_7:



            travel_desc = "अंक 7 की उपस्थिति विकसित देशों की आरामदायक व आध्यात्मिक विदेश यात्राओं का सशक्त योग बनाती है।"



        elif counts.get(4, 0) > 0:



            travel_desc = "अंक 4 की उपस्थिति व्यावसायिक व तकनीकी कारणों से विदेश या अन्य राज्यों में यात्राओं का योग बनाती है (प्रारंभ में कागजी अड़चनों के उपरांत सफलता)।"



        else:



            travel_desc = "सामान्य यात्राओं का योग है। विदेश यात्रा हेतु अनुकूल दशा (7, 4 या 5) के सक्रिय होने की प्रतीक्षा करें।"



        if travel_active_now:



            travel_desc += f" वर्तमान दशा चक्र (MD {active_md} / AD {active_ad}) लंबी दूरी की यात्राओं एवं स्थानांतरण के लिए सक्रिय है।"



    elif lang == "gu":



        if is_dn_7:



            travel_desc = "ભાગ્યાંક 7 હોવાના કારણે આપના જીવનમાં વિદેશ ગમન, વિદેશી વેપાર અથવા કાયમી વિદેશ વસવાટ (PR) ના ઉત્તમ યોગ છે."



        elif has_7:



            travel_desc = "અંક 7 ની હાજરી વિકસિત દેશોની આરામદાયક, ધંધાકીય કે આધ્યાત્મિક વિદેશ યાત્રાઓના પ્રબળ યોગ બનાવે છે."



        elif counts.get(4, 0) > 0:



            travel_desc = "અંક 4 ની હાજરી ટેકનિકલ અને વ્યવસાયિક કારણોસર વિદેશ પ્રવાસના યોગ દર્શાવે છે (શરૂઆતમાં કાગળિયાની સામાન્ય અડચણો બાદ સફળતા)."



        else:



            travel_desc = "સામાન્ય મુસાફરીના યોગ છે. વિશેષ વિદેશ ગમન માટે સાનુકૂળ દશા (7, 4 અથવા 5) ની સક્રિયતા આવશ્યક છે."



        if travel_active_now:



            travel_desc += f" હાલનું દશા ચક્ર (MD {active_md} / AD {active_ad}) લાંબા અંતરના પ્રવાસ અને સ્થળાંતર માટે સક્રિય છે."



    else:



        if is_dn_7:



            travel_desc = "Destiny Number 7 creates exceptionally strong prospects for international relocation, foreign PR/citizenship, and cross-border commercial success."



        elif has_7:



            travel_desc = "Presence of Number 7 indicates luxury journeys to developed countries, cultural research, and restorative spiritual travels."



        elif counts.get(4, 0) > 0:



            travel_desc = "Number 4 stimulates technical and business-driven overseas travel (achieved smoothly after initial documentation perseverance)."



        else:



            travel_desc = "Standard domestic and professional travel indicated. Long-distance global travel activates during periods of 7, 4, or 5."



        if travel_active_now:



            travel_desc += f" Currently active Dasha periods (MD {active_md} / AD {active_ad}) actively stimulate travel, relocations, or foreign linkages."







    preds["travel"] = {



        "title": UI_TEXT[lang]["pred_travel"],



        "desc": travel_desc



    }



    



    # ---------------- 6. Litigation, Disputes & Court Cases ----------------



    has_9_4 = counts.get(9, 0) > 0 and counts.get(4, 0) > 0



    has_5_4 = counts.get(5, 0) > 0 and counts.get(4, 0) > 0



    has_neg_6 = vibrations.get(6) == "-"



    has_stabilizer = vibrations.get(7) == "+" or vibrations.get(8) == "+"



    



    is_litigation_risk = (has_9_4 or has_5_4 or has_neg_6)



    



    if lang == "hi":



        if is_litigation_risk:



            lit_desc = "चार्ट में 9 और 4 अथवा 5 और 4 की उपस्थिति विवादों व कानूनी कागजी कार्यवाहियों में विशेष सावधानी का संकेत देती है। वैदिक नियम के अनुसार, जब यह संयोजन लगातार 2 वर्ष या अधिक समय तक दशा में सक्रिय रहता है, तभी न्यायालयीन विवाद उत्पन्न होता है। "



            if has_stabilizer:



                lit_desc += "सौभाग्य से, आपके चक्र में स्थिरक ग्रह प्रभाव (7/8) उपस्थित हैं जो अंततः कूटनीतिक समझौतों या निष्पक्ष न्याय के माध्यम से विजय दिलाते हैं।"



            else:



                lit_desc += "अस्पष्ट अनुबंधों पर हस्ताक्षर करने से बचें और किसी की जमानत देने से पूर्णतः दूर रहें।"



        else:



            lit_desc = "जन्म चक्र कानूनी मामलों में सुरक्षित व संतुलित है। किसी गंभीर अदालती विवाद की संभावना नगण्य है। अनुबंधों में पारदर्शिता बनाए रखें।"



    elif lang == "gu":



        if is_litigation_risk:



            lit_desc = "કુંડળીમાં 9 અને 4 અથવા 5 અને 4 ની હાજરી કાનૂની દસ્તાવેજો અને વિવાદોમાં સાવચેત રહેવાનો સંકેત આપે છે. વૈદિક નિયમ મુજબ જો આ યોગ સતત 2 કે વધુ વર્ષ સુધી દશામાં સક્રિય રહે તો જ કોર્ટ-કચેરીના વિવાદ બને છે. "



            if has_stabilizer:



                lit_desc += "સદનસીબે આપની કુંડળીમાં સ્થિરક અંકો (7/8) હાજર હોવાથી મધ્યસ્થી કે ધીરજપૂર્વક ન્યાય દ્વારા મામલો આપની તરફેણમાં થાળે પડે છે."



            else:



                lit_desc += "અસ્પષ્ટ કરારો પર સહી કરવાનું ટાળવું અને કોઈના જામીન બનવાથી દૂર રહેવું."



        else:



            lit_desc = "જન્મ ચક્ર કાનૂની બાબતોમાં સુરક્ષિત અને શાંતિપૂર્ણ છે. કોઈ ગંભીર કોર્ટ કેસ કે દાવાની શક્યતા નથી. પારદર્શક વ્યવહારો જાળવવા."



    else:



        if is_litigation_risk:



            lit_desc = "Presence of combinations like (9 & 4) or (5 & 4) counsels vigilance regarding legal agreements and partnership documentation. Per Vedic numerology, these trigger court proceedings only when active for 2+ consecutive years in Dasha cycles. "



            if has_stabilizer:



                lit_desc += "Fortunately, stabilizing numbers (+7 / +8) in your matrix act as anchors, facilitating out-of-court settlements or judicial exoneration."



            else:



                lit_desc += "Avoid signing ambiguously worded contracts and strictly refrain from standing surety or guarantor for third parties."



        else:



            lit_desc = "The birth grid is well-shielded against legal controversies. No persistent litigation indicators are observed. Maintain customary contractual transparency."







    preds["litigation"] = {



        "title": UI_TEXT[lang]["pred_litigation"],



        "desc": lit_desc



    }



    



    # ---------------- 7. Marriage, Harmony & Relationships ----------------



    if lang == "hi":



        rel_desc = "दांपत्य जीवन में सुख और सामंजस्य बनाए रखने हेतु खुले व पारदर्शी संवाद की आवश्यकता है। अहंकार (-1) या अत्यधिक कार्यव्यस्तता (-8) को वैवाहिक जीवन के आड़े न आने दें। जीवनसाथी की भावनाओं का सम्मान करने और शुक्रवार को उपहार देने से दांपत्य में मधुरता बनी रहेगी।"



    elif lang == "gu":



        rel_desc = "દામ્પત્ય જીવનમાં સુખ અને સંવાદિતા જાળવવા માટે ખુલ્લા અને પારદર્શક સંવાદની જરૂર છે. અહંકાર (-1) કે વધુ પડતા કામના બોજ (-8) ને લગ્નજીવન વચ્ચે ન આવવા દો. જીવનસાથીની લાગણીઓનું સન્માન કરવાથી અને શુક્રવારે ભેટ આપવાથી સંબંધોમાં મધુરતા જળવાશે."



    elif lang == "kn":

        rel_desc = "Domestic harmony thrives when ego assertions (-1) and excessive workaholism (-8) are consciously set aside at home. Cultivating open communication, appreciating your spouse's emotional perspective, and honoring Venus (6) safeguards mutual love and marital longevity."

    elif lang == "mr":
        rel_desc = 'जेव्हा अहंकार (-१) आणि अत्याधिक वर्कहोलिझम (-८) घरात जाणीवपूर्वक बाजूला ठेवला जातो तेव्हा घरगुती सुसंवाद वाढतो. मुक्त संवाद जोपासणे, तुमच्या जोडीदाराच्या भावनिक दृष्टीकोनाचे कौतुक करणे आणि शुक्राचा सन्मान करणे (6) परस्पर प्रेम आणि वैवाहिक दीर्घायुष्याचे रक्षण करते.'
    else:



        rel_desc = "Domestic harmony thrives when ego assertions (-1) and excessive workaholism (-8) are consciously set aside at home. Cultivating open communication, appreciating your spouse's emotional perspective, and honoring Venus (6) safeguards mutual love and marital longevity."







    preds["relationship"] = {



        "title": UI_TEXT[lang]["pred_relationship"],



        "desc": rel_desc



    }



    



    # ---------------- 8. Health & Vitality ----------------



    health_organs = {



        1: {"en": "Heart, eyes, blood pressure, vitality, headaches, spinal vertebrae.", "hi": "हृदय, नेत्र ज्योति, रक्तचाप, जीवन शक्ति, सिरदर्द एवं रीढ़ की हड्डी।", "gu": "હૃદય, આંખોનું તેજ, બ્લડ પ્રેશર, જીવનશક્તિ, માથાનો દુખાવો, કરોડરજ્જુ.", "kn": 'ಹೃದಯ, ಕಣ್ಣುಗಳು, ರಕ್ತದೊತ್ತಡ, ಹುರುಪು, ತಲೆನೋವು, ಬೆನ್ನುಮೂಳೆಯ ಕಶೇರುಖಂಡಗಳು.', "mr": 'हृदय, डोळे, रक्तदाब, चैतन्य, डोकेदुखी, पाठीच्या कशेरुका.'},



        2: {"en": "Stomach, digestive tracts, water retention, insomnia, mental anxiety.", "hi": "आमाशय (पेट), पाचन क्रिया, जल संतुलन, अनिद्रा, मानसिक चिंता व अवसाद।", "gu": "હોજરી, પાચનક્રિયા, જળ સંતુલન, અનિદ્રા, માનસિક ચિંતા અને મૂડ સ્વિંગ્સ.", "kn": 'ಹೊಟ್ಟೆ, ಜೀರ್ಣಾಂಗಗಳು, ನೀರಿನ ಧಾರಣ, ನಿದ್ರಾಹೀನತೆ, ಮಾನಸಿಕ ಆತಂಕ.', "mr": 'पोट, पचनसंस्था, पाणी टिकून राहणे, निद्रानाश, मानसिक चिंता.'},



        3: {"en": "Liver, gallbladder, arterial blood circulation, diabetes, cholesterol.", "hi": "यकृत (लिवर), पित्ताशय, धमनियों का रक्त प्रवाह, मधुमेह एवं कोलेस्ट्रॉल।", "gu": "લીવર, પિત્તાશય, લોહીનું ભ્રમણ, ડાયાબિટીસ અને કોલેસ્ટ્રોલ.", "kn": 'ಯಕೃತ್ತು, ಪಿತ್ತಕೋಶ, ಅಪಧಮನಿಯ ರಕ್ತ ಪರಿಚಲನೆ, ಮಧುಮೇಹ, ಕೊಲೆಸ್ಟ್ರಾಲ್.', "mr": 'यकृत, पित्ताशय, धमनी रक्त परिसंचरण, मधुमेह, कोलेस्ट्रॉल.'},



        4: {"en": "Sudden ailments, respiratory organs, knees, nervous tension, unexplained fatigue.", "hi": "अचानक होने वाले रोग, श्वसन तंत्र, घुटने, स्नायु तनाव व रहस्यमयी कमजोरी।", "gu": "અચાનક થતા રોગો, શ્વસનતંત્ર, ઢીંચણ, સ્નાયુબદ્ધ તણાવ અને અજાણી નબળાઈ.", "kn": 'ಹಠಾತ್ ಕಾಯಿಲೆಗಳು, ಉಸಿರಾಟದ ಅಂಗಗಳು, ಮೊಣಕಾಲುಗಳು, ನರಗಳ ಒತ್ತಡ, ವಿವರಿಸಲಾಗದ ಆಯಾಸ.', "mr": 'अचानक होणारे आजार, श्वसनाचे अवयव, गुडघे, चिंताग्रस्त ताण, अस्पष्ट थकवा.'},



        5: {"en": "Nervous system, speech organs, skin allergies, mental restlessness, stammering.", "hi": "तंत्रिका तंत्र, वाक् इंद्रियां, त्वचा संबंधी संवेदनशीलता, मानसिक चंचलता।", "gu": "ચેતાતંત્ર (નર્વસ સિસ્ટમ), વાણીના અંગો, ચામડીની એલર્જી, અજંપો.", "kn": 'ನರಮಂಡಲ, ಮಾತಿನ ಅಂಗಗಳು, ಚರ್ಮದ ಅಲರ್ಜಿಗಳು, ಮಾನಸಿಕ ಚಡಪಡಿಕೆ, ತೊದಲುವಿಕೆ.', "mr": 'मज्जासंस्था, बोलण्याचे अवयव, त्वचेची ऍलर्जी, मानसिक अस्वस्थता, स्तब्धता.'},



        6: {"en": "Kidneys, urinary tract, reproductive vitality, throat, throat vocal cords, diabetes.", "hi": "वृक्क (किडनी), मूत्र मार्ग, प्रजनन प्रणाली, गला, स्वर तंत्र एवं मधुमेह।", "gu": "કિડની, મૂત્રાશય, પ્રજનન તંત્ર, ગળું, વોકલ કોર્ડ્સ અને ડાયાબિટીસ.", "kn": 'ಮೂತ್ರಪಿಂಡಗಳು, ಮೂತ್ರನಾಳ, ಸಂತಾನೋತ್ಪತ್ತಿ ಹುರುಪು, ಗಂಟಲು, ಗಂಟಲು ಧ್ವನಿ ಹಗ್ಗಗಳು, ಮಧುಮೇಹ.', "mr": 'मूत्रपिंड, मूत्रमार्ग, पुनरुत्पादक जीवनशक्ती, घसा, घशातील स्वर, मधुमेह.'},



        7: {"en": "Skin allergies, psychic sensitivity, lymphatic circulation, unexplained fevers.", "hi": "त्वचा विकार, मानसिक संवेदनशीलता, लसिका तंत्र (लिम्फैटिक), अकारण थकान।", "gu": "ચામડીની તકલીફો, માનસિક સંવેદનશીલતા, લસિકા તંત્ર, અકારણ થાક.", "kn": 'ಚರ್ಮದ ಅಲರ್ಜಿಗಳು, ಅತೀಂದ್ರಿಯ ಸೂಕ್ಷ್ಮತೆ, ದುಗ್ಧರಸ ಪರಿಚಲನೆ, ವಿವರಿಸಲಾಗದ ಜ್ವರಗಳು.', "mr": 'त्वचेची ऍलर्जी, मानसिक संवेदनशीलता, लिम्फॅटिक रक्ताभिसरण, अस्पष्ट ताप.'},



        8: {"en": "Joints, knees, bones, teeth, chronic rheumatism, back stiffness, paralysis risk.", "hi": "जोड़, घुटने, अस्थि तंत्र (हड्डियां), दांत, वात रोग, पीठ दर्द एवं जकड़न।", "gu": "સાંધા, ઢીંચણ, હાડકાં, દાંત, વાયુ (સંધિવા), કમરનો દુખાવો અને જકડન.", "kn": 'ಕೀಲುಗಳು, ಮೊಣಕಾಲುಗಳು, ಮೂಳೆಗಳು, ಹಲ್ಲುಗಳು, ದೀರ್ಘಕಾಲದ ಸಂಧಿವಾತ, ಬೆನ್ನಿನ ಬಿಗಿತ, ಪಾರ್ಶ್ವವಾಯು ಅಪಾಯ.', "mr": 'सांधे, गुडघे, हाडे, दात, जुनाट संधिवात, पाठ कडक होणे, अर्धांगवायूचा धोका.'},



        9: {"en": "Blood purity, high blood pressure, cuts, burns, surgeries, piles, inflammations.", "hi": "रक्त विकार, उच्च रक्तचाप, चोट, जलन, शल्य चिकित्सा (सर्जरी), बवासीर व सूजन।", "gu": "લોહીની અશુદ્ધિ, હાઇ બ્લડ પ્રેશર, કાપા-ઈજા, દાઝવું, સર્જરીનો યોગ, બવાસીર.", "kn": 'ರಕ್ತದ ಶುದ್ಧತೆ, ಅಧಿಕ ರಕ್ತದೊತ್ತಡ, ಕಡಿತ, ಸುಟ್ಟಗಾಯಗಳು, ಶಸ್ತ್ರಚಿಕಿತ್ಸೆಗಳು, ಪೈಲ್ಸ್, ಉರಿಯೂತಗಳು.', "mr": 'रक्त शुद्धता, उच्च रक्तदाब, कट, भाजणे, शस्त्रक्रिया, मूळव्याध, जळजळ.'}



    }



    



    has_neg_9 = vibrations.get(9) == "-"



    has_neg_2 = vibrations.get(2) == "-"



    



    if lang == "hi":



        hlth_desc = f"मूलांक {bn} के अनुसार शरीर के संवेदनशील अंग हैं: {health_organs[bn]['hi']} "



        if has_neg_9:



            hlth_desc += "चार्ट में -9 स्पंदन होने के कारण रक्तचाप, आकस्मिक चोटों अथवा शल्य चिकित्सा (सर्जरी) से बचाव हेतु सुरक्षात्मक आचरण अपनाएं। "



        if has_neg_2:



            hlth_desc += "मानसिक शांति, तनाव मुक्ति और अनिद्रा से बचने के लिए नियमित प्राणायाम व ध्यान आवश्यक है। "



        hlth_desc += "प्रातःकाल तांबे के बर्तन में रखा जल पिएं और गरिष्ठ तैलीय भोजन से बचें।"



    elif lang == "gu":



        hlth_desc = f"મૂળાંક {bn} મુજબ શરીરના સંવેદનશીલ અંગો છે: {health_organs[bn]['gu']} "



        if has_neg_9:



            hlth_desc += "કુંડળીમાં -9 સ્પંદન હોવાથી બ્લડ પ્રેશર, અચાનક ઇજા કે સર્જરીથી બચવા માટે શાંતિ અને સાવચેતીભર્યું વર્તન રાખવું. "



        if has_neg_2:



            hlth_desc += "માનસિક શાંતિ અને અનિદ્રાથી બચવા માટે રોજેરોજ પ્રાણાયામ અને ધ્યાન કરવાની ખાસ ભલામણ છે. "



        hlth_desc += "સવારે તાંબાના વાસણમાં રાખેલું પાણી પીવું અને વધુ પડતો તેલ-મસાલાવાળો ખોરાક ટાળવો."



    else:



        hlth_desc = f"Per Root Number {bn}, prime anatomical zones of physiological sensitivity include: {health_organs[bn]['en']} "



        if has_neg_9:



            hlth_desc += "Presence of -9 vibration advises vigilance against blood pressure spikes, lacerations, or surgical intervention; practice calming routines. "



        if has_neg_2:



            hlth_desc += "To counter psychosomatic stress and insomnia, daily pranayama (breathwork) and meditation are strongly recommended. "



        hlth_desc += "Consume morning water stored in a copper vessel and avoid excessively rich, greasy diets."







    preds["health"] = {



        "title": UI_TEXT[lang]["pred_health"],



        "desc": hlth_desc



    }



    



    return preds







def calculate_dasha_grid(



    grid_info: Dict[str, Any], active_md: int, active_ad: int, active_pd: int, dn: int, lang: str = "en"



) -> Dict[str, Any]:



    """



    Constructs the Dasha & Transit Activation Grid.



    Combines Natal Birth numbers with current Active Mahadasha (MD), Antardasha (AD),



    and Pratyantar Dasha (PD) numbers with distinct color coding:



    - Natal Inborn: Sacred Gold (#d4af37)



    - Mahadasha (Long-Term): Sky Blue (#38bdf8)



    - Antardasha (Yearly): Emerald Green (#22c55e)



    - Pratyantar Dasha (Monthly): Sunset Orange (#fb923c)



    """



    natal_counts = grid_info["counts"]



    items_by_num = {i: [] for i in range(1, 10)}



    



    # Add Natal occurrences



    for d in grid_info["digits"]:



        items_by_num[d].append({



            "val": d,



            "source": "natal",



            "source_code": "NAT",



            "source_name": UI_TEXT[lang]["legend_natal"],



            "color": "#d4af37" # Sacred Gold



        })



        



    # Add Active Mahadasha (MD - Long Term)



    if active_md and 1 <= active_md <= 9:



        items_by_num[active_md].append({



            "val": active_md,



            "source": "md",



            "source_code": "MD",



            "source_name": UI_TEXT[lang]["legend_md"],



            "color": "#38bdf8" # Sky Blue



        })



        



    # Add Active Antardasha (AD - Yearly)



    if active_ad and 1 <= active_ad <= 9:



        items_by_num[active_ad].append({



            "val": active_ad,



            "source": "ad",



            "source_code": "AD",



            "source_name": UI_TEXT[lang]["legend_ad"],



            "color": "#22c55e" # Emerald Green



        })



        



    # Add Active Pratyantar Dasha (PD - Monthly)



    if active_pd and 1 <= active_pd <= 9:



        items_by_num[active_pd].append({



            "val": active_pd,



            "source": "pd",



            "source_code": "PD",



            "source_name": UI_TEXT[lang]["legend_pd"],



            "color": "#7c3aed" # Royal Purple



        })



        



    total_counts = {i: len(items_by_num[i]) for i in range(1, 10)}



    period_vibrations = evaluate_vibrations(total_counts, dn)



    



    # 3x3 Vedic Grid Layout Order: 3, 1, 9, 6, 7, 5, 2, 8, 4



    dasha_cells = []



    for num in [3, 1, 9, 6, 7, 5, 2, 8, 4]:



        natal_c = natal_counts.get(num, 0)



        tot_c = total_counts[num]



        items = items_by_num[num]



        



        has_md = any(it["source"] == "md" for it in items)



        has_ad = any(it["source"] == "ad" for it in items)



        has_pd = any(it["source"] == "pd" for it in items)



        is_new = natal_c == 0 and tot_c > 0



        is_amp = natal_c > 0 and tot_c > natal_c



        



        dasha_cells.append({



            "num": num,



            "natal_count": natal_c,



            "total_count": tot_c,



            "items": items,



            "is_active": tot_c > 0,



            "is_newly_activated": is_new,



            "is_amplified": is_amp,



            "has_md": has_md,



            "has_ad": has_ad,



            "has_pd": has_pd,



            "natal_vibe": evaluate_vibrations(natal_counts, dn).get(num, "absent"),



            "period_vibe": period_vibrations.get(num, "absent")



        })



        



    return {



        "cells": dasha_cells,



        "total_counts": total_counts,



        "items_by_num": items_by_num,



        "period_vibrations": period_vibrations



    }







def generate_three_tier_predictions(



    bn: int, dn: int, natal_grid: Dict[str, Any], dasha_grid: Dict[str, Any],



    md_info: Dict[str, Any], ad_info: Dict[str, Any], pd_info: Dict[str, Any],



    lang: str = "en"



) -> Dict[str, Any]:



    """



    Generates 3-Tier Time Horizon Predictions:



    1. Mahadasha: Long-term Macro Period (multi-year cycle)



    2. Antardasha: Yearly Forecast (1-year cycle from birthday to birthday)



    3. Pratyantar Dasha: Monthly Forecast (active sub-phase & 9-phase calendar roadmap)



    """



    active_md_num = md_info["active_md"]["number"]



    active_md_planet = PLANET_INFO[active_md_num][lang]["planet"]



    md_start_str = md_info["active_md"]["start_str"]



    md_end_str = md_info["active_md"]["end_str"]



    md_duration = md_info["active_md"]["duration"]



    



    active_ad_num = ad_info["ad_number"]



    active_ad_planet = PLANET_INFO[active_ad_num][lang]["planet"]



    ad_start_str = ad_info["start_str"]



    ad_end_str = ad_info["end_str"]



    



    active_pd_num = pd_info["active_pd"]["number"]



    active_pd_planet = PLANET_INFO[active_pd_num][lang]["planet"]



    pd_start_str = pd_info["active_pd"]["start_str"]



    pd_end_str = pd_info["active_pd"]["end_str"]



    pd_days = pd_info["active_pd"]["duration_days"]



    



    natal_counts = natal_grid["counts"]



    tot_counts = dasha_grid["total_counts"]



    period_vibes = dasha_grid["period_vibrations"]



    



    # ---------------- 1. MAHADASHA (LONG-TERM MACRO CYCLE) ----------------



    # Finance rule: +3, +6, +8, +5 activates -> very good for finance / growth; -4, -8, -9, -6, -1, -3 -> caution



    is_md_fin_fav = active_md_num in [3, 5, 6, 8]



    



    md_descriptions = {



        1: {



            "en": f"You are traversing the 1-Year Mahadasha of Sun ({active_md_planet}). This is a golden macro period for career elevation, supreme executive authority, and founding new life milestones. Government relations, promotions, and public recognition are heavily favored. Maintain magnanimity and guard against ego clash.",



            "hi": f"आप सूर्य ({active_md_planet}) की 1-वर्षीय महादशा से गुजर रहे हैं। यह उच्च प्रशासनिक प्रतिष्ठा, शासकीय लाभ और जीवन में नए कीर्तिमान स्थापित करने का स्वर्णिम काल है। पदोन्नति और सामाजिक सम्मान प्रबल रहेगा। अहंकार और क्रोध से बचें।",



            "gu": f"આપ સૂર્ય ({active_md_planet}) ની 1-વર્ષીય મહાદશામાંથી પસાર થઈ રહ્યા છો. આ ઉચ્ચ વહીવટી પ્રતિષ્ઠા, સરકારી લાભ અને જીવનમાં નવી સિદ્ધિઓ હાંસલ કરવાનો સુવર્ણ કાળ છે. પદોન્નતિ અને સામાજિક સન્માન વધશે. અહંકાર ટાળવો.",

            "kn": f"ನೀವು ಸೂರ್ಯನ 1-ವರ್ಷದ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ವೃತ್ತಿಜೀವನದ ಉನ್ನತಿ, ಸರ್ವೋಚ್ಚ ಕಾರ್ಯನಿರ್ವಾಹಕ ಅಧಿಕಾರ ಮತ್ತು ಹೊಸ ಜೀವನ ಮೈಲಿಗಲ್ಲುಗಳನ್ನು ಸ್ಥಾಪಿಸಲು ಇದು ಸುವರ್ಣ ಮ್ಯಾಕ್ರೋ ಅವಧಿಯಾಗಿದೆ. ಸರ್ಕಾರಿ ಸಂಬಂಧಗಳು, ಬಡ್ತಿಗಳು ಮತ್ತು ಸಾರ್ವಜನಿಕ ಮನ್ನಣೆಗಳು ಹೆಚ್ಚು ಒಲವು ಹೊಂದಿವೆ. ಉದಾತ್ತತೆಯನ್ನು ಕಾಪಾಡಿಕೊಳ್ಳಿ ಮತ್ತು ಅಹಂಕಾರದ ಘರ್ಷಣೆಯಿಂದ ರಕ್ಷಿಸಿ.",
            "mr": f"तुम्ही सूर्याच्या 1 वर्षाच्या महादशा ( {active_md_planet} ) पार करत आहात. करिअरची उन्नती, सर्वोच्च कार्यकारी अधिकार आणि नवीन जीवनातील टप्पे गाठण्यासाठी हा सुवर्णकाळ आहे. सरकारी संबंध, पदोन्नती आणि सार्वजनिक मान्यता यांना मोठ्या प्रमाणात पसंती दिली जाते. मोठेपणा राखा आणि अहंकाराच्या संघर्षापासून सावध रहा."



        },



        2: {



            "en": f"You are traversing the 2-Year Mahadasha of Moon ({active_md_planet}). This period emphasizes domestic peace, emotional partnerships, creative arts, and maternal blessings. Intuition and empathetic leadership flourish. Practice meditation and daily pranayama to maintain emotional stability.",



            "hi": f"आप चंद्रमा ({active_md_planet}) की 2-वर्षीय महादशा में हैं। यह अवधि पारिवारिक सुख, दांपत्य सामंजस्य, कलात्मक सृजन और माता के आशीर्वाद की है। अंतःप्रेरणा बलवान रहेगी। मानसिक शांति और अनिद्रा से बचाव हेतु नियमित ध्यान आवश्यक है।",



            "gu": f"આપ ચંદ્ર ({active_md_planet}) ની 2-વર્ષીય મહાદશામાં છો. આ સમયગાળો કૌટુંબિક સુખ, ભાગીદારી, કલા અને માતાના આશીર્વાદનો છે. મનોબળ સ્થિર રાખવા અને અનિદ્રા ટાળવા રોજેરોજ ધ્યાન અને પ્રાણાયામ કરવા.",

            "kn": f"ನೀವು ಚಂದ್ರನ 2-ವರ್ಷದ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ಈ ಅವಧಿಯು ದೇಶೀಯ ಶಾಂತಿ, ಭಾವನಾತ್ಮಕ ಪಾಲುದಾರಿಕೆಗಳು, ಸೃಜನಶೀಲ ಕಲೆಗಳು ಮತ್ತು ತಾಯಿಯ ಆಶೀರ್ವಾದವನ್ನು ಒತ್ತಿಹೇಳುತ್ತದೆ. ಅಂತಃಪ್ರಜ್ಞೆ ಮತ್ತು ಸಹಾನುಭೂತಿಯ ನಾಯಕತ್ವವು ಪ್ರವರ್ಧಮಾನಕ್ಕೆ ಬರುತ್ತದೆ. ಭಾವನಾತ್ಮಕ ಸ್ಥಿರತೆಯನ್ನು ಕಾಪಾಡಿಕೊಳ್ಳಲು ಧ್ಯಾನ ಮತ್ತು ದೈನಂದಿನ ಪ್ರಾಣಾಯಾಮವನ್ನು ಅಭ್ಯಾಸ ಮಾಡಿ.",
            "mr": f"तुम्ही चंद्राच्या 2-वर्षांच्या महादशा ( {active_md_planet} ) पार करत आहात. हा कालावधी घरगुती शांतता, भावनिक भागीदारी, सर्जनशील कला आणि मातृ आशीर्वाद यावर जोर देतो. अंतर्ज्ञान आणि सहानुभूतीशील नेतृत्व फुलते. भावनिक स्थिरता राखण्यासाठी ध्यान आणि रोजच्या प्राणायामाचा सराव करा."



        },



        3: {



            "en": f"You are traversing the 3-Year Mahadasha of Jupiter ({active_md_planet}). An extraordinarily auspicious period for intellect, advisory roles, children's prosperity, and financial accumulation. Your counsel will be sought after, and ethical business ventures yield substantial long-term wealth.",



            "hi": f"आप देवगुरु बृहस्पति ({active_md_planet}) की 3-वर्षीय महादशा में हैं। यह अवधि ज्ञान, विद्या, संतान सुख और उत्तम धन संचय के लिए अत्यंत फलदायी है। आपके परामर्श की समाज में मांग बढ़ेगी और नैतिक व्यापारिक उपक्रमों में दीर्घकालिक समृद्धि प्राप्त होगी।",



            "gu": f"આપ દેવગુરુ બૃહસ્પતિ ({active_md_planet}) ની 3-વર્ષીય મહાદશામાં છો. આ સમય જ્ઞાન, શિક્ષણ, સંતાન સુખ અને અઢળક ધન સંચય માટે અતિ ઉત્તમ છે. સમાજમાં આપનું માન વધશે અને પ્રામાણિક વેપારમાં ભારે સફળતા મળશે.",

            "kn": f"ನೀವು ಗುರುಗ್ರಹದ 3-ವರ್ಷದ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ಬುದ್ಧಿಶಕ್ತಿ, ಸಲಹಾ ಪಾತ್ರಗಳು, ಮಕ್ಕಳ ಸಮೃದ್ಧಿ ಮತ್ತು ಆರ್ಥಿಕ ಸಂಚಯಕ್ಕೆ ಅಸಾಧಾರಣವಾದ ಮಂಗಳಕರ ಅವಧಿ. ನಿಮ್ಮ ಸಲಹೆಯನ್ನು ಹುಡುಕಲಾಗುತ್ತದೆ ಮತ್ತು ನೈತಿಕ ವ್ಯಾಪಾರ ಉದ್ಯಮಗಳು ಗಣನೀಯ ದೀರ್ಘಾವಧಿಯ ಸಂಪತ್ತನ್ನು ನೀಡುತ್ತವೆ.",
            "mr": f"तुम्ही बृहस्पति ( {active_md_planet} ) च्या ३ वर्षांच्या महादशा पार करत आहात. बुद्धी, सल्लागार भूमिका, मुलांची भरभराट आणि आर्थिक जमा होण्यासाठी एक विलक्षण शुभ काळ. तुमचा सल्ला घेतला जाईल आणि नैतिक व्यवसाय उपक्रमांमुळे दीर्घकालीन संपत्ती मिळते."



        },



        4: {



            "en": f"You are traversing the 4-Year Mahadasha of Rahu ({active_md_planet}). A period of dramatic shifts, out-of-the-box thinking, technological breakthroughs, and unconventional wealth avenues. Ensure all contracts are legally scrutinized; refrain from purchasing property exclusively in your own name.",



            "hi": f"आप राहु ({active_md_planet}) की 4-वर्षीय महादशा में हैं। यह आकस्मिक परिवर्तनों, विदेशी संपर्कों, तकनीकी अनुसंधान और अपरंपरागत सफलता का काल है। कानूनी समझौतों में अत्यधिक सावधानी बरतें और संपत्ति केवल अपने अकेले नाम पर खरीदने से बचें।",



            "gu": f"આપ રાહુ ({active_md_planet}) ની 4-વર્ષીય મહાદશામાં છો. આ અણધાર્યા ફેરફારો, વિદેશી સંપર્કો, ટેકનોલોજી અને વિશેષ આવકનો ગાળો છે. કાનૂની દસ્તાવેજોમાં ચકાસણી રાખવી અને મિલકત ફક્ત પોતાના એકલા નામે ન લેવી.",

            "kn": f"ನೀವು ರಾಹುವಿನ 4-ವರ್ಷದ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ನಾಟಕೀಯ ಪಲ್ಲಟಗಳ ಅವಧಿ, ಪೆಟ್ಟಿಗೆಯ ಹೊರಗೆ ಚಿಂತನೆ, ತಾಂತ್ರಿಕ ಪ್ರಗತಿಗಳು ಮತ್ತು ಅಸಾಂಪ್ರದಾಯಿಕ ಸಂಪತ್ತು ಮಾರ್ಗಗಳು. ಎಲ್ಲಾ ಒಪ್ಪಂದಗಳನ್ನು ಕಾನೂನುಬದ್ಧವಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆಯೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ; ನಿಮ್ಮ ಸ್ವಂತ ಹೆಸರಿನಲ್ಲಿ ಆಸ್ತಿಯನ್ನು ಖರೀದಿಸುವುದನ್ನು ತಡೆಯಿರಿ.",
            "mr": f"तुम्ही राहूच्या ४ वर्षांच्या महादशा ( {active_md_planet} ) पार करत आहात. नाट्यमय बदलांचा, आउट-ऑफ-द-बॉक्स विचारांचा, तांत्रिक प्रगतीचा आणि अपारंपरिक संपत्तीच्या मार्गांचा कालावधी. सर्व करारांची कायदेशीर छाननी केली असल्याचे सुनिश्चित करा; केवळ तुमच्या स्वतःच्या नावावर मालमत्ता खरेदी करणे टाळा."



        },



        5: {



            "en": f"You are traversing the 5-Year Mahadasha of Mercury ({active_md_planet}). A powerhouse phase for commercial trading, marketing, intellectual investments, and rapid financial liquidity. Communication and deal negotiations will run at peak agility. Cash flow remains abundant.",



            "hi": f"आप बुध ({active_md_planet}) की 5-वर्षीय महादशा में हैं। यह व्यापारिक विस्तार, वित्तीय लेन-देन, बौद्धिक कार्य और प्रचुर धन लाभ का सर्वोच्च काल है। आपके निर्णय सटीक रहेंगे और वाक्पटुता से बड़े व्यापारिक अनुबंध सहज संपन्न होंगे।",



            "gu": f"આપ બુધ ({active_md_planet}) ની 5-વર્ષીય મહાદશામાં છો. આ વેપાર-ધંધાનો વ્યાપ વધારવાનો, શેરબજાર/રોકાણ અને પ્રચુર નાણાકીય પ્રવાહનો સમય છે. આપની કુશાગ્ર બુદ્ધિથી અટકેલા નાણાં છૂટા થશે.",

            "kn": f"ನೀವು ಬುಧದ 5 ವರ್ಷಗಳ ಮಹಾದಶಾ ( {active_md_planet} ) ಅನ್ನು ದಾಟುತ್ತಿರುವಿರಿ. ವಾಣಿಜ್ಯ ವ್ಯಾಪಾರ, ಮಾರ್ಕೆಟಿಂಗ್, ಬೌದ್ಧಿಕ ಹೂಡಿಕೆಗಳು ಮತ್ತು ಕ್ಷಿಪ್ರ ಆರ್ಥಿಕ ದ್ರವ್ಯತೆಗಾಗಿ ಒಂದು ಶಕ್ತಿಶಾಲಿ ಹಂತ. ಸಂವಹನ ಮತ್ತು ಒಪ್ಪಂದದ ಮಾತುಕತೆಗಳು ಗರಿಷ್ಠ ಚುರುಕುತನದಲ್ಲಿ ನಡೆಯುತ್ತವೆ. ಹಣದ ಹರಿವು ಹೇರಳವಾಗಿ ಉಳಿಯುತ್ತದೆ.",
            "mr": f"तुम्ही बुध ग्रहाच्या ५ वर्षांच्या महादशा ( {active_md_planet} ) पार करत आहात. व्यावसायिक व्यापार, विपणन, बौद्धिक गुंतवणूक आणि जलद आर्थिक तरलता यासाठी एक पॉवरहाऊस टप्पा. संप्रेषण आणि डील वाटाघाटी शिखर चपळतेने चालतील. रोख प्रवाह मुबलक राहतो."



        },



        6: {



            "en": f"You are traversing the 6-Year Mahadasha of Venus ({active_md_planet}). A splendid multi-year cycle of worldly luxuries, vehicles, marital bliss, artistic elegance, and aristocratic comforts. Business in lifestyle, hospitality, and luxury goods experiences exponential expansion.",



            "hi": f"आप शुक्र ({active_md_planet}) की 6-वर्षीय महादशा में हैं। यह भौतिक सुख-सुविधाओं, वाहन क्रय, दांपत्य प्रेम और ऐश्वर्य का काल है। सौंदर्य, फैशन, कला और विलासिता से जुड़े कार्यों में अप्रत्याशित सफलता और मान-सम्मान मिलेगा।",



            "gu": f"આપ શુક્ર ({active_md_planet}) ની 6-વર્ષીય મહાદશામાં છો. આ ભૌતિક સુખ-સગવડો, નવા વાહન, દાંપત્ય સુખ અને વૈભવી જીવનશૈલીનો સમય છે. કલા, ફેશન, આભૂષણો અને સુંદરતાના ક્ષેત્રમાં અપ્રતિમ લાભ થશે.",

            "kn": f"ನೀವು ಶುಕ್ರನ 6-ವರ್ಷದ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ಲೌಕಿಕ ಐಷಾರಾಮಿ, ವಾಹನಗಳು, ವೈವಾಹಿಕ ಆನಂದ, ಕಲಾತ್ಮಕ ಸೊಬಗು ಮತ್ತು ಶ್ರೀಮಂತ ಸೌಕರ್ಯಗಳ ಅದ್ಭುತ ಬಹು-ವರ್ಷದ ಚಕ್ರ. ಜೀವನಶೈಲಿ, ಆತಿಥ್ಯ ಮತ್ತು ಐಷಾರಾಮಿ ಸರಕುಗಳಲ್ಲಿನ ವ್ಯಾಪಾರವು ಘಾತೀಯ ವಿಸ್ತರಣೆಯನ್ನು ಅನುಭವಿಸುತ್ತದೆ.",
            "mr": f"तुम्ही शुक्राच्या 6 वर्षांच्या महादशा ( {active_md_planet} ) पार करत आहात. ऐहिक सुखसोयी, वाहने, वैवाहिक आनंद, कलात्मक अभिजातता आणि खानदानी सुखसोयींचे एक बहु-वर्षीय चक्र. जीवनशैली, आदरातिथ्य आणि लक्झरी वस्तूंमधला व्यवसाय घातांकीय विस्तार अनुभवतो."



        },



        7: {



            "en": f"You are traversing the 7-Year Mahadasha of Ketu ({active_md_planet}). A profound chapter for spiritual realization, research, philosophical mastery, and long-distance travel or foreign settlement. High intuition protects you from adversities. Practice selfless philanthropy.",



            "hi": f"आप केतु ({active_md_planet}) की 7-वर्षीय महादशा में हैं। यह गहन आध्यात्मिक जागृति, शोध, गुप्त विद्याओं और विदेश गमन/स्थायी निवास का प्रमुख समय है। आपकी छठी इंद्री (सहज ज्ञान) अत्यंत तीव्र रहेगी जो हर संकट से रक्षा करेगी।",



            "gu": f"આપ કેતુ ({active_md_planet}) ની 7-વર્ષીય મહાદશામાં છો. આ આધ્યાત્મિક સાધના, સંશોધન, રહસ્ય વિદ્યાઓ અને વિદેશ વસવાટનો પ્રબળ કાળ છે. આપની આંતરિક પ્રેરણા આપને યોગ્ય માર્ગ બતાવશે.",

            "kn": f"ನೀವು ಕೇತುವಿನ 7-ವರ್ಷದ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ಆಧ್ಯಾತ್ಮಿಕ ಸಾಕ್ಷಾತ್ಕಾರ, ಸಂಶೋಧನೆ, ತಾತ್ವಿಕ ಪಾಂಡಿತ್ಯ ಮತ್ತು ದೂರದ ಪ್ರಯಾಣ ಅಥವಾ ವಿದೇಶಿ ವಸಾಹತುಗಾಗಿ ಆಳವಾದ ಅಧ್ಯಾಯ. ಉನ್ನತ ಅಂತಃಪ್ರಜ್ಞೆಯು ನಿಮ್ಮನ್ನು ಪ್ರತಿಕೂಲತೆಯಿಂದ ರಕ್ಷಿಸುತ್ತದೆ. ನಿಸ್ವಾರ್ಥ ಪರೋಪಕಾರವನ್ನು ಅಭ್ಯಾಸ ಮಾಡಿ.",
            "mr": f"तुम्ही केतूच्या ७ वर्षांच्या महादशा ( {active_md_planet} ) पार करत आहात. अध्यात्मिक अनुभूती, संशोधन, तात्विक प्रभुत्व आणि लांब पल्ल्याच्या प्रवासासाठी किंवा परदेशी सेटलमेंटसाठी एक गहन अध्याय. उच्च अंतर्ज्ञान तुम्हाला संकटांपासून वाचवते. निःस्वार्थ परोपकाराचा सराव करा."



        },



        8: {



            "en": f"You are traversing the 8-Year Mahadasha of Saturn ({active_md_planet}). The grand cycle of perseverance, karmic justice, solid wealth foundations, and real estate consolidation. Hard work translates into unbreakable empire building. Avoid shortcuts and maintain discipline.",



            "hi": f"आप शनिदेव ({active_md_planet}) की 8-वर्षीय महादशा में हैं। यह कर्म फल, कठोर परिश्रम, स्थायी अचल संपत्ति और अटूट साम्राज्य निर्माण का काल है। ધીરજ અને નિયમિતતા સે किया गया परिश्रम आपको समाज में शीर्ष स्थान प्रदान करेगा।",



            "gu": f"આપ શનિદેવ ({active_md_planet}) ની 8-વર્ષીય મહાદશામાં છો. આ કર્મ ફળ, અથાક પરિશ્રમ, સ્થાવર મિલકતો અને કાયમી સામ્રાજ્ય રચવાનો ગાળો છે. શોર્ટકટ ટાળવા અને ધીરજ રાખવાથી અનંત સફળતા મળશે.",

            "kn": f"ನೀವು ಶನಿಯ 8 ವರ್ಷಗಳ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ಪರಿಶ್ರಮ, ಕರ್ಮ ನ್ಯಾಯ, ಘನ ಸಂಪತ್ತಿನ ಅಡಿಪಾಯ ಮತ್ತು ರಿಯಲ್ ಎಸ್ಟೇಟ್ ಬಲವರ್ಧನೆಯ ಮಹಾ ಚಕ್ರ. ಕಠಿಣ ಪರಿಶ್ರಮವು ಮುರಿಯಲಾಗದ ಸಾಮ್ರಾಜ್ಯದ ಕಟ್ಟಡವಾಗಿ ಅನುವಾದಿಸುತ್ತದೆ. ಶಾರ್ಟ್‌ಕಟ್‌ಗಳನ್ನು ತಪ್ಪಿಸಿ ಮತ್ತು ಶಿಸ್ತನ್ನು ಕಾಪಾಡಿಕೊಳ್ಳಿ.",
            "mr": f"तुम्ही शनीच्या 8-वर्षीय महादशा ( {active_md_planet} ) पार करत आहात. चिकाटी, कर्म न्याय, भक्कम संपत्ती पाया आणि रिअल इस्टेट एकत्रीकरणाचे भव्य चक्र. कठोर परिश्रमाचे भाषांतर अटूट साम्राज्याच्या उभारणीत होते. शॉर्टकट टाळा आणि शिस्त ठेवा."



        },



        9: {



            "en": f"You are traversing the 9-Year Mahadasha of Mars ({active_md_planet}). A dynamic period of valor, physical drive, competitive dominance, real estate deals, and executive command. Bold moves bring decisive victories. Keep impulsive anger and blood pressure strictly managed.",



            "hi": f"आप मंगल ({active_md_planet}) की 9-वर्षीय महादशा में हैं। यह असीम ऊर्जा, साहस, प्रतिस्पर्धी विजय, भूमि क्रय और प्रशासनिक नेतृत्व का काल है। साहसिक निर्णयों में विजय मिलेगी। उग्रता व जल्दबाजी पर नियंत्रण रखें।",



            "gu": f"આપ મંગળ ({active_md_planet}) ની 9-વર્ષીય મહાદશામાં છો. આ અદમ્ય ઉત્સાહ, સાહસ, જમીન-મિલકતના સોદા અને વહીવટી નેતૃત્વનો સમય છે. ઉતાવળિયો ગુસ્સો ટાળીને લીધેલા નિર્ણયો વિજય અપાવશે.",

            "kn": f"ನೀವು ಮಂಗಳ ಗ್ರಹದ 9 ವರ್ಷಗಳ ಮಹಾದಶಾವನ್ನು ( {active_md_planet} ) ದಾಟುತ್ತಿರುವಿರಿ. ಶೌರ್ಯ, ಭೌತಿಕ ಚಾಲನೆ, ಸ್ಪರ್ಧಾತ್ಮಕ ಪ್ರಾಬಲ್ಯ, ರಿಯಲ್ ಎಸ್ಟೇಟ್ ವ್ಯವಹಾರಗಳು ಮತ್ತು ಕಾರ್ಯನಿರ್ವಾಹಕ ಆಜ್ಞೆಯ ಕ್ರಿಯಾತ್ಮಕ ಅವಧಿ. ದಿಟ್ಟ ನಡೆಗಳು ನಿರ್ಣಾಯಕ ವಿಜಯಗಳನ್ನು ತರುತ್ತವೆ. ಹಠಾತ್ ಕೋಪ ಮತ್ತು ರಕ್ತದೊತ್ತಡವನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ನಿರ್ವಹಿಸಿ.",
            "mr": f"तुम्ही मंगळाच्या 9-वर्षांच्या महादशा ( {active_md_planet} ) पार करत आहात. शौर्य, भौतिक चालना, स्पर्धात्मक वर्चस्व, रिअल इस्टेट सौदे आणि कार्यकारी आदेश यांचा गतिशील कालावधी. धाडसी चाली निर्णायक विजय मिळवतात. आवेगपूर्ण राग आणि रक्तदाब काटेकोरपणे नियंत्रित ठेवा."



        }



    }



    



    # ---------------- 2. ANTARDASHA (YEARLY FORECAST) ----------------



    has_travel_in_ad = (natal_counts.get(4, 0) > 0 or natal_counts.get(7, 0) > 0) and active_ad_num in [4, 5, 6, 7]



    has_property_in_ad = (period_vibes.get(1) == "+" or period_vibes.get(8) == "+") or active_ad_num in [1, 5, 6]



    



    ad_annual_themes = {



        1: {



            "en": "Year of Authority & New Career Breakthroughs: High recognition, promotion, leadership assignments, and administrative triumphs.",



            "hi": "अधिकार एवं नए व्यावसायिक आरंभ का वर्ष: उच्च पद, पदोन्नति, नेतृत्व के अवसर और प्रशासनिक कार्यों में विशेष विजय।",



            "gu": "અધિકાર અને નવી શરૂઆતનું વર્ષ: ઉચ્ચ પદ, પ્રમોશન, નેતૃત્વની તકો અને સરકારી કાર્યોમાં વિશેષ યશ.",

            "kn": 'ಅಧಿಕಾರದ ವರ್ಷ ಮತ್ತು ಹೊಸ ವೃತ್ತಿಜೀವನದ ಪ್ರಗತಿಗಳು: ಹೆಚ್ಚಿನ ಗುರುತಿಸುವಿಕೆ, ಪ್ರಚಾರ, ನಾಯಕತ್ವದ ಕಾರ್ಯಯೋಜನೆಗಳು ಮತ್ತು ಆಡಳಿತಾತ್ಮಕ ವಿಜಯಗಳು.',
            "mr": 'प्राधिकरणाचे वर्ष आणि नवीन कारकीर्दीतील प्रगती: उच्च मान्यता, पदोन्नती, नेतृत्व असाइनमेंट आणि प्रशासकीय विजय.'



        },



        2: {



            "en": "Year of Emotional Partnerships & Creative Balance: Auspicious for joint ventures, diplomatic negotiations, and artistic expressions.",



            "hi": "भावनात्मक साझेदारी एवं रचनात्मक संतुलन का वर्ष: संयुक्त व्यापार, कूटनीतिक समझौतों और कलात्मक कार्यों हेतु अत्यंत शुभ।",



            "gu": "ભાગીદારી અને રચનાત્મક સંતુલનનું વર્ષ: સંયુક્ત વેપાર, કરારો અને કલા ક્ષેત્રે ઉત્તમ પરિણામો આપશે.",

            "kn": 'ಭಾವನಾತ್ಮಕ ಪಾಲುದಾರಿಕೆಗಳು ಮತ್ತು ಸೃಜನಾತ್ಮಕ ಸಮತೋಲನದ ವರ್ಷ: ಜಂಟಿ ಉದ್ಯಮಗಳು, ರಾಜತಾಂತ್ರಿಕ ಮಾತುಕತೆಗಳು ಮತ್ತು ಕಲಾತ್ಮಕ ಅಭಿವ್ಯಕ್ತಿಗಳಿಗೆ ಮಂಗಳಕರ.',
            "mr": 'भावनिक भागीदारी आणि सर्जनशील संतुलनाचे वर्ष: संयुक्त उपक्रम, राजनयिक वाटाघाटी आणि कलात्मक अभिव्यक्तीसाठी शुभ.'



        },



        3: {



            "en": "Year of Wisdom, Family Expansion & Wealth Multiplier: Academic achievements, guru guidance, high financial gains, and family celebrations.",



            "hi": "ज्ञान, पारिवारिक मांगलिक कार्य एवं धन वृद्धि का वर्ष: उच्च शिक्षा, गुरु कृपा, वित्तीय लाभ और परिवार में उत्सव के योग।",



            "gu": "જ્ઞાન, પરિવારમાં શુભ પ્રસંગો અને ધનવૃદ્ધિનું વર્ષ: ઉચ્ચ અભ્યાસ, વડીલોના આશીર્વાદ અને નાણાકીય પ્રગતિ.",

            "kn": 'ಬುದ್ಧಿವಂತಿಕೆಯ ವರ್ಷ, ಕುಟುಂಬ ವಿಸ್ತರಣೆ ಮತ್ತು ಸಂಪತ್ತಿನ ಗುಣಕ: ಶೈಕ್ಷಣಿಕ ಸಾಧನೆಗಳು, ಗುರು ಮಾರ್ಗದರ್ಶನ, ಹೆಚ್ಚಿನ ಆರ್ಥಿಕ ಲಾಭಗಳು ಮತ್ತು ಕುಟುಂಬ ಆಚರಣೆಗಳು.',
            "mr": 'शहाणपणाचे वर्ष, कौटुंबिक विस्तार आणि संपत्ती गुणक: शैक्षणिक यश, गुरू मार्गदर्शन, उच्च आर्थिक लाभ आणि कौटुंबिक उत्सव.'



        },



        4: {



            "en": "Year of Sudden Shifts & Technical Innovation: Unconventional opportunities, foreign connections; maintain strict contractual vigilance.",



            "hi": "आकस्मिक परिवर्तन एवं तकनीकी प्रगति का वर्ष: नए अपरंपरागत अवसर, विदेशी संपर्क; अनुबंधों व वाहन मामलों में सतर्कता रखें।",



            "gu": "અણધાર્યા ફેરફારો અને ટેકનિકલ પ્રગતિનું વર્ષ: નવીન તકો, વિદેશી સંપર્કો; લખાણો અને વાહનોમાં સાવચેતી રાખવી.",

            "kn": 'ಹಠಾತ್ ಬದಲಾವಣೆಗಳು ಮತ್ತು ತಾಂತ್ರಿಕ ನಾವೀನ್ಯತೆಗಳ ವರ್ಷ: ಅಸಾಂಪ್ರದಾಯಿಕ ಅವಕಾಶಗಳು, ವಿದೇಶಿ ಸಂಪರ್ಕಗಳು; ಕಟ್ಟುನಿಟ್ಟಾದ ಒಪ್ಪಂದದ ಜಾಗರೂಕತೆಯನ್ನು ಕಾಪಾಡಿಕೊಳ್ಳಿ.',
            "mr": 'अचानक बदल आणि तांत्रिक नवकल्पना: अपारंपरिक संधी, परदेशी कनेक्शन; कडक कंत्राटी दक्षता ठेवा.'



        },



        5: {



            "en": "Year of Commercial Expansion & High Liquidity: Lucrative business trading, quick deal turnover, travel, and strong cash flow.",



            "hi": "व्यापारिक विस्तार एवं प्रचुर नकदी प्रवाह का वर्ष: व्यावसायिक अनुबंध, विपणन में भारी सफलता, यात्राएं और सुदृढ़ आर्थिक लाभ।",



            "gu": "વેપાર વૃદ્ધિ અને પ્રચુર ધનલાભનું વર્ષ: નવા કરારો, માર્કેટિંગમાં સફળતા, મુસાફરી અને ઉત્તમ રોકડ પ્રવાહ.",

            "kn": 'ವಾಣಿಜ್ಯ ವಿಸ್ತರಣೆ ಮತ್ತು ಹೆಚ್ಚಿನ ಲಿಕ್ವಿಡಿಟಿಯ ವರ್ಷ: ಲಾಭದಾಯಕ ವ್ಯಾಪಾರ ವ್ಯಾಪಾರ, ತ್ವರಿತ ವ್ಯವಹಾರ ವಹಿವಾಟು, ಪ್ರಯಾಣ ಮತ್ತು ಬಲವಾದ ನಗದು ಹರಿವು.',
            "mr": 'व्यावसायिक विस्ताराचे वर्ष आणि उच्च तरलता: आकर्षक व्यवसाय व्यापार, झटपट व्यवहार, प्रवास आणि मजबूत रोख प्रवाह.'



        },



        6: {



            "en": "Year of Luxuries, Marital Bliss & Asset Comforts: Purchase of luxury vehicles, home beautification, harmonious relationships, and female support.",



            "hi": "ऐश्वर्य, दांपत्य सुख एवं वाहन-संपत्ति का वर्ष: विलासिता सामग्री, नवीन वाहन क्रय, गृह सज्जा और दांपत्य में प्रगाढ़ता।",



            "gu": "વૈભવ, દાંપત્ય સુખ અને વાહન-મિલકતનું વર્ષ: નવા વાહનની ખરીદી, ઘર સુશોભન અને સંબધોમાં મધુરતા.",

            "kn": 'ಐಷಾರಾಮಿ ವರ್ಷ, ವೈವಾಹಿಕ ಆನಂದ ಮತ್ತು ಆಸ್ತಿ ಸೌಕರ್ಯಗಳು: ಐಷಾರಾಮಿ ವಾಹನಗಳ ಖರೀದಿ, ಮನೆ ಸುಂದರೀಕರಣ, ಸಾಮರಸ್ಯ ಸಂಬಂಧಗಳು ಮತ್ತು ಸ್ತ್ರೀ ಬೆಂಬಲ.',
            "mr": 'चैनीचे वर्ष, वैवाहिक आनंद आणि मालमत्ता सोई: आलिशान वाहनांची खरेदी, घराचे सुशोभीकरण, सुसंवादी संबंध आणि महिला समर्थन.'



        },



        7: {



            "en": "Year of Spiritual Awakening & Far Travel: Deep research, philosophical clarity, foreign journeys, and peaceful inner contentment.",



            "hi": "आध्यात्मिक उन्नति, शोध एवं विदेश यात्रा का वर्ष: गहन चिंतन, तीर्थाटन, दूरस्थ यात्राएं और आत्मिक शांति का संचय।",



            "gu": "આધ્યાત્મિક ઉન્નતિ, સંશોધન અને વિદેશ પ્રવાસનું વર્ષ: ઊંડું ચિંતન, યાત્રાઓ અને આંતરિક શાંતિ.",

            "kn": 'ಆಧ್ಯಾತ್ಮಿಕ ಜಾಗೃತಿ ಮತ್ತು ದೂರದ ಪ್ರಯಾಣದ ವರ್ಷ: ಆಳವಾದ ಸಂಶೋಧನೆ, ತಾತ್ವಿಕ ಸ್ಪಷ್ಟತೆ, ವಿದೇಶಿ ಪ್ರಯಾಣಗಳು ಮತ್ತು ಶಾಂತಿಯುತ ಆಂತರಿಕ ತೃಪ್ತಿ.',
            "mr": 'अध्यात्मिक प्रबोधन आणि दूरच्या प्रवासाचे वर्ष: सखोल संशोधन, तात्विक स्पष्टता, परदेशी प्रवास आणि शांत आंतरिक समाधान.'



        },



        8: {



            "en": "Year of Karmic Fruition & Solid Property Consolidation: Concrete business foundations, long-term investments, real estate acquisitions.",



            "hi": "कर्म फल एवं अचल संपत्ति सुदृढ़ीकरण का वर्ष: स्थायी व्यापारिक नींव, भूमि-भवन क्रय और गंभीर दीर्घकालिक उपलब्धियां।",



            "gu": "કર્મ ફળ અને સ્થાવર મિલકત પ્રાપ્તિનું વર્ષ: મજબૂત વેપાર પાયો, જમીન-મકાન ખરીદી અને ગંભીર સિદ્ધિઓ.",

            "kn": 'ಕರ್ಮ ಫಲದ ವರ್ಷ ಮತ್ತು ಘನ ಆಸ್ತಿ ಬಲವರ್ಧನೆ: ಕಾಂಕ್ರೀಟ್ ವ್ಯಾಪಾರ ಅಡಿಪಾಯಗಳು, ದೀರ್ಘಾವಧಿಯ ಹೂಡಿಕೆಗಳು, ರಿಯಲ್ ಎಸ್ಟೇಟ್ ಸ್ವಾಧೀನಗಳು.',
            "mr": 'कर्मिक फळ आणि ठोस मालमत्ता एकत्रीकरणाचे वर्ष: ठोस व्यवसाय पाया, दीर्घकालीन गुंतवणूक, रिअल इस्टेट अधिग्रहण.'



        },



        9: {



            "en": "Year of Dynamic Energy, Courage & Bold Conquest: Decisive initiatives, clearing old hurdles, administrative command; avoid heated disputes.",



            "hi": "ऊर्जा, साहस एवं लक्ष्य सिद्धि का वर्ष: साहसिक कदम, पुरानी बाधाओं की समाप्ति, प्रशासनिक धाक; विवादों से बचें।",



            "gu": "ઊર્જા, સાહસ અને ધ્યેય પ્રાપ્તિનું વર્ષ: સાહસિક નિર્ણયો, જૂની અડચણોનો અંત; વિવાદો ટાળવા.",

            "kn": 'ಡೈನಾಮಿಕ್ ಎನರ್ಜಿ, ಧೈರ್ಯ ಮತ್ತು ದಿಟ್ಟ ವಿಜಯದ ವರ್ಷ: ನಿರ್ಣಾಯಕ ಉಪಕ್ರಮಗಳು, ಹಳೆಯ ಅಡಚಣೆಗಳನ್ನು ತೆರವುಗೊಳಿಸುವುದು, ಆಡಳಿತಾತ್ಮಕ ಆಜ್ಞೆ; ಬಿಸಿಯಾದ ವಿವಾದಗಳನ್ನು ತಪ್ಪಿಸಿ.',
            "mr": 'डायनॅमिक एनर्जी, साहस आणि धाडसी विजयाचे वर्ष: निर्णायक पुढाकार, जुने अडथळे दूर करणे, प्रशासकीय आदेश; गरम वाद टाळा.'



        }



    }



    



    # ---------------- 3. PRATYANTAR DASHA (MONTHLY FORECAST & ROADMAP) ----------------



    pd_dos_donts = {



        1: {



            "dos": {



                "en": ["Meet government authorities or senior management", "Launch bold executive initiatives", "Perform morning Surya Arghya"],



                "hi": ["उच्च अधिकारियों या प्रबंधकों से भेंट करें", "नए प्रशासनिक निर्णय लें", "प्रातःकाल सूर्य अर्घ्य दें"],



                "gu": ["ઉચ્ચ અધિકારીઓ કે વડીલો સાથે બેઠક કરો", "નવા વહીવટી નિર્ણયો લો", "સવારે સૂર્યને અર્ઘ્ય આપો"],

                "kn": ['ಸರ್ಕಾರಿ ಅಧಿಕಾರಿಗಳು ಅಥವಾ ಹಿರಿಯ ನಿರ್ವಹಣೆಯನ್ನು ಭೇಟಿ ಮಾಡಿ', 'ದಪ್ಪ ಕಾರ್ಯಕಾರಿ ಉಪಕ್ರಮಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ', 'ಬೆಳಿಗ್ಗೆ ಸೂರ್ಯ ಅರ್ಘ್ಯ ಮಾಡಿ'],
                "mr": ['सरकारी अधिकारी किंवा वरिष्ठ व्यवस्थापनाला भेटा', 'धाडसी कार्यकारी उपक्रम लाँच करा', 'सकाळी सूर्य अर्घ्य करावे']



            },



            "donts": {



                "en": ["Avoid ego friction with colleagues", "Do not ignore cardiovascular health or blood pressure"],



                "hi": ["सहकर्मियों से अहंकार का टकराव न करें", "रक्तचाप व हृदय स्वास्थ्य की अनदेखी न करें"],



                "gu": ["સાથીદારો સાથે અહંકારનો ટકરાવ ટાળવો", "બ્લડ પ્રેશર બાબતે બેદરકાર ન રહેવું"],

                "kn": ['ಸಹೋದ್ಯೋಗಿಗಳೊಂದಿಗೆ ಅಹಂಕಾರದ ಘರ್ಷಣೆಯನ್ನು ತಪ್ಪಿಸಿ', 'ಹೃದಯರಕ್ತನಾಳದ ಆರೋಗ್ಯ ಅಥವಾ ರಕ್ತದೊತ್ತಡವನ್ನು ನಿರ್ಲಕ್ಷಿಸಬೇಡಿ'],
                "mr": ['सहकाऱ्यांसोबत अहंकाराचे घर्षण टाळा', 'हृदय व रक्तवाहिन्यासंबंधी आरोग्य किंवा रक्तदाबाकडे दुर्लक्ष करू नका']



            }



        },



        2: {



            "dos": {



                "en": ["Sign partnership agreements", "Focus on creative design and marketing", "Spend quality time with mother"],



                "hi": ["साझेदारी के अनुबंध संपन्न करें", "रचनात्मक व कलात्मक कार्यों पर ध्यान दें", "माता की सेवा करें"],



                "gu": ["ભાગીદારીના કરારો પૂરા કરો", "કલાત્મક અને ડિઝાઇનિંગ કાર્યો કરો", "માતાની સેવા-આશીર્વાદ લો"],

                "kn": ['ಪಾಲುದಾರಿಕೆ ಒಪ್ಪಂದಗಳಿಗೆ ಸಹಿ ಮಾಡಿ', 'ಸೃಜನಶೀಲ ವಿನ್ಯಾಸ ಮತ್ತು ಮಾರ್ಕೆಟಿಂಗ್ ಮೇಲೆ ಕೇಂದ್ರೀಕರಿಸಿ', 'ತಾಯಿಯೊಂದಿಗೆ ಗುಣಮಟ್ಟದ ಸಮಯವನ್ನು ಕಳೆಯಿರಿ'],
                "mr": ['भागीदारी करारांवर स्वाक्षरी करा', 'क्रिएटिव्ह डिझाइन आणि मार्केटिंगवर लक्ष केंद्रित करा', 'आईसोबत दर्जेदार वेळ घालवा']



            },



            "donts": {



                "en": ["Avoid mood swings and over-thinking", "Refrain from taking major financial decisions late at night"],



                "hi": ["मानसिक चंचलता व अवसाद से बचें", "देर रात में कोई बड़ा आर्थिक फैसला न लें"],



                "gu": ["મૂડ સ્વિંગ્સ અને વધુ પડતો વિચાર ટાળવો", "મોડી રાત્રે કોઈ મોટો નાણાકીય નિર્ણય ન લેવો"],

                "kn": ['ಮೂಡ್ ಸ್ವಿಂಗ್ ಮತ್ತು ಅತಿಯಾಗಿ ಯೋಚಿಸುವುದನ್ನು ತಪ್ಪಿಸಿ', 'ತಡರಾತ್ರಿಯಲ್ಲಿ ಪ್ರಮುಖ ಹಣಕಾಸಿನ ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುವುದನ್ನು ತಪ್ಪಿಸಿ'],
                "mr": ['मूड स्विंग आणि अतिविचार टाळा', 'रात्री उशिरा मोठे आर्थिक निर्णय घेणे टाळा']



            }



        },



        3: {



            "dos": {



                "en": ["Take blessings from mentors, teachers, and gurus", "Enroll in high-value education/certifications", "Offer yellow sweets/chana to cows"],



                "hi": ["गुरुजनों व आचार्यों का आशीर्वाद लें", "ज्ञानवर्धक कोर्स या प्रमाणन आरंभ करें", "गुरुवार को गाय को चना-गुड़ खिलाएं"],



                "gu": ["ગુરુજનો અને વડીલોના આશીર્વાદ લો", "જ્ઞાનવર્ધક અભ્યાસ કે કોર્સ શરૂ કરો", "ગાયને ચણા-ગોળ અર્પણ કરો"],

                "kn": ['ಮಾರ್ಗದರ್ಶಕರು, ಶಿಕ್ಷಕರು ಮತ್ತು ಗುರುಗಳಿಂದ ಆಶೀರ್ವಾದ ಪಡೆಯಿರಿ', 'ಉನ್ನತ-ಮೌಲ್ಯದ ಶಿಕ್ಷಣ/ಪ್ರಮಾಣೀಕರಣಗಳಲ್ಲಿ ನೋಂದಾಯಿಸಿ', 'ಹಸುಗಳಿಗೆ ಹಳದಿ ಸಿಹಿ/ಚನವನ್ನು ಅರ್ಪಿಸಿ'],
                "mr": ['गुरू, शिक्षक आणि गुरू यांचे आशीर्वाद घ्या', 'उच्च-मूल्य शिक्षण/प्रमाणपत्रांमध्ये नावनोंदणी करा', 'गायींना पिवळी मिठाई / चणे अर्पण करा']



            },



            "donts": {



                "en": ["Do not compromise on business ethics", "Avoid overeating sweets or heavy foods"],



                "hi": ["व्यापारिक नैतिकता से समझौता न करें", "अत्यधिक मीठे या भारी भोजन से बचें"],



                "gu": ["વેપારની નૈતિકતા સાથે બાંધછોડ ન કરવી", "વધુ પડતો ભારે ખોરાક ટાળવો"],

                "kn": ['ವ್ಯಾಪಾರ ನೀತಿಗಳಲ್ಲಿ ರಾಜಿ ಮಾಡಿಕೊಳ್ಳಬೇಡಿ', 'ಸಿಹಿತಿಂಡಿಗಳು ಅಥವಾ ಭಾರೀ ಆಹಾರವನ್ನು ಅತಿಯಾಗಿ ತಿನ್ನುವುದನ್ನು ತಪ್ಪಿಸಿ'],
                "mr": ['व्यावसायिक नीतिमत्तेशी तडजोड करू नका', 'मिठाई किंवा जड पदार्थ खाणे टाळा']



            }



        },



        4: {



            "dos": {



                "en": ["Harness technology and modern automation tools", "Explore foreign tie-ups or digital expansion", "Worship Lord Ganesha to remove obstacles"],



                "hi": ["आधुनिक तकनीकी व डिजिटल उपकरणों का उपयोग करें", "विदेशी संपर्कों पर काम करें", "भगवान गणेश की आराधना करें"],



                "gu": ["નવીન ટેકનોલોજી અને ડિજિટલ સાધનો વાપરો", "વિદેશી સંપર્કો પર કામ કરો", "ભગવાન ગણેશની પૂજા કરો"],

                "kn": ['ಹಾರ್ನೆಸ್ ತಂತ್ರಜ್ಞಾನ ಮತ್ತು ಆಧುನಿಕ ಯಾಂತ್ರೀಕೃತಗೊಂಡ ಉಪಕರಣಗಳು', 'ವಿದೇಶಿ ಟೈ-ಅಪ್\u200cಗಳು ಅಥವಾ ಡಿಜಿಟಲ್ ವಿಸ್ತರಣೆಗಳನ್ನು ಅನ್ವೇಷಿಸಿ', 'ಅಡೆತಡೆಗಳನ್ನು ನಿವಾರಿಸಲು ಗಣೇಶನ ಆರಾಧನೆ ಮಾಡಿ'],
                "mr": ['हार्नेस तंत्रज्ञान आणि आधुनिक ऑटोमेशन साधने', 'परदेशी टाय-अप किंवा डिजिटल विस्तार एक्सप्लोर करा', 'अडथळे दूर करण्यासाठी गणेशाची आराधना करा']



            },



            "donts": {



                "en": ["Do not purchase vehicle/gadgets purely in personal name", "Avoid unverified speculative schemes"],



                "hi": ["वाहन या गैजेट केवल अपने अकेले नाम पर न खरीदें", "सट्टेबाजी और अनिश्चित योजनाओं से दूर रहें"],



                "gu": ["વાહન ફક્ત પોતાના એકલા નામે ન ખરીદવું", "સટ્ટાકીય કે અજાણી સ્કીમોથી દૂર રહેવું"],

                "kn": ['ವಾಹನ/ಗ್ಯಾಜೆಟ್\u200cಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ವೈಯಕ್ತಿಕ ಹೆಸರಿನಲ್ಲಿ ಖರೀದಿಸಬೇಡಿ', 'ಪರಿಶೀಲಿಸದ ಊಹಾತ್ಮಕ ಯೋಜನೆಗಳನ್ನು ತಪ್ಪಿಸಿ'],
                "mr": ['निव्वळ वैयक्तिक नावाने वाहन/गॅजेट्स खरेदी करू नका', 'असत्यापित सट्टा योजना टाळा']



            }



        },



        5: {



            "dos": {



                "en": ["Close sales deals and client contracts", "Organize budgets and optimize cash flows", "Offer green fodder to cows on Wednesday"],



                "hi": ["व्यापारिक सौदों व अनुबंधों पर हस्ताक्षर करें", "वित्तीय बजट व्यवस्थित करें", "बुधवार को गाय को हरा चारा खिलाएं"],



                "gu": ["વેપારી ડીલ અને ગ્રાહક કરારો પાકા કરો", "બજેટ અને રોકડ વ્યવહારો ગોઠવો", "બુધવારે ગાયને લીલું ઘાસ ખવડાવો"],

                "kn": ['ಮಾರಾಟ ವ್ಯವಹಾರಗಳು ಮತ್ತು ಕ್ಲೈಂಟ್ ಒಪ್ಪಂದಗಳನ್ನು ಮುಚ್ಚಿ', 'ಬಜೆಟ್ ಅನ್ನು ಆಯೋಜಿಸಿ ಮತ್ತು ನಗದು ಹರಿವುಗಳನ್ನು ಉತ್ತಮಗೊಳಿಸಿ', 'ಬುಧವಾರ ಹಸುಗಳಿಗೆ ಹಸಿರು ಮೇವನ್ನು ನೀಡಿ'],
                "mr": ['विक्री सौदे आणि ग्राहक करार बंद करा', 'बजेट आयोजित करा आणि रोख प्रवाह ऑप्टिमाइझ करा', 'बुधवारी गाईंना हिरवा चारा अर्पण करा']



            },



            "donts": {



                "en": ["Avoid sharp, blunt or sarcastic speech", "Do not scatter focus across too many tasks"],



                "hi": ["कड़वी या व्यंग्यपूर्ण वाणी से बचें", "एक साथ बहुत अधिक कार्यों में ध्यान न भटकाएं"],



                "gu": ["કડવી કે કટાક્ષભરી વાણી ટાળવી", "એકસાથે બહુ બધા કામોમાં ધ્યાન ન વહેંચવું"],

                "kn": ['ತೀಕ್ಷ್ಣವಾದ, ಮೊಂಡಾದ ಅಥವಾ ವ್ಯಂಗ್ಯ ಭಾಷಣವನ್ನು ತಪ್ಪಿಸಿ', 'ಹಲವಾರು ಕಾರ್ಯಗಳಲ್ಲಿ ಗಮನವನ್ನು ಹರಡಬೇಡಿ'],
                "mr": ['तीक्ष्ण, बोथट किंवा व्यंग्यात्मक बोलणे टाळा', 'अनेक कार्यांमध्ये लक्ष केंद्रित करू नका']



            }



        },



        6: {



            "dos": {



                "en": ["Purchase lifestyle assets, gifts, and fine clothing", "Host celebratory social gatherings", "Respect and support female associates"],



                "hi": ["सौंदर्य सामग्री, वस्त्र व उपहार क्रय करें", "पारिवारिक व सामाजिक उत्सव आयोजित करें", "स्त्री वर्ग का सम्मान करें"],



                "gu": ["નવા વસ્ત્રો, આભૂષણો કે ભેટની ખરીદી કરો", "કૌટુંબિક પ્રસંગોનું આયોજન કરો", "સ્ત્રીઓનું સન્માન અને સહયોગ કરો"],

                "kn": ['ಜೀವನಶೈಲಿ ಸ್ವತ್ತುಗಳು, ಉಡುಗೊರೆಗಳು ಮತ್ತು ಉತ್ತಮ ಉಡುಪುಗಳನ್ನು ಖರೀದಿಸಿ', 'ಸಂಭ್ರಮದ ಸಾಮಾಜಿಕ ಕೂಟಗಳನ್ನು ಆಯೋಜಿಸಿ', 'ಮಹಿಳಾ ಸಹಚರರನ್ನು ಗೌರವಿಸಿ ಮತ್ತು ಬೆಂಬಲಿಸಿ'],
                "mr": ['जीवनशैली मालमत्ता, भेटवस्तू आणि उत्तम कपडे खरेदी करा', 'उत्सव सामाजिक मेळावे आयोजित करा', 'महिला सहकार्यांचा आदर आणि समर्थन करा']



            },



            "donts": {



                "en": ["Do not indulge in wasteful luxury expenditures", "Avoid frivolous romantic entanglements"],



                "hi": ["दिखावे और फिजूलखर्ची से बचें", "अनावश्यक वासनात्मक आकर्षणों से दूर रहें"],



                "gu": ["ખોટા દેખાડા અને ઉડાઉ ખર્ચા ટાળવા", "અનૈતિક આકર્ષણોથી દૂર રહેવું"],

                "kn": ['ವ್ಯರ್ಥವಾದ ಐಷಾರಾಮಿ ಖರ್ಚುಗಳಲ್ಲಿ ತೊಡಗಬೇಡಿ', 'ಕ್ಷುಲ್ಲಕ ಪ್ರಣಯ ತೊಡಕುಗಳನ್ನು ತಪ್ಪಿಸಿ'],
                "mr": ['फालतू चैनीच्या खर्चात गुंतू नका', 'फालतू रोमँटिक गुंता टाळा']



            }



        },



        7: {



            "dos": {



                "en": ["Dedicate time to spiritual research, mantras, and yoga", "Undertake peaceful retreat journeys", "Donate to orphanages or feed street animals"],



                "hi": ["मंत्र साधना, योग व शोध कार्यों में समय लगाएं", "तीर्थ यात्रा या शांत स्थलों का भ्रमण करें", "अनाथों को दान दें या मूक जीवों को भोजन कराएं"],



                "gu": ["મંત્ર સાધના, ધ્યાન અને સંશોધનમાં સમય આપો", "તીર્થયાત્રા કે શાંત સ્થળે પ્રવાસ કરો", "અનાથોને દાન આપો અને અબોલ જીવોને ચણ નાખો"],

                "kn": ['ಆಧ್ಯಾತ್ಮಿಕ ಸಂಶೋಧನೆ, ಮಂತ್ರಗಳು ಮತ್ತು ಯೋಗಕ್ಕೆ ಸಮಯವನ್ನು ಮೀಸಲಿಡಿ', 'ಶಾಂತಿಯುತ ಹಿಮ್ಮೆಟ್ಟುವ ಪ್ರಯಾಣವನ್ನು ಕೈಗೊಳ್ಳಿ', 'ಅನಾಥಾಶ್ರಮಗಳಿಗೆ ದಾನ ಮಾಡಿ ಅಥವಾ ಬೀದಿ ಪ್ರಾಣಿಗಳಿಗೆ ಆಹಾರ ನೀಡಿ'],
                "mr": ['आध्यात्मिक संशोधन, मंत्र आणि योगासनांना वेळ द्या', 'शांततापूर्ण माघारी प्रवास करा', 'अनाथाश्रमांना देणगी द्या किंवा रस्त्यावरील प्राण्यांना खायला द्या']



            },



            "donts": {



                "en": ["Avoid over-analyzing past events or suspecting close ones", "Do not isolate yourself completely"],



                "hi": ["अतीत की बातों का बाल की खाल न निकालें", "दूसरों पर अकारण संदेह न करें"],



                "gu": ["ભૂતકાળની વાતોનું વધુ વિશ્લેષણ ન કરવું", "બીજા પર અકારણ શંકા ન કરવી"],

                "kn": ['ಹಿಂದಿನ ಘಟನೆಗಳನ್ನು ಅತಿಯಾಗಿ ವಿಶ್ಲೇಷಿಸುವುದನ್ನು ತಪ್ಪಿಸಿ ಅಥವಾ ಆಪ್ತರನ್ನು ಅನುಮಾನಿಸಬೇಡಿ', 'ನಿಮ್ಮನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಪ್ರತ್ಯೇಕಿಸಬೇಡಿ'],
                "mr": ['भूतकाळातील घटनांचे अतिविश्लेषण करणे किंवा जवळच्या व्यक्तींवर संशय घेणे टाळा', 'स्वतःला पूर्णपणे अलग ठेवू नका']



            }



        },



        8: {



            "dos": {



                "en": ["Execute rigorous physical and professional duties", "Invest in long-term blue-chip assets and real estate", "Help laborers and underprivileged persons on Saturday"],



                "hi": ["कठोर परिश्रम व संगठित कार्यशैली अपनाएं", "दीर्घकालिक अचल संपत्ति पर विचार करें", "शनिवार को निर्धनों या श्रमिकों को भोजन/वस्त्र दें"],



                "gu": ["શિસ્તબદ્ધ અને યોજનાબદ્ધ મહેનત કરો", "લાંબા ગાળાના રોકાણ અને જમીન-મકાન બાબતે આગળ વધો", "શનિવારે શ્રમિકો અને ગરીબોને મદદ કરો"],

                "kn": ['ಕಠಿಣ ದೈಹಿಕ ಮತ್ತು ವೃತ್ತಿಪರ ಕರ್ತವ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಿ', 'ದೀರ್ಘಾವಧಿಯ ಬ್ಲೂ-ಚಿಪ್ ಸ್ವತ್ತುಗಳು ಮತ್ತು ರಿಯಲ್ ಎಸ್ಟೇಟ್\u200cನಲ್ಲಿ ಹೂಡಿಕೆ ಮಾಡಿ', 'ಶನಿವಾರದಂದು ಕಾರ್ಮಿಕರು ಮತ್ತು ಹಿಂದುಳಿದ ವ್ಯಕ್ತಿಗಳಿಗೆ ಸಹಾಯ ಮಾಡಿ'],
                "mr": ['कठोर शारीरिक आणि व्यावसायिक कर्तव्ये पार पाडा', 'दीर्घकालीन ब्लू-चिप मालमत्ता आणि रिअल इस्टेटमध्ये गुंतवणूक करा', 'शनिवारी मजूर आणि वंचित व्यक्तींना मदत करा']



            },



            "donts": {



                "en": ["Avoid quick-rich shortcuts or speculative trading", "Refrain from buying iron items on Saturdays"],



                "hi": ["सट्टेबाजी व शीघ्र धन कमाने के प्रलोभन से बचें", "शनिवार को लोहे का फर्नीचर या धातु न खरीदें"],



                "gu": ["ઝડપી પૈસા કમાવાના શોર્ટકટ ટાળવા", "શનિવારે લોખંડની ચીજવસ્તુઓ ન ખરીદવી"],

                "kn": ['ತ್ವರಿತ-ಸಮೃದ್ಧ ಶಾರ್ಟ್\u200cಕಟ್\u200cಗಳು ಅಥವಾ ಊಹಾತ್ಮಕ ವ್ಯಾಪಾರವನ್ನು ತಪ್ಪಿಸಿ', 'ಶನಿವಾರದಂದು ಕಬ್ಬಿಣದ ವಸ್ತುಗಳನ್ನು ಖರೀದಿಸುವುದನ್ನು ತಪ್ಪಿಸಿ'],
                "mr": ['द्रुत-श्रीमंत शॉर्टकट किंवा सट्टा व्यापार टाळा', 'शनिवारी लोखंडी वस्तू खरेदी करणे टाळा']



            }



        },



        9: {



            "dos": {



                "en": ["Take decisive executive decisions", "Engage in energetic fitness, sports, or property deals", "Recite Hanuman Chalisa daily"],



                "hi": ["साहसिक व त्वरित निर्णय लें", "भूमि सौदों व शारीरिक फिटनेस पर ध्यान दें", "प्रतिदिन श्री हनुमान चालीसा का पाठ करें"],



                "gu": ["સાહસિક અને ત્વરિત નિર્ણયો લો", "જમીન-મિલકતના સોદા અને સ્વાસ્થ્ય પર ધ્યાન આપો", "રોજેરોજ શ્રી હનુમાન ચાલીસાનો પાઠ કરો"],

                "kn": ['ನಿರ್ಣಾಯಕ ಕಾರ್ಯನಿರ್ವಾಹಕ ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ', 'ಶಕ್ತಿಯುತ ಫಿಟ್ನೆಸ್, ಕ್ರೀಡೆಗಳು ಅಥವಾ ಆಸ್ತಿ ವ್ಯವಹಾರಗಳಲ್ಲಿ ತೊಡಗಿಸಿಕೊಳ್ಳಿ', 'ಪ್ರತಿದಿನ ಹನುಮಾನ್ ಚಾಲೀಸಾ ಪಠಿಸಿ'],
                "mr": ['निर्णायक कार्यकारी निर्णय घ्या', 'उत्साही फिटनेस, खेळ किंवा मालमत्ता सौद्यांमध्ये व्यस्त रहा', 'रोज हनुमान चालिसाचा पाठ करा']



            },



            "donts": {



                "en": ["Avoid hot-headed arguments and rash driving", "Control blood pressure and avoid excess salt on Tuesday"],



                "hi": ["क्रोध, उग्र बहस और तेज वाहन चलाने से बचें", "मंगलवार को नमक का कम सेवन करें"],



                "gu": ["ઉગ્ર બોલાચાલી અને ઝડપી વાહન ચલાવવું ટાળવું", "મંગળવારે મીઠાનું સેવન ઓછું કરવું"],

                "kn": ['ಬಿಸಿ-ತಲೆಯ ವಾದಗಳನ್ನು ಮತ್ತು ದುಡುಕಿನ ಚಾಲನೆಯನ್ನು ತಪ್ಪಿಸಿ', 'ರಕ್ತದೊತ್ತಡವನ್ನು ನಿಯಂತ್ರಿಸಿ ಮತ್ತು ಮಂಗಳವಾರ ಹೆಚ್ಚುವರಿ ಉಪ್ಪನ್ನು ತಪ್ಪಿಸಿ'],
                "mr": ['डोक्यातले वाद आणि रॅश ड्रायव्हिंग टाळा', 'मंगळवारी रक्तदाब नियंत्रित ठेवा आणि जास्त मीठ टाळा']



            }



        }



    }



    



    # 9-Phase Roadmap Assembly



    pd_roadmap = []



    for idx, p in enumerate(pd_info["periods"], 1):



        p_num = p["number"]



        p_planet = PLANET_INFO[p_num][lang]["planet"]



        p_tone = "Auspicious (+)" if p_num in [1, 3, 5, 6] else ("Favorable" if p_num in [7, 8] else "Dynamic / Caution")



        if lang == "hi":



            p_tone = "अत्यंत शुभ (+)" if p_num in [1, 3, 5, 6] else ("अनुकूल" if p_num in [7, 8] else "सावधानी / ऊर्जा")



        elif lang == "gu":



            p_tone = "અતિ શુભ (+)" if p_num in [1, 3, 5, 6] else ("સાનુકૂળ" if p_num in [7, 8] else "સાવચેતી / સક્રિય")



            



        pd_roadmap.append({



            "phase": idx,



            "number": p_num,



            "planet": p_planet,



            "duration_days": p["duration_days"],



            "start_str": p["start_str"],



            "end_str": p["end_str"],



            "is_active": p["is_active"],



            "tone": p_tone



        })







    return {



        "mahadasha": {



            "title": UI_TEXT[lang]["tier_mahadasha_title"],



            "number": active_md_num,



            "planet": active_md_planet,



            "duration": f"{md_duration} Years",



            "start_str": md_start_str,



            "end_str": md_end_str,



            "financial_tone": "Expansive (+)" if is_md_fin_fav else "Consolidating / Hedged (-)",



            "description": md_descriptions[active_md_num][lang],



            "rule_note": "Rule: If Mahadasha activates numbers +3, +5, +6, or +8, finance and status expand exponentially; while challenging numbers advise protective asset hedging."



        },



        "antardasha": {



            "title": UI_TEXT[lang]["tier_antardasha_title"],



            "number": active_ad_num,



            "planet": active_ad_planet,



            "duration": "1 Year (Annual)",



            "start_str": ad_start_str,



            "end_str": ad_end_str,



            "annual_theme": ad_annual_themes[active_ad_num][lang],



            "travel_forecast": "High probability of domestic or foreign journey" if has_travel_in_ad else "Standard local travel",



            "asset_forecast": "Favorable annual alignment for real estate or vehicle acquisition" if has_property_in_ad else "Maintain existing assets"



        },



        "pratyantar_dasha": {



            "title": UI_TEXT[lang]["tier_pratyantar_title"],



            "number": active_pd_num,



            "planet": active_pd_planet,



            "duration_days": pd_days,



            "start_str": pd_start_str,



            "end_str": pd_end_str,



            "dos": pd_dos_donts[active_pd_num]["dos"][lang],



            "donts": pd_dos_donts[active_pd_num]["donts"][lang]



        },



        "pd_roadmap": pd_roadmap



    }







def attach_domain_timing_windows(



    preds: Dict[str, Dict[str, Any]],



    natal_counts: Dict[int, int],



    dn: int,



    lifetime_ad: List[Dict[str, Any]],



    pd_info: Dict[str, Any],



    md_info: Dict[str, Any],



    lang: str,



    power_info: Optional[Dict[str, Any]] = None,



    no_pd_vibes: Optional[Dict[int, str]] = None,



) -> None:



    """



    Enriches all 8 domain predictions with exact upcoming Mahadasha, Antardasha (year/date),



    and Pratyantar Dasha (month/date) activation windows based on the native's Birth Grid.



    """



    domain_triggers = {



        "finance": {3, 5, 6, 8, 1},



        "property": {1, 4, 6, 8},



        "vehicle": {4, 6},



        "education": {1, 3, 5, 7},



        "travel": {4, 5, 7},



        "litigation": {4, 8, 9},



        "relationship": {2, 3, 6, 7},



        "health": {2, 4, 8, 9},



    }







    lbls = {



        "en": {



            "pd": "This Year (Pratyantar Months)",



            "ad": "Upcoming Years (MD/AD)",



            "md": "Mahadasha Cycle",



            "none_pd": "Steady baseline (no sharp spike this year)",



            "none_ad": "Neutral baseline across next 10 years",



            "lit_note": "Caution windows",



            "hlth_note": "Watch-out / care windows",



        },



        "hi": {



            "pd": "इस वर्ष के महीने (प्रत्यंतर दशा)",



            "ad": "आगामी वर्ष (महादशा / अंतर्दशा)",



            "md": "महादशा चक्र",



            "none_pd": "इस वर्ष सामान्य स्थिति",



            "none_ad": "आगामी 10 वर्षों में सामान्य गति",



            "lit_note": "सावधानी की अवधि",



            "hlth_note": "स्वास्थ्य सतर्कता अवधि",



        },



        "gu": {



            "pd": "આ વર્ષના મહિનાઓ (પ્રત્યંતર દશા)",



            "ad": "આગામી વર્ષો (મહાદશા / અંતર્દશા)",



            "md": "મહાદશા ચક્ર",



            "none_pd": "આ વર્ષે સામાન્ય સ્થિતિ",



            "none_ad": "આગામી 10 વર્ષમાં સામાન્ય ગતિ",



            "lit_note": "સાવચેતીનો સમયગાળો",



            "hlth_note": "સ્વાસ્થ્ય કાળજી સમયગાળો",



        },

        "kn": {

        "pd": 'ಈ ವರ್ಷ (ಪ್ರತ್ಯಂತರ ತಿಂಗಳುಗಳು)',

        "ad": 'ಮುಂಬರುವ ವರ್ಷಗಳು (MD/AD)',

        "md": 'ಮಹಾದಶಾ ಸೈಕಲ್',

        "none_pd": 'ಸ್ಥಿರವಾದ ಬೇಸ್\u200cಲೈನ್ (ಈ ವರ್ಷ ಯಾವುದೇ ತೀಕ್ಷ್ಣವಾದ ಸ್ಪೈಕ್ ಇಲ್ಲ)',

        "none_ad": 'ಮುಂದಿನ 10 ವರ್ಷಗಳಲ್ಲಿ ತಟಸ್ಥ ಬೇಸ್\u200cಲೈನ್',

        "lit_note": 'ಎಚ್ಚರಿಕೆಯ ಕಿಟಕಿಗಳು',

        "hlth_note": 'ವಾಚ್-ಔಟ್ / ಕೇರ್ ವಿಂಡೋಗಳು'

    },
        "mr": {
        "pd": 'या वर्षी (प्रत्यंतर महिने)',
        "ad": 'आगामी वर्षे (MD/AD)',
        "md": 'महादशा सायकल',
        "none_pd": 'स्थिर आधाररेखा (या वर्षी तीव्र वाढ नाही)',
        "none_ad": 'पुढील 10 वर्षांमध्ये तटस्थ आधाररेखा',
        "lit_note": 'सावधगिरीच्या खिडक्या',
        "hlth_note": 'वॉच-आउट / काळजी खिडक्या'
    }



    }.get(lang, {



        "pd": "This Year (Pratyantar Months)",



        "ad": "Upcoming Years (MD/AD)",



        "md": "Mahadasha Cycle",



        "none_pd": "Steady baseline",



        "none_ad": "Neutral baseline",



        "lit_note": "Caution windows",



        "hlth_note": "Watch-out windows",



    })







    act_idx = next((i for i, r in enumerate(lifetime_ad) if r.get("is_active")), 0)



    upcoming_ads = lifetime_ad[act_idx : act_idx + 10]



    all_pds = pd_info.get("periods", [])



    all_mds = md_info.get("all_periods", [])



    act_md_idx = next((i for i, p in enumerate(all_mds) if p.get("is_active")), 0)



    upcoming_mds = all_mds[act_md_idx : act_md_idx + 4]







    for key, pdata in preds.items():



        trigs = domain_triggers.get(key, {1, 3, 5, 6})







        pd_hits = []



        for pd in all_pds:



            if pd.get("number") in trigs:



                s_d = pd.get("start_str", "").replace("/", "-")



                e_d = pd.get("end_str", "").replace("/", "-")



                pd_hits.append(f"PD {pd['number']} ({s_d} – {e_d})")



        pd_str = ", ".join(pd_hits[:3]) if pd_hits else lbls["none_pd"]







        ad_hits = []



        for row in upcoming_ads:



            md_n, ad_n = row["md"], row["ad"]



            if key == "litigation":



                comb = dict(natal_counts)



                comb[md_n] = comb.get(md_n, 0) + 1



                comb[ad_n] = comb.get(ad_n, 0) + 1



                v = evaluate_vibrations(comb, dn)



                hit = (comb.get(9, 0) > 0 and comb.get(4, 0) > 0) or (comb.get(5, 0) > 0 and comb.get(4, 0) > 0) or (v.get(6) == "-")



            else:



                hit = (ad_n in trigs) or (md_n in trigs and ad_n in (1, 3, 5, 6, 8, 9))



            if hit:



                s_ad = row.get("from_str", row.get("start_str", ""))



                e_ad = row.get("to_str", row.get("end_str", ""))



                ad_hits.append(f"{row['year']} [MD {md_n}/AD {ad_n}: {s_ad} – {e_ad}]")



        ad_str = "; ".join(ad_hits[:3]) if ad_hits else lbls["none_ad"]







        md_hits = []



        for mp in upcoming_mds:



            if mp.get("number") in trigs:



                s_d = mp.get("start_str", "").replace("/", "-")



                e_d = mp.get("end_str", "").replace("/", "-")



                md_hits.append(f"MD {mp['number']} ({s_d} – {e_d})")



        md_str = ", ".join(md_hits[:2]) if md_hits else (



            f"MD {upcoming_mds[0]['number']} ({upcoming_mds[0]['start_str'].replace('/', '-')} – {upcoming_mds[0]['end_str'].replace('/', '-')})"



            if upcoming_mds else ""



        )







        act_md = md_info.get("active", {}).get("number", dn)



        act_ad = upcoming_ads[0]["ad"] if upcoming_ads else dn



        act_pd = pd_info.get("active_pd", {}).get("number", dn)



        top_pd = pd_hits[0] if pd_hits else ""



        top_ad = ad_hits[0] if ad_hits else ""



        top_md = md_hits[0] if md_hits else (md_str or "")







        def _pwr_tag(num: int, for_career_fin: bool = False) -> str:



            if not power_info:



                return ""



            w = power_info.get("weights", {}).get(num, 10.0)



            tier = (



                {"en": "High", "hi": "प्रबल", "gu": "પ્રબળ", "kn": 'ಹೆಚ್ಚು', "mr": 'उच्च'}[lang]



                if w >= 30 else



                ({"en": "Moderate", "hi": "मध्यम", "gu": "મધ્યમ", "kn": 'ಮಧ್ಯಮ', "mr": 'मध्यम'}[lang] if w >= 15 else {"en": "Mild", "hi": "हल्का", "gu": "હળવો", "kn": 'ಸೌಮ್ಯ', "mr": 'सौम्य'}[lang])



            )



            pol = "+" if (for_career_fin and num == dn) else ((no_pd_vibes or {}).get(num, "+"))



            pol_lbl = (



                {"en": "Positive", "hi": "शुभ", "gu": "શુભ", "kn": 'ಧನಾತ್ಮಕ', "mr": 'सकारात्मक'}[lang]



                if pol == "+" else



                {"en": "Caution", "hi": "सावधानी", "gu": "સાવચેતી", "kn": 'ಎಚ್ಚರಿಕೆ', "mr": 'खबरदारी'}[lang]



            )



            return f"{w}% · {tier} {pol_lbl}"







        md_tag = _pwr_tag(act_md, key in ("finance", "education"))



        ad_tag = _pwr_tag(act_ad, key in ("finance", "education"))



        pwr_ctx = ""



        if md_tag and ad_tag:



            dn_p = (power_info or {}).get("dn_power", 40.0)



            cf_p = (power_info or {}).get("career_finance_pos_power", 50.0)



            if key in ("finance", "education"):



                pwr_ctx = {



                    "en": f" [Power Impact: MD {act_md} ({md_tag}), AD {act_ad} ({ad_tag}) · Destiny No. {dn} ({dn_p}%) is always positive for Career & Finance — overall {cf_p}% supportive.]",



                    "hi": f" [शक्ति प्रभाव: MD {act_md} ({md_tag}), AD {act_ad} ({ad_tag}) · भाग्यांक {dn} ({dn_p}%) करियर व वित्त के लिए सदैव शुभ (कुल {cf_p}% अनुकूल)।]",



                    "gu": f" [પાવર પ્રભાવ: MD {act_md} ({md_tag}), AD {act_ad} ({ad_tag}) · ભાગ્યાંક {dn} ({dn_p}%) કરિયર અને નાણાં માટે હંમેશા શુભ (કુલ {cf_p}% અનુકૂળ).]",

                    "kn": f"[ಪವರ್ ಇಂಪ್ಯಾಕ್ಟ್: MD {act_md} ( {md_tag} ), AD {act_ad} ( {ad_tag} ) · ಡೆಸ್ಟಿನಿ ಸಂಖ್ಯೆ",
                    "mr": f"[पॉवर इम्पॅक्ट: MD {act_md} ( {md_tag} ), AD {act_ad} ( {ad_tag} ) · डेस्टिनी क्र. {dn} ( {dn_p} %) करिअर आणि फायनान्ससाठी नेहमीच सकारात्मक असतो — एकूणच {cf_p} % सहाय्यक.]"



                }[lang]



            else:



                pwr_ctx = {



                    "en": f" [Power Impact: MD {act_md} ({md_tag}), AD {act_ad} ({ad_tag}) — lower power means milder effect, higher power means stronger effect.]",



                    "hi": f" [शक्ति प्रभाव: MD {act_md} ({md_tag}), AD {act_ad} ({ad_tag}) — कम शक्ति का प्रभाव हल्का और अधिक शक्ति का प्रभाव प्रबल रहता है।]",



                    "gu": f" [પાવર પ્રભાવ: MD {act_md} ({md_tag}), AD {act_ad} ({ad_tag}) — ઓછા પાવરની અસર હળવી અને વધુ પાવરની અસર પ્રબળ રહે છે.]",

                    "kn": f"[ಪವರ್ ಇಂಪ್ಯಾಕ್ಟ್: MD {act_md} ( {md_tag} ), AD {act_ad} ( {ad_tag} ) - ಕಡಿಮೆ ಶಕ್ತಿ ಎಂದರೆ ಸೌಮ್ಯ ಪರಿಣಾಮ, ಹೆಚ್ಚಿನ ಶಕ್ತಿ ಎಂದರೆ ಬಲವಾದ ಪರಿಣಾಮ.]",
                    "mr": f"[पॉवर इम्पॅक्ट: MD {act_md} ( {md_tag} ), AD {act_ad} ( {ad_tag} ) — लोअर पॉवर म्हणजे सौम्य प्रभाव, जास्त पॉवर म्हणजे मजबूत प्रभाव.]"



                }[lang]







        DETAIL_ADVICE = {



            "finance": {



                "en": f" Currently under Mahadasha {act_md}, Antardasha {act_ad}, and Pratyantardasha {act_pd}, financial momentum rewards disciplined budgeting, avoiding impulsive speculative bets, and keeping liquid reserves steady." + (f" Key growth windows open around {top_pd or top_ad}." if (top_pd or top_ad) else ""),



                "hi": f" वर्तमान महादशा {act_md}, अंतर्दशा {act_ad} और प्रत्यंतर दशा {act_pd} में अनुशासित बचत, अनावश्यक जोखिम से बचाव और नियमित निवेश से आर्थिक स्थिरता मजबूत होगी।" + (f" प्रमुख उन्नति समय: {top_pd or top_ad}।" if (top_pd or top_ad) else ""),



                "gu": f" હાલની મહાદશા {act_md}, અંતર્દશા {act_ad} અને પ્રત્યંતર દશા {act_pd} દરમિયાન શિસ્તબદ્ધ બચત, જોખમી રોકાણથી બચાવ અને નિયમિત નાણાકીય આયોજનથી સ્થિર સમૃદ્ધિ મળશે." + (f" મુખ્ય શુભ સમય: {top_pd or top_ad}." if (top_pd or top_ad) else ""),

                "kn": f" Currently under Mahadasha {act_md}, Antardasha {act_ad}, and Pratyantardasha {act_pd}, financial momentum rewards disciplined budgeting, avoiding impulsive speculative bets, and keeping liquid reserves steady." + (f" Key growth windows open around {top_pd or top_ad}." if (top_pd or top_ad) else ""),
                "mr": f" Currently under Mahadasha {act_md}, Antardasha {act_ad}, and Pratyantardasha {act_pd}, financial momentum rewards disciplined budgeting, avoiding impulsive speculative bets, and keeping liquid reserves steady." + (f" Key growth windows open around {top_pd or top_ad}." if (top_pd or top_ad) else "")



            },



            "property": {



                "en": f" In the current MD {act_md} / AD {act_ad} cycle, verify title deeds, Vastu orientation (North-East/East light), and avoid rushed commitments." + (f" Favorable property alignment activates around {top_ad or top_pd}." if (top_ad or top_pd) else ""),



                "hi": f" वर्तमान MD {act_md} / AD {act_ad} चक्र में संपत्ति के कागजात की पूरी जांच, वास्तु दिशा का ध्यान और जल्दबाज़ी से बचाव लाभकारी रहेगा।" + (f" अनुकूल संपत्ति योग: {top_ad or top_pd}।" if (top_ad or top_pd) else ""),



                "gu": f" હાલના MD {act_md} / AD {act_ad} ચક્રમાં મિલકતના દસ્તાવેજોની પૂરી ચકાસણી, વાસ્તુ દિશાનું ધ્યાન અને ઉતાવળિયા નિર્ણયોથી બચવું લાભદાયી રહેશે." + (f" અનુકૂળ મિલકત યોગ: {top_ad or top_pd}." if (top_ad or top_pd) else ""),

                "kn": f" In the current MD {act_md} / AD {act_ad} cycle, verify title deeds, Vastu orientation (North-East/East light), and avoid rushed commitments." + (f" Favorable property alignment activates around {top_ad or top_pd}." if (top_ad or top_pd) else ""),
                "mr": f" In the current MD {act_md} / AD {act_ad} cycle, verify title deeds, Vastu orientation (North-East/East light), and avoid rushed commitments." + (f" Favorable property alignment activates around {top_ad or top_pd}." if (top_ad or top_pd) else "")



            },



            "vehicle": {



                "en": f" Under active PD {act_pd}, choose vehicle registration digits summing to your friendly numbers, keep regular servicing, and follow calm driving habits." + (f" Smooth purchase/upgrade timing: {top_pd or top_ad}." if (top_pd or top_ad) else ""),



                "hi": f" सक्रिय PD {act_pd} में अपने मित्र अंक के योग वाला वाहन नंबर चुनें, नियमित सर्विस कराएं और शांत ड्राइविंग अपनाएं।" + (f" वाहन क्रय हेतु शुभ समय: {top_pd or top_ad}।" if (top_pd or top_ad) else ""),



                "gu": f" સક્રિય PD {act_pd} માં તમારા મિત્ર અંકના સરવાળા વાળો વાહન નંબર પસંદ કરવો, નિયમિત સર્વિસ કરાવવી અને શાંત ડ્રાઇવિંગ જાળવવું." + (f" વાહન ખરીદી માટે શુભ સમય: {top_pd or top_ad}." if (top_pd or top_ad) else ""),

                "kn": f" Under active PD {act_pd}, choose vehicle registration digits summing to your friendly numbers, keep regular servicing, and follow calm driving habits." + (f" Smooth purchase/upgrade timing: {top_pd or top_ad}." if (top_pd or top_ad) else ""),
                "mr": f" Under active PD {act_pd}, choose vehicle registration digits summing to your friendly numbers, keep regular servicing, and follow calm driving habits." + (f" Smooth purchase/upgrade timing: {top_pd or top_ad}." if (top_pd or top_ad) else "")



            },



            "education": {



                "en": f" Your current MD {act_md} / AD {act_ad} / PD {act_pd} phase supports structured skill-building, certifications, and analytical mastery when paired with consistent daily study routines.",



                "hi": f" वर्तमान MD {act_md} / AD {act_ad} / PD {act_pd} चरण नियमित अभ्यास, नई कौशल-वृद्धि और तकनीकी/विश्लेषणात्मक विषयों में सफलता के लिए अनुकूल है।",



                "gu": f" હાલનો MD {act_md} / AD {act_ad} / PD {act_pd} તબક્કો નિયમિત અભ્યાસ, નવી કુશળતા વિકાસ અને વિશ્લેષણાત્મક વિષયોમાં પ્રગતિ માટે અનુકૂળ છે.",

                "kn": f"ನಿಮ್ಮ ಪ್ರಸ್ತುತ MD {act_md} / AD {act_ad} / PD {act_pd} ಹಂತವು ಸ್ಥಿರವಾದ ದೈನಂದಿನ ಅಧ್ಯಯನದ ದಿನಚರಿಗಳೊಂದಿಗೆ ಜೋಡಿಸಿದಾಗ ರಚನಾತ್ಮಕ ಕೌಶಲ್ಯ-ನಿರ್ಮಾಣ, ಪ್ರಮಾಣೀಕರಣಗಳು ಮತ್ತು ವಿಶ್ಲೇಷಣಾತ್ಮಕ ಪಾಂಡಿತ್ಯವನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.",
                "mr": f"तुमचा सध्याचा MD {act_md} / AD {act_ad} / PD {act_pd} टप्पा सुसंगत दैनंदिन अभ्यासाच्या दिनचर्येसह जोडलेले असताना संरचित कौशल्य-निर्माण, प्रमाणपत्रे आणि विश्लेषणात्मक प्रभुत्व यांना समर्थन देतो."



            },



            "travel": {



                "en": f" During MD {act_md} / AD {act_ad}, plan purposeful business or spiritual journeys with advance bookings and clear documentation." + (f" Notable travel activation appears around {top_pd or top_ad}." if (top_pd or top_ad) else ""),



                "hi": f" MD {act_md} / AD {act_ad} में व्यापारिक या आध्यात्मिक यात्राओं की पूर्व-योजना और दस्तावेजों की सुरक्षा पर ध्यान दें।" + (f" प्रमुख यात्रा संकेत: {top_pd or top_ad}।" if (top_pd or top_ad) else ""),



                "gu": f" MD {act_md} / AD {act_ad} દરમિયાન વ્યાપારિક કે આધ્યાત્મિક મુસાફરીનું અગાઉથી આયોજન અને દસ્તાવેજોની સુરક્ષા રાખવી." + (f" મુખ્ય મુસાફરી સમય: {top_pd or top_ad}." if (top_pd or top_ad) else ""),

                "kn": f" During MD {act_md} / AD {act_ad}, plan purposeful business or spiritual journeys with advance bookings and clear documentation." + (f" Notable travel activation appears around {top_pd or top_ad}." if (top_pd or top_ad) else ""),
                "mr": f" During MD {act_md} / AD {act_ad}, plan purposeful business or spiritual journeys with advance bookings and clear documentation." + (f" Notable travel activation appears around {top_pd or top_ad}." if (top_pd or top_ad) else "")



            },



            "litigation": {



                "en": f" In MD {act_md} / AD {act_ad} / PD {act_pd}, maintain written clarity in agreements, avoid verbal guarantees or third-party surety, and resolve minor disputes amicably." + (f" Stay extra vigilant around {top_ad or top_pd}." if (top_ad or top_pd) else ""),



                "hi": f" MD {act_md} / AD {act_ad} / PD {act_pd} में सभी समझौतों को लिखित व स्पष्ट रखें, किसी की गारंटी लेने से बचें और विवादों को संवाद से सुलझाएं।" + (f" विशेष सावधानी अवधि: {top_ad or top_pd}।" if (top_ad or top_pd) else ""),



                "gu": f" MD {act_md} / AD {act_ad} / PD {act_pd} માં તમામ કરારો લેખિત અને સ્પષ્ટ રાખવા, ત્રાહિત વ્યક્તિની જામીનગીરી ટાળવી અને વિવાદો શાંતિથી ઉકેલવા." + (f" ખાસ સાવચેતીનો સમય: {top_ad or top_pd}." if (top_ad or top_pd) else ""),

                "kn": f" In MD {act_md} / AD {act_ad} / PD {act_pd}, maintain written clarity in agreements, avoid verbal guarantees or third-party surety, and resolve minor disputes amicably." + (f" Stay extra vigilant around {top_ad or top_pd}." if (top_ad or top_pd) else ""),
                "mr": f" In MD {act_md} / AD {act_ad} / PD {act_pd}, maintain written clarity in agreements, avoid verbal guarantees or third-party surety, and resolve minor disputes amicably." + (f" Stay extra vigilant around {top_ad or top_pd}." if (top_ad or top_pd) else "")



            },



            "relationship": {



                "en": f" Under MD {act_md} / AD {act_ad}, emotional patience, active listening, and setting aside ego strengthen family warmth and marital harmony." + (f" Harmonious bonding deepens around {top_pd or top_ad}." if (top_pd or top_ad) else ""),



                "hi": f" MD {act_md} / AD {act_ad} में धैर्य, खुला संवाद और अहंकार से दूरी पारिवारिक प्रेम व दांपत्य सामंजस्य को गहरा बनाती है।" + (f" शुभ संबंध अवधि: {top_pd or top_ad}।" if (top_pd or top_ad) else ""),



                "gu": f" MD {act_md} / AD {act_ad} માં ધીરજ, ખુલ્લો સંવાદ અને અહંકારથી દૂરી પારિવારિક પ્રેમ તથા દાંપત્ય સુમેળને મજબૂત બનાવે છે." + (f" શુભ સંબંધ સમય: {top_pd or top_ad}." if (top_pd or top_ad) else ""),

                "kn": f" Under MD {act_md} / AD {act_ad}, emotional patience, active listening, and setting aside ego strengthen family warmth and marital harmony." + (f" Harmonious bonding deepens around {top_pd or top_ad}." if (top_pd or top_ad) else ""),
                "mr": f" Under MD {act_md} / AD {act_ad}, emotional patience, active listening, and setting aside ego strengthen family warmth and marital harmony." + (f" Harmonious bonding deepens around {top_pd or top_ad}." if (top_pd or top_ad) else "")



            },



            "health": {



                "en": f" Through MD {act_md} / AD {act_ad} / PD {act_pd}, prioritize regular sleep, morning hydration, balanced warm meals, and stress-reducing pranayama for steady vitality." + (f" Extra preventive care advised around {top_pd or top_ad}." if (top_pd or top_ad) else ""),



                "hi": f" MD {act_md} / AD {act_ad} / PD {act_pd} में नियमित नींद, सुबह जल सेवन, संतुलित आहार और प्राणायाम से स्वास्थ्य व ऊर्जा उत्तम बनी रहेगी।" + (f" स्वास्थ्य सावधानी अवधि: {top_pd or top_ad}।" if (top_pd or top_ad) else ""),



                "gu": f" MD {act_md} / AD {act_ad} / PD {act_pd} દરમિયાન નિયમિત ઊંઘ, સવારે પૂરતું પાણી, સંતુલિત આહાર અને પ્રાણાયામથી સ્વાસ્થ્ય અને ઊર્જા ઉત્તમ રહેશે." + (f" ખાસ સ્વાસ્થ્ય કાળજી સમય: {top_pd or top_ad}." if (top_pd or top_ad) else ""),

                "kn": f" Through MD {act_md} / AD {act_ad} / PD {act_pd}, prioritize regular sleep, morning hydration, balanced warm meals, and stress-reducing pranayama for steady vitality." + (f" Extra preventive care advised around {top_pd or top_ad}." if (top_pd or top_ad) else ""),
                "mr": f" Through MD {act_md} / AD {act_ad} / PD {act_pd}, prioritize regular sleep, morning hydration, balanced warm meals, and stress-reducing pranayama for steady vitality." + (f" Extra preventive care advised around {top_pd or top_ad}." if (top_pd or top_ad) else "")



            },



        }



        base_desc = pdata.get("desc", "")



        extra = DETAIL_ADVICE.get(key, {}).get(lang, "") + pwr_ctx



        if extra and extra.strip() not in base_desc:



            pdata["desc"] = (base_desc + extra).strip()



        pdata.pop("timing_windows", None)



        pdata.pop("timing", None)











def compile_full_numerology_profile(



    name: str, dob_str: str, gender: str = "Male",



    target_date_str: str = None, lang: str = "en",



    consultant_notes: str = ""



) -> Dict[str, Any]:



    """



    Main entry point for generating the complete Vedic Numerology Profile.



    Accepts DOB string (YYYY-MM-DD or DD/MM/YYYY) and returns a complete analytical payload.



    """



    # Parse DOB



    if "-" in dob_str:



        parts = [int(p) for p in dob_str.split("-")]



        if parts[0] > 1000: # YYYY-MM-DD



            birth_date = date(parts[0], parts[1], parts[2])



        else: # DD-MM-YYYY



            birth_date = date(parts[2], parts[1], parts[0])



    elif "/" in dob_str:



        parts = [int(p) for p in dob_str.split("/")]



        if parts[0] > 1000: # YYYY/MM/DD



            birth_date = date(parts[0], parts[1], parts[2])



        else: # DD/MM/YYYY



            birth_date = date(parts[2], parts[1], parts[0])



    else:



        raise ValueError("Invalid DOB format. Use YYYY-MM-DD or DD/MM/YYYY.")



        



    # Target date for Dasha forecast (defaults to today)



    if target_date_str:



        if "-" in target_date_str:



            tp = [int(p) for p in target_date_str.split("-")]



            target_date = date(tp[0], tp[1], tp[2]) if tp[0] > 1000 else date(tp[2], tp[1], tp[0])



        elif lang == "kn":

            tp = [int(p) for p in target_date_str.split("/")]

            target_date = (date(tp[0], tp[1], tp[2]) if tp[0] > 1000 else date(tp[2], tp[1], tp[0]))

        elif lang == "mr":
            tp = [int(p) for p in target_date_str.split("/")]
            target_date = (date(tp[0], tp[1], tp[2]) if tp[0] > 1000 else date(tp[2], tp[1], tp[0]))
        else:



            tp = [int(p) for p in target_date_str.split("/")]



            target_date = date(tp[0], tp[1], tp[2]) if tp[0] > 1000 else date(tp[2], tp[1], tp[0])



    else:



        target_date = date.today()



        



    # Calculations



    day, month, year = birth_date.day, birth_date.month, birth_date.year



    bn = calculate_basic_number(day)



    dn = calculate_destiny_number(day, month, year)



    grid_info = calculate_vedic_grid(day, month, year)



    vibrations = evaluate_vibrations(grid_info["counts"], dn)



    



    # Dasha calculations



    md_info = calculate_mahadasha_timeline(bn, birth_date, target_date)



    ad_info = calculate_antardasha(birth_date, target_date)



    pd_info = calculate_pratyantar_dasha(ad_info["ad_number"], ad_info["start"], target_date, ad_info["end"])



    lifetime_ad = calculate_lifetime_antardasha(birth_date, target_date, md_info["all_periods"])



    nine_year_grids = calculate_nine_year_grids_and_outlook(grid_info["counts"], bn, dn, lifetime_ad, lang)



    



    # Active Dasha & Transit Grid (MD + AD + PD Infusion)



    active_md_num = md_info["active_md"]["number"]



    active_ad_num = ad_info["ad_number"]



    active_pd_num = pd_info["active_pd"]["number"]



    dasha_grid_info = calculate_dasha_grid(grid_info, active_md_num, active_ad_num, active_pd_num, dn, lang)



    



    # 3-Tier Period Forecast (Mahadasha, Antardasha, Pratyantar Dasha)



    three_tier = generate_three_tier_predictions(



        bn, dn, grid_info, dasha_grid_info, md_info, ad_info, pd_info, lang



    )



    



    # Active Yogas (Evaluating both Natal and Period-amplified)



    yogas_result = detect_active_yogas(grid_info["counts"], vibrations, lang)



    active_yogas = yogas_result["all"]



    auspicious_yogas = yogas_result["auspicious"]



    inauspicious_yogas = yogas_result["inauspicious"]



    



    # Life Predictions



    predictions = generate_life_predictions(



        bn, dn, grid_info["counts"], vibrations, active_yogas,



        md_info["active_md"]["number"], ad_info["ad_number"], lang



    )



    # Number Power (Natal + Active MD + Active AD, excluding PD)



    no_pd_counts = dict(grid_info["counts"])



    act_md_n = md_info["active_md"]["number"]



    act_ad_n = ad_info["ad_number"]



    no_pd_counts[act_md_n] = no_pd_counts.get(act_md_n, 0) + 1



    no_pd_counts[act_ad_n] = no_pd_counts.get(act_ad_n, 0) + 1



    no_pd_vibes = evaluate_vibrations(no_pd_counts, dn)



    profile_number_power = calculate_number_power(no_pd_counts, bn, dn, no_pd_vibes)



    profile_md_ad_impact = build_md_ad_power_impact(act_md_n, act_ad_n, no_pd_vibes, profile_number_power, lang)







    attach_domain_timing_windows(



        predictions, grid_info["counts"], dn, lifetime_ad, pd_info, md_info, lang,



        power_info=profile_number_power, no_pd_vibes=no_pd_vibes,



    )



    



    # Remedies Assembly



    moolank_remedy = NUMBER_REMEDIES[bn]



    bhagyank_remedy = NUMBER_REMEDIES[dn]



    



    # Weekday Name Localization



    weekdays_map = {



        0: {"en": "Monday", "hi": "सोमवार", "gu": "સોમવાર", "kn": 'ಸೋಮವಾರ', "mr": 'सोमवार'},



        1: {"en": "Tuesday", "hi": "मंगलवार", "gu": "મંગળવાર", "kn": 'ಮಂಗಳವಾರ', "mr": 'मंगळवार'},



        2: {"en": "Wednesday", "hi": "बुधवार", "gu": "બુધવાર", "kn": 'ಬುಧವಾರ', "mr": 'बुधवार'},



        3: {"en": "Thursday", "hi": "गुरुवार", "gu": "ગુરુવાર", "kn": 'ಗುರುವಾರ', "mr": 'गुरुवार'},



        4: {"en": "Friday", "hi": "शुक्रवार", "gu": "શુક્રવાર", "kn": 'ಶುಕ್ರವಾರ', "mr": 'शुक्रवार'},



        5: {"en": "Saturday", "hi": "शनिवार", "gu": "શનિવાર", "kn": 'ಶನಿವಾರ', "mr": 'शनिवार'},



        6: {"en": "Sunday", "hi": "रविवार", "gu": "રવિવાર", "kn": 'ಭಾನುವಾರ', "mr": 'रविवार'}



    }



    weekday_name = weekdays_map[birth_date.weekday()][lang]



    



    # Build Dynamic Vibrations Analysis (Period vs Natal Shifts)



    vibrations_data = build_vibrations_analysis(



        grid_info["counts"], dasha_grid_info["total_counts"], dn, lang



    )



    vibration_list = vibrations_data["active_period"]







    # Name Numerology (Namank)



    namank = calculate_name_number(name)



    name_harmony = evaluate_name_harmony(namank, bn, dn, lang)



    



    # Auspicious Compass & Friendship Matrix



    compass = {



        "friendly_nums": PLANET_INFO[bn][lang]["friendly_nums"],



        "neutral_nums": PLANET_INFO[bn][lang]["neutral_nums"],



        "enemy_nums": PLANET_INFO[bn][lang]["enemy_nums"],



        "direction": PLANET_INFO[bn][lang]["direction"],



        "metal": PLANET_INFO[bn][lang]["metal"],



    }







    # Per-number remedies for all afflicted / negative numbers sorted by HIGHEST Negative Power % first



    remedies_by_number = []



    seen_rem_nums = set()



    for vib in vibrations_data["active_period"]:



        num = vib["number"]



        if (vib["type"] == "-" or vib["count"] >= 2) and num not in seen_rem_nums:



            seen_rem_nums.add(num)



            rem_obj = NUMBER_REMEDIES[num]



            p_obj = PLANET_INFO[num][lang]



            natal_cnt = grid_info["counts"].get(num, 0)



            np_w = profile_number_power["weights"].get(num, 0.0)



            remedies_by_number.append({



                "number": num,



                "planet": p_obj["planet"],



                "natal_count": natal_cnt,



                "total_count": vib["count"],



                "type": vib["type"],



                "power": np_w,



                "mantra": rem_obj["mantra"][lang],



                "seva": rem_obj["seva"][lang],



                "donation": rem_obj["donation"][lang],



                "colors": p_obj["colors"],



                "fasting": rem_obj["fasting"][lang],



                "crystal": rem_obj["crystal"][lang],



                "gem": rem_obj["gem"][lang],



            })



    remedies_by_number.sort(key=lambda r: (0 if r["type"] == "-" else 1, -r["power"], -r["total_count"]))







    # Priority Remedies: Highest Negative Power Number(s) + Highest Power Challenging Yogas/Doshas



    priority_remedies = []



    for r in remedies_by_number:



        if r["type"] == "-":



            priority_remedies.append({



                "kind": "number",



                "title": f"Number {r['number']} ({r['planet']})",



                "power": r["power"],



                "remedy": f"Mantra: {r['mantra']} | Donation: {r['donation']} | Crystal: {r['crystal']}",



            })



    for y in inauspicious_yogas:



        y_nums = [int(d) for d in str(y.get("tag", "")) if d.isdigit()]



        y_pwr = round(sum(profile_number_power["weights"].get(x, 0) for x in set(y_nums)), 1)



        priority_remedies.append({



            "kind": "yoga",



            "title": y.get("name", "Dosha"),



            "power": y_pwr,



            "remedy": y.get("remedy", ""),



        })



    priority_remedies.sort(key=lambda x: -x["power"])







    # Consolidated Result Payload



    return {



        "consultant": {



            "name": CONSULTANT_INFO["name"],



            "phone": CONSULTANT_INFO["phone"],



            "phone_raw": CONSULTANT_INFO["phone_raw"],



            "email": CONSULTANT_INFO["email"],



            "title": CONSULTANT_INFO["title"][lang],



            "copyright": CONSULTANT_INFO["copyright"][lang]



        },



        "client": {



            "name": name,



            "dob": birth_date.strftime("%d/%m/%Y"),



            "dob_iso": birth_date.isoformat(),



            "weekday": weekday_name,



            "gender": gender,



            "target_date": target_date.strftime("%d/%m/%Y"),



            "target_year": target_date.year,



            "lang": lang,



            "consultant_notes": consultant_notes,



            "namank": namank,



            "name_harmony": name_harmony



        },



        "core_numbers": {



            "bn": bn,



            "dn": dn,



            "namank": namank,



            "bn_planet": PLANET_INFO[bn][lang]["planet"],



            "dn_planet": PLANET_INFO[dn][lang]["planet"],



            "favourable_nums": PLANET_INFO[bn][lang]["favourable_nums"],



            "favourable_days": PLANET_INFO[bn][lang]["days"],



            "favourable_colors": PLANET_INFO[bn][lang]["colors"],



            "gemstone": PLANET_INFO[bn][lang]["gem"]



        },



        "compass": compass,



        "grid": grid_info,



        "natal_grid": grid_info,



        "dasha_grid": dasha_grid_info,



        "number_power": profile_number_power,



        "md_ad_impact": profile_md_ad_impact,



        "three_tier_forecast": three_tier,



        "color_legend": {



            "natal": {"name": UI_TEXT[lang]["legend_natal"], "code": "NAT", "color": "#d4af37"},



            "md": {"name": UI_TEXT[lang]["legend_md"], "code": "MD", "color": "#38bdf8"},



            "ad": {"name": UI_TEXT[lang]["legend_ad"], "code": "AD", "color": "#22c55e"},



            "pd": {"name": UI_TEXT[lang]["legend_pd"], "code": "PD", "color": "#7c3aed"}



        },



        "vibrations": vibration_list,



        "period_vibrations": vibrations_data["active_period"],



        "natal_vibrations": vibrations_data["natal_baseline"],



        "vibration_shifts": vibrations_data,



        "moolank_qualities": NUMBER_QUALITIES[bn][lang],



        "moolank_precautions": NUMBER_PRECAUTIONS[bn][lang],



        "bhagyank_qualities": NUMBER_QUALITIES[dn][lang],



        "bhagyank_precautions": NUMBER_PRECAUTIONS[dn][lang],



        "dasha": {



            "active_md": md_info["active_md"],



            "active_ad": ad_info,



            "active_pd": pd_info["active_pd"],



            "md_timeline": md_info["periods"],



            "all_md_timeline": md_info["all_periods"],



            "lifetime_ad": lifetime_ad,



            "nine_year_grids": nine_year_grids,



            "pratyantar_full": pd_info.get("full_periods", pd_info["periods"])



        },



        "remedies_by_number": remedies_by_number,



        "priority_remedies": priority_remedies[:5],



        "yogas": active_yogas,



        "auspicious_yogas": auspicious_yogas,



        "inauspicious_yogas": inauspicious_yogas,



        "predictions": predictions,



        "remedies": {



            "moolank_gem": moolank_remedy["gem"][lang],



            "moolank_crystal": moolank_remedy["crystal"][lang],



            "moolank_mantra": moolank_remedy["mantra"][lang],



            "moolank_fasting": moolank_remedy["fasting"][lang],



            "moolank_donation": moolank_remedy["donation"][lang],



            "moolank_seva": moolank_remedy["seva"][lang],



            "bhagyank_gem": bhagyank_remedy["gem"][lang],



            "general_health": GENERAL_REMEDIES["health"]["desc"][lang],



            "general_wealth": GENERAL_REMEDIES["wealth"]["desc"][lang],



            "general_harmony": GENERAL_REMEDIES["harmony"]["desc"][lang]



        },



        "ui": UI_TEXT[lang]



    }











def compile_matchmaking_report(



    boy_name: str,



    boy_dob: str,



    girl_name: str,



    girl_dob: str,



    lang: str = "en",



) -> Dict[str, Any]:



    """



    Computes the 5-pillar Vedic Numerology Match Making Report (100 points total)



    for Boy (Groom) and Girl (Bride).



    """



    lang = lang if lang in ("en", "hi", "gu", "kn", "mr") else "en"



    boy_profile = compile_full_numerology_profile(boy_name, boy_dob, gender="Male", lang=lang)



    girl_profile = compile_full_numerology_profile(girl_name, girl_dob, gender="Female", lang=lang)







    boy_forward_grids = calculate_nine_year_grids_and_outlook(



        boy_profile["natal_grid"]["counts"],



        boy_profile["core_numbers"]["bn"],



        boy_profile["core_numbers"]["dn"],



        boy_profile["dasha"]["lifetime_ad"],



        lang,



        forward_only=True,



    )



    girl_forward_grids = calculate_nine_year_grids_and_outlook(



        girl_profile["natal_grid"]["counts"],



        girl_profile["core_numbers"]["bn"],



        girl_profile["core_numbers"]["dn"],



        girl_profile["dasha"]["lifetime_ad"],



        lang,



        forward_only=True,



    )







    today = date.today()



    def _age_from_iso(iso_str: str) -> int:



        b = date.fromisoformat(iso_str)



        return today.year - b.year - ((today.month, today.day) < (b.month, b.day))







    boy_age = _age_from_iso(boy_profile["client"]["dob_iso"])



    girl_age = _age_from_iso(girl_profile["client"]["dob_iso"])







    boy_pos = {v["number"] for v in boy_profile["natal_vibrations"] if v["type"] == "+"}



    girl_pos = {v["number"] for v in girl_profile["natal_vibrations"] if v["type"] == "+"}







    def _presence_label(in_boy: bool, in_girl: bool) -> str:



        if in_boy and in_girl:



            return {"hi": f"{boy_name} और {girl_name}", "gu": f"{boy_name} અને {girl_name}"}.get(lang, f"{boy_name} and {girl_name}")



        if in_boy:



            return boy_name



        if in_girl:



            return girl_name



        return {"hi": "किसी में नहीं", "gu": "બંનેમાંથી કોઈમાં નહીં"}.get(lang, "neither")







    # Pillar 1: Emotional Quotient (+2 in both grids)



    p1_b, p1_g = (2 in boy_pos), (2 in girl_pos)



    p1_score = 20 if (p1_b and p1_g) else (10 if (p1_b or p1_g) else 0)







    # Pillar 2: Practical Quotient (+1, +3 or +9 in both grids)



    p2_b = any(n in boy_pos for n in (1, 3, 9))



    p2_g = any(n in girl_pos for n in (1, 3, 9))



    p2_score = 20 if (p2_b and p2_g) else (10 if (p2_b or p2_g) else 0)







    # Pillar 3: Money Compatibility (+3, +5, +6 or +8 in both grids)



    p3_b = any(n in boy_pos for n in (3, 5, 6, 8))



    p3_g = any(n in girl_pos for n in (3, 5, 6, 8))



    p3_score = 20 if (p3_b and p3_g) else (10 if (p3_b or p3_g) else 0)







    # Pillar 4: Root & Destiny Matching (Basic 10 pts + Destiny 10 pts)



    grp_a = {1, 2, 4, 7}



    grp_b = {3, 6, 9}



    def _pair_compat(n1: int, n2: int) -> tuple:



        if n1 == 8 and n2 in (8, 4) or (n2 == 8 and n1 in (8, 4)):



            return 0, "should avoid pairing (Rule 3: 8 with 8/4) (0/10)"



        if n1 == 5 and n2 == 5:



            return 10, "both are 5 — ideal match (10/10)"



        if 5 in (n1, n2):



            return 5, "5 with non-5 — neutral/moderate (5/10)"



        if (n1 in grp_a and n2 in grp_a) or (n1 in grp_b and n2 in grp_b):



            return 10, "are in the same compatibility group (10/10)"



        from vedic_translations import PLANET_INFO



        en_str = PLANET_INFO[n1]["en"]["enemy_nums"]



        enemies = [int(x.strip()) for x in en_str.split(",") if x.strip().isdigit()]



        if n2 in enemies:



            return 0, "are in opposing groups (0/10)"



        return 5, "are neutral (5/10)"







    b_bn, g_bn = boy_profile["core_numbers"]["bn"], girl_profile["core_numbers"]["bn"]



    b_dn, g_dn = boy_profile["core_numbers"]["dn"], girl_profile["core_numbers"]["dn"]



    bn_pts, bn_desc = _pair_compat(b_bn, g_bn)



    dn_pts, dn_desc = _pair_compat(b_dn, g_dn)



    p4_score = bn_pts + dn_pts







    # Pillar 5: Marriage-saving numbers (+3, +7, +8 in either grid)



    ms_nums = [n for n in (3, 7, 8) if (n in boy_pos or n in girl_pos)]



    p5_score = min(20, len(ms_nums) * 10)







    total_score = p1_score + p2_score + p3_score + p4_score + p5_score







    if total_score > 70:



        verdict = "Good matching"



        verdict_sub = "Above 70% — strong overall alignment across the five pillars."



        verdict_level = "good"



    elif total_score >= 50:



        verdict = "Suggestive matching"



        verdict_sub = "50–70% — workable alignment with conscious communication and remedies."



        verdict_level = "moderate"



    else:



        verdict = "Not suggested"



        verdict_sub = "Below 50% — the course does not suggest this match."



        verdict_level = "low"







    # Evaluate Rules 1-8 from Vedic Match Making Rules (separated into Matching vs Rejection rules)



    rules_checks = []



    # Rules 1-4: Basic Number Group Matching



    if b_bn == 5 or g_bn == 5:



        r14_ok = (b_bn == 5 and g_bn == 5)



        rules_checks.append({



            "rule": "Rule 4",



            "category": "matching",



            "status": "ok" if r14_ok else "warn",



            "title": {



                "en": "Basic Number 5 should marry only Basic 5",



                "hi": "मूलांक 5 को केवल मूलांक 5 से विवाह करना चाहिए",



                "gu": "મૂળાંક 5 એ માત્ર મૂળાંક 5 સાથે જ લગ્ન કરવા જોઈએ",

                "kn": 'ಮೂಲ ಸಂಖ್ಯೆ 5 ಬೇಸಿಕ್ 5 ಅನ್ನು ಮಾತ್ರ ಮದುವೆಯಾಗಬೇಕು',
                "mr": 'बेसिक नंबर 5 ने फक्त बेसिक 5 लग्न केले पाहिजे'



            }[lang],



            "detail": {



                "en": f"Boy is Basic {b_bn} and Girl is Basic {g_bn}.",



                "hi": f"वर का मूलांक {b_bn} और वधू का मूलांक {g_bn} है।",



                "gu": f"વરનો મૂળાંક {b_bn} અને કન્યાનો મૂળાંક {g_bn} છે.",

                "kn": f"ಹುಡುಗ ಬೇಸಿಕ್ {b_bn} ಮತ್ತು ಹುಡುಗಿ ಬೇಸಿಕ್ {g_bn} .",
                "mr": f"मुलगा बेसिक {b_bn} आणि मुलगी बेसिक {g_bn} आहे."



            }[lang],



            "why_important": {



                "en": "Mercury (5) natives need high mental freedom, fast communication, and intellectual parity.",



                "hi": "बुध (5) प्रधान जातकों को मानसिक स्वतंत्रता, तीव्र संवाद और बौद्धिक समानता की आवश्यकता होती है।",



                "gu": "બુધ (5) પ્રધાન વ્યક્તિઓને માનસિક સ્વતંત્રતા, ઝડપી સંવાદ અને બૌદ્ધિક સમાનતાની જરૂર હોય છે.",

                "kn": 'ಬುಧ (5) ಸ್ಥಳೀಯರಿಗೆ ಹೆಚ್ಚಿನ ಮಾನಸಿಕ ಸ್ವಾತಂತ್ರ್ಯ, ವೇಗದ ಸಂವಹನ ಮತ್ತು ಬೌದ್ಧಿಕ ಸಮಾನತೆಯ ಅಗತ್ಯವಿದೆ.',
                "mr": 'बुध (5) राशीच्या लोकांना उच्च मानसिक स्वातंत्र्य, वेगवान संवाद आणि बौद्धिक समानता आवश्यक आहे.'



            }[lang],



            "couple_effect": {



                "en": "When both are 5, they share effortless adaptability and business-minded growth. With a non-5 partner, one may feel restless or misunderstood unless conscious patience is practiced." if not r14_ok else "Both partners share Mercury's dynamic energy, creating lively communication and mutual adaptability.",



                "hi": "दोनों मूलांक 5 होने पर सहज तालमेल और प्रगति होती है। अन्यथा एक साथी बेचैनी या संवाद की कमी महसूस कर सकता है।" if not r14_ok else "दोनों में बुध की ऊर्जा होने से संवाद और अनुकूलनशीलता बेहतरीन रहती है।",



                "gu": "બંને મૂળાંક 5 હોય ત્યારે સહજ તાલમેલ અને પ્રગતિ રહે છે. અન્યથા એક સાથી અધીરાઈ કે ગેરસમજ અનુભવી શકે છે." if not r14_ok else "બંનેમાં બુધની ઊર્જા હોવાથી સંવાદ અને અનુકૂલન ઉત્તમ રહે છે.",

                "kn": ('ಇಬ್ಬರೂ 5 ವರ್ಷದವರಾಗಿದ್ದಾಗ, ಅವರು ಪ್ರಯತ್ನವಿಲ್ಲದ ಹೊಂದಾಣಿಕೆ ಮತ್ತು ವ್ಯಾಪಾರ-ಮನಸ್ಸಿನ ಬೆಳವಣಿಗೆಯನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತಾರೆ. 5 ಅಲ್ಲದ ಪಾಲುದಾರರೊಂದಿಗೆ, ಪ್ರಜ್ಞಾಪೂರ್ವಕ ತಾಳ್ಮೆಯನ್ನು ಅಭ್ಯಾಸ ಮಾಡದ ಹೊರತು ಒಬ್ಬರು ಪ್ರಕ್ಷುಬ್ಧತೆಯನ್ನು ಅನುಭವಿಸಬಹುದು ಅಥವಾ ತಪ್ಪಾಗಿ ಅರ್ಥೈಸಿಕೊಳ್ಳಬಹುದು.' if not r14_ok else 'ಎರಡೂ ಪಾಲುದಾರರು ಬುಧದ ಕ್ರಿಯಾತ್ಮಕ ಶಕ್ತಿಯನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತಾರೆ, ಉತ್ಸಾಹಭರಿತ ಸಂವಹನ ಮತ್ತು ಪರಸ್ಪರ ಹೊಂದಾಣಿಕೆಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತಾರೆ.'),
                "mr": ('जेव्हा दोघेही 5 वर्षांचे असतात, तेव्हा ते सहज अनुकूलता आणि व्यवसाय-मनाची वाढ सामायिक करतात. 5 नसलेल्या जोडीदारासोबत, जोपर्यंत जाणीवपूर्वक संयमाचा सराव केला जात नाही तोपर्यंत एखाद्याला अस्वस्थ वाटू शकते किंवा गैरसमज होऊ शकतो.' if not r14_ok else 'दोन्ही भागीदार बुधची गतिशील ऊर्जा सामायिक करतात, सजीव संवाद आणि परस्पर अनुकूलता निर्माण करतात.')



            }[lang],



        })



    elif b_bn == 8 or g_bn == 8:



        r3_bad = (b_bn == 8 and g_bn in (8, 4)) or (g_bn == 8 and b_bn in (8, 4))



        rules_checks.append({



            "rule": "Rule 3",



            "category": "rejection" if r3_bad else "matching",



            "status": "reject" if r3_bad else "ok",



            "title": {



                "en": "Basic Number 8 should avoid marrying 8 or 4",



                "hi": "मूलांक 8 को मूलांक 8 या 4 से विवाह टालना चाहिए",



                "gu": "મૂળાંક 8 એ મૂળાંક 8 અથવા 4 સાથે લગ્ન ટાળવા જોઈએ",

                "kn": 'ಮೂಲ ಸಂಖ್ಯೆ 8 8 ಅಥವಾ 4 ಮದುವೆಯಾಗುವುದನ್ನು ತಪ್ಪಿಸಬೇಕು',
                "mr": 'मूळ क्रमांक 8 ने 8 किंवा 4 लग्न करणे टाळले पाहिजे'



            }[lang],



            "detail": {



                "en": f"Boy is Basic {b_bn} and Girl is Basic {g_bn}.",



                "hi": f"वर का मूलांक {b_bn} और वधू का मूलांक {g_bn} है।",



                "gu": f"વરનો મૂળાંક {b_bn} અને કન્યાનો મૂળાંક {g_bn} છે.",

                "kn": f"ಹುಡುಗ ಬೇಸಿಕ್ {b_bn} ಮತ್ತು ಹುಡುಗಿ ಬೇಸಿಕ್ {g_bn} .",
                "mr": f"मुलगा बेसिक {b_bn} आणि मुलगी बेसिक {g_bn} आहे."



            }[lang],



            "why_important": {



                "en": "Saturn (8) + Saturn (8) or Rahu (4) creates heavy karmic friction, stubbornness, and delays in domestic peace.",



                "hi": "शनि (8) के साथ शनि (8) या राहु (4) मिलने से भारी कर्मिक संघर्ष, जिद और पारिवारिक शांति में विलंब होता है।",



                "gu": "શનિ (8) સાથે શનિ (8) કે રાહુ (4) આવવાથી ભારે કર્મિક સંઘર્ષ, હઠ અને પારિવારિક શાંતિમાં વિલંબ થાય છે.",

                "kn": 'ಶನಿ (8) + ಶನಿ (8) ಅಥವಾ ರಾಹು (4) ಭಾರೀ ಕರ್ಮ ಘರ್ಷಣೆ, ಮೊಂಡುತನ ಮತ್ತು ದೇಶೀಯ ಶಾಂತಿಯಲ್ಲಿ ವಿಳಂಬವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ.',
                "mr": 'शनि (8) + शनी (8) किंवा राहू (4) हे कर्माचे घर्षण, हट्टीपणा आणि घरगुती शांततेत विलंब निर्माण करते.'



            }[lang],



            "couple_effect": {



                "en": "HIGH FRICTION ALERT: Pairing 8 with 8 or 4 often triggers ego standoffs, financial stress, or emotional distance." if r3_bad else "Safe pairing: Basic 8 is not paired with 8 or 4, avoiding severe Saturn-Rahu karmic clashes.",



                "hi": "सावधानी: 8 के साथ 8 या 4 का मिलान अहंकार, आर्थिक दबाव और भावनात्मक दूरी बढ़ा सकता है।" if r3_bad else "सुरक्षित मिलान: 8 के साथ 8 या 4 नहीं है, जिससे गंभीर शनि-राहु टकराव टलता है।",



                "gu": "સાવચેતી: 8 સાથે 8 કે 4 નું જોડાણ અહંકાર, આર્થિક દબાણ અને ભાવનાત્મક અંતર વધારી શકે છે." if r3_bad else "સુરક્ષિત મિલાન: 8 સાથે 8 કે 4 નથી, જેથી ગંભીર શનિ-રાહુ ટકરાવ ટળે છે.",

                "kn": ('ಹೆಚ್ಚಿನ ಘರ್ಷಣೆ ಎಚ್ಚರಿಕೆ: 8 ಅನ್ನು 8 ಅಥವಾ 4 ರೊಂದಿಗೆ ಜೋಡಿಸುವುದು ಸಾಮಾನ್ಯವಾಗಿ ಅಹಂಕಾರದ ಸ್ಟ್ಯಾಂಡ್\u200cಆಫ್\u200cಗಳು, ಆರ್ಥಿಕ ಒತ್ತಡ ಅಥವಾ ಭಾವನಾತ್ಮಕ ಅಂತರವನ್ನು ಪ್ರಚೋದಿಸುತ್ತದೆ.' if r3_bad else 'ಸುರಕ್ಷಿತ ಜೋಡಣೆ: ಮೂಲಭೂತ 8 ಅನ್ನು 8 ಅಥವಾ 4 ರೊಂದಿಗೆ ಜೋಡಿಸಲಾಗಿಲ್ಲ, ತೀವ್ರ ಶನಿ-ರಾಹು ಕರ್ಮ ಘರ್ಷಣೆಯನ್ನು ತಪ್ಪಿಸುತ್ತದೆ.'),
                "mr": ('उच्च घर्षण इशारा: 8 बरोबर 8 किंवा 4 ची जोडणी केल्याने अनेकदा अहंकार, आर्थिक ताण किंवा भावनिक अंतर निर्माण होते.' if r3_bad else 'सुरक्षित जोडणी: शनि-राहू कर्मातील तीव्र संघर्ष टाळून मूलभूत 8 ची 8 किंवा 4 बरोबर जोडणी केली जात नाही.')



            }[lang],



        })



    else:



        same_grp = ((b_bn in grp_a and g_bn in grp_a) or (b_bn in grp_b and g_bn in grp_b))



        rules_checks.append({



            "rule": "Rules 1 · 2",



            "category": "matching",



            "status": "ok" if same_grp else "warn",



            "title": {



                "en": "Basic Numbers 1,2,4,7 marry within group; 3,6,9 within group",



                "hi": "मूलांक 1,2,4,7 अपने समूह में तथा 3,6,9 अपने समूह में विवाह करें",



                "gu": "મૂળાંક 1,2,4,7 પોતાના જૂથમાં અને 3,6,9 પોતાના જૂથમાં લગ્ન કરે",

                "kn": 'ಮೂಲ ಸಂಖ್ಯೆಗಳು 1,2,4,7 ಗುಂಪಿನೊಳಗೆ ಮದುವೆಯಾಗುತ್ತವೆ; ಗುಂಪಿನೊಳಗೆ 3,6,9',
                "mr": 'मूलभूत संख्या 1,2,4,7 गटात विवाह; 3,6,9 गटात'



            }[lang],



            "detail": {



                "en": f"{boy_name} (Basic {b_bn}) & {girl_name} (Basic {g_bn}) are {'in the same compatibility group' if same_grp else 'in different groups'}.",



                "hi": f"{boy_name} (मूलांक {b_bn}) और {girl_name} (मूलांक {g_bn}) {'एक ही अनुकूल समूह में हैं' if same_grp else 'अलग-अलग समूहों में हैं'}।",



                "gu": f"{boy_name} (મૂળાંક {b_bn}) અને {girl_name} (મૂળાંક {g_bn}) {'એક જ અનુકૂળ જૂથમાં છે' if same_grp else 'અલગ-અલગ જૂથમાં છે'}.",

                "kn": f"{boy_name} (ಬೇಸಿಕ್ {b_bn} ) ಮತ್ತು {girl_name} (ಬೇಸಿಕ್ {g_bn} ) {'in the same compatibility group' if same_grp else 'in different groups'} .",
                "mr": f"{boy_name} (मूलभूत {b_bn} ) आणि {girl_name} (मूलभूत {g_bn} ) {'in the same compatibility group' if same_grp else 'in different groups'} आहेत."



            }[lang],



            "why_important": {



                "en": "Basic Number governs daily temperament, habits, and lifestyle rhythm. Same-group numbers share natural understanding.",



                "hi": "मूलांक दैनिक स्वभाव, आदतों और जीवनशैली को दर्शाता है। एक ही समूह में होने से स्वाभाविक समझ बनती है।",



                "gu": "મૂળાંક દૈનિક સ્વભાવ, ટેવો અને જીવનશૈલી દર્શાવે છે. એક જ જૂથના અંકોમાં કુદરતી સમજણ રહે છે.",

                "kn": 'ಮೂಲ ಸಂಖ್ಯೆಯು ದೈನಂದಿನ ಮನೋಧರ್ಮ, ಅಭ್ಯಾಸಗಳು ಮತ್ತು ಜೀವನಶೈಲಿಯ ಲಯವನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ. ಒಂದೇ ಗುಂಪಿನ ಸಂಖ್ಯೆಗಳು ನೈಸರ್ಗಿಕ ತಿಳುವಳಿಕೆಯನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ.',
                "mr": 'मूलभूत संख्या दैनंदिन स्वभाव, सवयी आणि जीवनशैली लय नियंत्रित करते. समान-समूह क्रमांक नैसर्गिक समज सामायिक करतात.'



            }[lang],



            "couple_effect": {



                "en": "Strong day-to-day harmony: both partners naturally respect each other's routines, values, and communication style." if same_grp else "Different temperaments: minor daily friction over lifestyle or priorities can arise and requires mutual adjustment.",



                "hi": "दैनिक जीवन में मजबूत तालमेल: दोनों एक-दूसरे की आदतों और मूल्यों का सहज सम्मान करते हैं।" if same_grp else "स्वभाव में अंतर: दैनिक जीवन और प्राथमिकताओं में मतभेद हो सकते हैं, जिनके लिए आपसी समझ आवश्यक है।",



                "gu": "દૈનિક જીવનમાં મજબૂત તાલમેલ: બંને એકબીજાની ટેવો અને મૂલ્યોનું સહજ સન્માન કરે છે." if same_grp else "સ્વભાવમાં તફાવત: રોજિંદા જીવનમાં નાના મતભેદ થઈ શકે છે, જેના માટે પરસ્પર સમજણ જરૂરી છે.",

                "kn": ('ಬಲವಾದ ದಿನದಿಂದ ದಿನಕ್ಕೆ ಸಾಮರಸ್ಯ: ಎರಡೂ ಪಾಲುದಾರರು ಪರಸ್ಪರರ ದಿನಚರಿಗಳು, ಮೌಲ್ಯಗಳು ಮತ್ತು ಸಂವಹನ ಶೈಲಿಯನ್ನು ಸ್ವಾಭಾವಿಕವಾಗಿ ಗೌರವಿಸುತ್ತಾರೆ.' if same_grp else 'ವಿಭಿನ್ನ ಮನೋಧರ್ಮಗಳು: ಜೀವನಶೈಲಿ ಅಥವಾ ಆದ್ಯತೆಗಳ ಮೇಲೆ ಸಣ್ಣ ದೈನಂದಿನ ಘರ್ಷಣೆ ಉಂಟಾಗಬಹುದು ಮತ್ತು ಪರಸ್ಪರ ಹೊಂದಾಣಿಕೆಯ ಅಗತ್ಯವಿರುತ್ತದೆ.'),
                "mr": ('दिवसेंदिवस मजबूत सुसंवाद: दोन्ही भागीदार नैसर्गिकरित्या एकमेकांच्या दिनचर्या, मूल्ये आणि संवाद शैलीचा आदर करतात.' if same_grp else 'भिन्न स्वभाव: जीवनशैली किंवा प्राधान्यांबद्दल किरकोळ दैनंदिन घर्षण उद्भवू शकते आणि परस्पर समायोजन आवश्यक आहे.')



            }[lang],



        })







    # Rule 5: Reject grids with D5 or D1 if 2, 6, 8 are ALL missing



    def _check_r5(prof, label):



        cnts = prof["natal_grid"]["counts"]



        d = prof["core_numbers"]["dn"]



        present_268 = [str(x) for x in (2, 6, 8) if cnts.get(x, 0) > 0]



        if d in (1, 5) and not present_268:



            return True, {



                "en": f"{label} (D{d}): REJECTED — 2, 6, and 8 are all missing",



                "hi": f"{label} (D{d}): अस्वीकृत — 2, 6, 8 तीनों अनुपस्थित",



                "gu": f"{label} (D{d}): અસ્વીકૃત — 2, 6, 8 ત્રણેય ખૂટે છે",

                "kn": f"{label} (D {d} ): ತಿರಸ್ಕರಿಸಲಾಗಿದೆ - 2, 6, ಮತ್ತು 8 ಎಲ್ಲಾ ಕಾಣೆಯಾಗಿದೆ",
                "mr": f"{label} (D {d} ): नाकारले - 2, 6, आणि 8 सर्व गहाळ आहेत"



            }[lang]



        if d in (1, 5):



            return False, {



                "en": f"{label} (D{d}): Safe (has {', '.join(present_268)})",



                "hi": f"{label} (D{d}): सुरक्षित ({', '.join(present_268)} मौजूद)",



                "gu": f"{label} (D{d}): સુરક્ષિત ({', '.join(present_268)} હાજર)",

                "kn": f"{label} (D {d} ): ಸುರಕ್ಷಿತ ( {', '.join(present_268)} ಹೊಂದಿದೆ)",
                "mr": f"{label} (D {d} ): सुरक्षित ( {', '.join(present_268)} आहे)"



            }[lang]



        return False, {



            "en": f"{label} (D{d}): Not D1/D5",



            "hi": f"{label} (D{d}): D1/D5 नहीं",



            "gu": f"{label} (D{d}): D1/D5 નથી",

            "kn": f"{label} (D {d} ): D1/D5 ಅಲ್ಲ",
            "mr": f"{label} (D {d} ): D1/D5 नाही"



        }[lang]







    b_r5_bad, b_r5_txt = _check_r5(boy_profile, boy_name)



    g_r5_bad, g_r5_txt = _check_r5(girl_profile, girl_name)



    r5_hits = b_r5_bad or g_r5_bad



    rules_checks.append({



        "rule": "Rule 5",



        "category": "rejection",



        "status": "reject" if r5_hits else "ok",



        "title": {



            "en": "Reject grids with D5 or D1 if 2, 6, and 8 are missing",



            "hi": "भाग्यांक 5 या 1 में यदि 2, 6, और 8 अनुपस्थित हों तो कुंडली अस्वीकार करें",



            "gu": "ભાગ્યાંક 5 કે 1 માં જો 2, 6 અને 8 ત્રણેય ખૂટતા હોય તો કુંડળી અસ્વીકાર્ય",

            "kn": '2, 6, ಮತ್ತು 8 ಕಾಣೆಯಾಗಿದ್ದಲ್ಲಿ D5 ಅಥವಾ D1 ಜೊತೆಗೆ ಗ್ರಿಡ್\u200cಗಳನ್ನು ತಿರಸ್ಕರಿಸಿ',
            "mr": '2, 6 आणि 8 गहाळ असल्यास D5 किंवा D1 सह ग्रिड नाकारा'



        }[lang],



        "detail": f"{b_r5_txt} · {g_r5_txt}",



        "why_important": {



            "en": "Numbers 2 (Moon/emotion), 6 (Venus/marriage), and 8 (Saturn/stability) anchor family life for high-drive D1/D5 natives.",



            "hi": "अंक 2 (भावना), 6 (दांपत्य/शुक्र) और 8 (स्थिरता/शनि) भाग्यांक 1 व 5 वाले जातकों के गृहस्थ जीवन को संभालते हैं।",



            "gu": "અંક 2 (લાગણી), 6 (દાંપત્ય/શુક્ર) અને 8 (સ્થિરતા/શનિ) ભાગ્યાંક 1 અને 5 ના ગૃહસ્થ જીવનને ટકાવી રાખે છે.",

            "kn": 'ಸಂಖ್ಯೆಗಳು 2 (ಚಂದ್ರ/ಭಾವನೆ), 6 (ಶುಕ್ರ/ಮದುವೆ), ಮತ್ತು 8 (ಶನಿ/ಸ್ಥಿರತೆ) ಹೈ-ಡ್ರೈವ್ D1/D5 ಸ್ಥಳೀಯರಿಗೆ ಕುಟುಂಬ ಜೀವನವನ್ನು ಆಧಾರವಾಗಿಸುತ್ತವೆ.',
            "mr": 'संख्या 2 (चंद्र/भावना), 6 (शुक्र/विवाह), आणि 8 (शनि/स्थिरता) उच्च-ड्राइव्ह D1/D5 नेटिव्ह लोकांसाठी कौटुंबिक जीवनाचा अँकर करतात.'



        }[lang],



        "couple_effect": {



            "en": "REJECTION RISK: Without 2, 6, or 8, D1/D5 natives struggle to sustain emotional bonding and domestic stability in marriage." if r5_hits else "Safe: Emotional, Venusian, or Saturnian grounding is present, protecting marital stability.",



            "hi": "अस्वीकृति जोखिम: 2, 6, 8 के बिना D1/D5 जातकों को वैवाहिक स्थिरता और भावनात्मक जुड़ाव में गंभीर कठिनाई आती है।" if r5_hits else "सुरक्षित: कुंडली में भावनात्मक और पारिवारिक स्थिरता का आधार मौजूद है।",



            "gu": "અસ્વીકૃતિ જોખમ: 2, 6, 8 વગર D1/D5 જાતકોને વૈવાહિક સ્થિરતા અને ભાવનાત્મક જોડાણમાં ગંભીર મુશ્કેલી આવે છે." if r5_hits else "સુરક્ષિત: કુંડળીમાં ભાવનાત્મક અને પારિવારિક સ્થિરતાનો આધાર હાજર છે.",

            "kn": ('ನಿರಾಕರಣೆ ಅಪಾಯ: 2, 6, ಅಥವಾ 8 ಇಲ್ಲದೆ, D1/D5 ಸ್ಥಳೀಯರು ಭಾವನಾತ್ಮಕ ಬಂಧ ಮತ್ತು ವೈವಾಹಿಕ ಸ್ಥಿರತೆಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳಲು ಹೆಣಗಾಡುತ್ತಾರೆ.' if r5_hits else 'ಸುರಕ್ಷಿತ: ಭಾವನಾತ್ಮಕ, ಶುಕ್ರ, ಅಥವಾ ಶನಿಗ್ರಹವು ವೈವಾಹಿಕ ಸ್ಥಿರತೆಯನ್ನು ರಕ್ಷಿಸುತ್ತದೆ.'),
            "mr": ('नाकारण्याचा धोका: 2, 6 किंवा 8 शिवाय, D1/D5 मूळ रहिवासी वैवाहिक जीवनात भावनिक बंधन आणि घरगुती स्थिरता टिकवून ठेवण्यासाठी संघर्ष करतात.' if r5_hits else 'सुरक्षित: भावनिक, शुक्र किंवा शनि ग्राउंडिंग उपस्थित आहे, वैवाहिक स्थिरतेचे रक्षण करते.')



        }[lang],



    })







    # Rule 6: Reject grids containing 222, 333, 444, or 777



    def _check_r6(prof, label):



        cnts = prof["natal_grid"]["counts"]



        bad = [str(n) * cnts[n] for n in (2, 3, 4, 7) if cnts.get(n, 0) >= 3]



        if bad:



            return True, {



                "en": f"{label}: REJECTED ({', '.join(bad)})",



                "hi": f"{label}: अस्वीकृत ({', '.join(bad)})",



                "gu": f"{label}: અસ્વીકૃત ({', '.join(bad)})",

                "kn": f"{label} : ತಿರಸ್ಕರಿಸಲಾಗಿದೆ ( {', '.join(bad)} )",
                "mr": f"{label} : नाकारले ( {', '.join(bad)} )"



            }[lang]



        return False, {



            "en": f"{label}: Safe (no 3x 2/3/4/7)",



            "hi": f"{label}: सुरक्षित (कोई 3x पुनरावृत्ति नहीं)",



            "gu": f"{label}: સુરક્ષિત (કોઈ 3x પુનરાવર્તન નથી)",

            "kn": f"{label} : ಸುರಕ್ಷಿತ (ಯಾವುದೇ 3x 2/3/4/7)",
            "mr": f"{label} : सुरक्षित (3x 2/3/4/7 नाही)"



        }[lang]







    b_r6_bad, b_r6_txt = _check_r6(boy_profile, boy_name)



    g_r6_bad, g_r6_txt = _check_r6(girl_profile, girl_name)



    r6_hits = b_r6_bad or g_r6_bad



    rules_checks.append({



        "rule": "Rule 6",



        "category": "rejection",



        "status": "reject" if r6_hits else "ok",



        "title": {



            "en": "Reject grids containing extreme repetitions (222, 333, 444, 777)",



            "hi": "अत्यधिक पुनरावृत्ति (222, 333, 444, 777) वाली कुंडली अस्वीकार करें",



            "gu": "અતિશય પુનરાવર્તન (222, 333, 444, 777) ધરાવતી કુંડળી અસ્વીકાર્ય",

            "kn": 'ತೀವ್ರ ಪುನರಾವರ್ತನೆಗಳನ್ನು ಹೊಂದಿರುವ ಗ್ರಿಡ್\u200cಗಳನ್ನು ತಿರಸ್ಕರಿಸಿ (222, 333, 444, 777)',
            "mr": 'अत्यंत पुनरावृत्ती असलेले ग्रिड नाकारा (222, 333, 444, 777)'



        }[lang],



        "detail": f"{b_r6_txt} · {g_r6_txt}",



        "why_important": {



            "en": "Triple repetitions amplify planetary imbalance: 222 (extreme anxiety), 333 (dogma/ego), 444 (sudden upheavals), 777 (detachment).",



            "hi": "तीन बार पुनरावृत्ति ग्रह दोष बढ़ाती है: 222 (अति चिंता), 333 (हठ), 444 (अचानक उतार-चढ़ाव), 777 (वैराग्य/अलगाव)।",



            "gu": "ત્રણ વખત પુનરાવર્તન ગ્રહ દોષ વધારે છે: 222 (અતિ ચિંતા), 333 (હઠ), 444 (અચાનક ઉતાર-ચઢાવ), 777 (અલગાવ).",

            "kn": 'ಟ್ರಿಪಲ್ ಪುನರಾವರ್ತನೆಗಳು ಗ್ರಹಗಳ ಅಸಮತೋಲನವನ್ನು ವರ್ಧಿಸುತ್ತವೆ: 222 (ತೀವ್ರ ಆತಂಕ), 333 (ಡಾಗ್ಮಾ/ಅಹಂ), 444 (ಹಠಾತ್ ವಿಪ್ಲವಗಳು), 777 (ಬೇರ್ಪಡುವಿಕೆ).',
            "mr": 'तिहेरी पुनरावृत्ती ग्रहांचे असंतुलन वाढवतात: 222 (अत्यंत चिंता), 333 (विश्वास/अहंकार), 444 (अचानक उलथापालथ), 777 (अलिप्तता).'



        }[lang],



        "couple_effect": {



            "en": "REJECTION RISK: Extreme repetition creates intense emotional turbulence, detachment, or sudden marital crises unless neutralized by strong partner support and remedies." if r6_hits else "Safe: Neither grid carries extreme 3x planetary imbalance.",



            "hi": "अस्वीकृति जोखिम: अत्यधिक पुनरावृत्ति से वैवाहिक जीवन में तीव्र तनाव, अलगाव या अचानक संकट आ सकते हैं।" if r6_hits else "सुरक्षित: किसी भी कुंडली में 3x ग्रह असंतुलन नहीं है।",



            "gu": "અસ્વીકૃતિ જોખમ: અતિશય પુનરાવર્તનથી વૈવાહિક જીવનમાં તીવ્ર તણાવ, અલગાવ કે અચાનક સંકટ આવી શકે છે." if r6_hits else "સુરક્ષિત: બંનેમાંથી કોઈ કુંડળીમાં 3x ગ્રહ અસંતુલન નથી.",

            "kn": ('ನಿರಾಕರಣೆ ಅಪಾಯ: ತೀವ್ರವಾದ ಪುನರಾವರ್ತನೆಯು ತೀವ್ರವಾದ ಭಾವನಾತ್ಮಕ ಪ್ರಕ್ಷುಬ್ಧತೆ, ಬೇರ್ಪಡುವಿಕೆ ಅಥವಾ ಹಠಾತ್ ವೈವಾಹಿಕ ಬಿಕ್ಕಟ್ಟುಗಳನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ ಹೊರತು ಬಲವಾದ ಪಾಲುದಾರ ಬೆಂಬಲ ಮತ್ತು ಪರಿಹಾರಗಳಿಂದ ತಟಸ್ಥಗೊಳಿಸದ ಹೊರತು.' if r6_hits else 'ಸುರಕ್ಷಿತ: ಯಾವುದೇ ಗ್ರಿಡ್ ತೀವ್ರ 3x ಗ್ರಹಗಳ ಅಸಮತೋಲನವನ್ನು ಹೊಂದಿರುವುದಿಲ್ಲ.'),
            "mr": ('नाकारण्याचा धोका: अत्यंत पुनरावृत्ती तीव्र भावनिक अशांतता, अलिप्तता किंवा अचानक वैवाहिक संकट निर्माण करते जोपर्यंत मजबूत भागीदार समर्थन आणि उपायांद्वारे तटस्थ होत नाही.' if r6_hits else 'सुरक्षित: कोणत्याही ग्रिडमध्ये अत्यंत 3x ग्रहांचे असंतुलन नाही.')



        }[lang],



    })







    # Rule 7: D4 or D8 should marry after age 30



    r7_hits = []



    if b_dn in (4, 8) and boy_age < 30:



        r7_hits.append(f"{boy_name} (D{b_dn}, age {boy_age} < 30)")



    if g_dn in (4, 8) and girl_age < 30:



        r7_hits.append(f"{girl_name} (D{g_dn}, age {girl_age} < 30)")



    r7_detail = (



        ", ".join(r7_hits) if r7_hits else



        f"{boy_name} (D{b_dn}, age {boy_age}) · {girl_name} (D{g_dn}, age {girl_age})"



    )



    rules_checks.append({



        "rule": "Rule 7",



        "category": "matching",



        "status": "warn" if r7_hits else "ok",



        "title": {



            "en": "People with D4 or D8 should marry after age 30",



            "hi": "भाग्यांक 4 या 8 वाले जातकों को 30 वर्ष की आयु के बाद विवाह करना चाहिए",



            "gu": "ભાગ્યાંક 4 કે 8 ધરાવતી વ્યક્તિએ 30 વર્ષની ઉંમર પછી લગ્ન કરવા જોઈએ",

            "kn": 'D4 ಅಥವಾ D8 ಇರುವವರು 30 ವರ್ಷದ ನಂತರ ಮದುವೆಯಾಗಬೇಕು',
            "mr": 'D4 किंवा D8 असलेल्या लोकांनी वयाच्या 30 नंतर लग्न केले पाहिजे'



        }[lang],



        "detail": r7_detail,



        "why_important": {



            "en": "Destiny 4 (Rahu) and Destiny 8 (Saturn) mature slowly through life tests and career building before age 30.",



            "hi": "भाग्यांक 4 (राहु) और 8 (शनि) 30 वर्ष की आयु तक जीवन के अनुभवों और करियर संघर्ष के बाद परिपक्व होते हैं।",



            "gu": "ભાગ્યાંક 4 (રાહુ) અને 8 (શનિ) 30 વર્ષની ઉંમર સુધી જીવનના અનુભવો અને કારકિર્દી બાદ પરિપક્વ થાય છે.",

            "kn": 'ಡೆಸ್ಟಿನಿ 4 (ರಾಹು) ಮತ್ತು ಡೆಸ್ಟಿನಿ 8 (ಶನಿ) 30 ವರ್ಷಕ್ಕಿಂತ ಮೊದಲು ಜೀವನ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ವೃತ್ತಿಜೀವನದ ಮೂಲಕ ನಿಧಾನವಾಗಿ ಪ್ರಬುದ್ಧವಾಗುತ್ತದೆ.',
            "mr": 'डेस्टिनी 4 (राहू) आणि डेस्टिनी 8 (शनि) वयाच्या 30 वर्षापूर्वी आयुष्याच्या चाचण्या आणि करिअरच्या उभारणीतून हळूहळू परिपक्व होतात.'



        }[lang],



        "couple_effect": {



            "en": "CAUTION: Early marriage before 30 for D4/D8 can bring career distractions and impatience; conscious maturity is advised." if r7_hits else "Safe: Both partners meet the Vedic age-maturity guideline for their Destiny Numbers.",



            "hi": "सावधानी: 30 से पहले विवाह करने पर करियर और धैर्य की परीक्षा हो सकती है; परिपक्व संवाद आवश्यक है।" if r7_hits else "सुरक्षित: दोनों साथी अपने भाग्यांक की आयु-परिपक्वता के अनुकूल हैं।",



            "gu": "સાવચેતી: 30 પહેલા લગ્ન કરવાથી કારકિર્દી અને ધીરજની કસોટી થઈ શકે છે; પરિપક્વ સમજણ જરૂરી છે." if r7_hits else "સુરક્ષિત: બંને સાથી પોતાના ભાગ્યાંકની ઉંમર-પરિपક્વતાને અનુરૂપ છે.",

            "kn": ('ಎಚ್ಚರಿಕೆ: D4/D8 ಗಾಗಿ 30 ರ ಮೊದಲು ಮದುವೆಯು ವೃತ್ತಿ ಗೊಂದಲ ಮತ್ತು ಅಸಹನೆಯನ್ನು ತರಬಹುದು; ಪ್ರಜ್ಞಾಪೂರ್ವಕ ಪ್ರಬುದ್ಧತೆಯನ್ನು ಸೂಚಿಸಲಾಗುತ್ತದೆ.' if r7_hits else 'ಸುರಕ್ಷಿತ: ಇಬ್ಬರೂ ಪಾಲುದಾರರು ತಮ್ಮ ಡೆಸ್ಟಿನಿ ಸಂಖ್ಯೆಗಳಿಗಾಗಿ ವೈದಿಕ ವಯಸ್ಸು-ಪಕ್ವತೆಯ ಮಾರ್ಗಸೂಚಿಯನ್ನು ಪೂರೈಸುತ್ತಾರೆ.'),
            "mr": ('खबरदारी: D4/D8 साठी 30 च्या आधी लवकर लग्न केल्यास करिअरमध्ये व्यत्यय आणि अधीरता येऊ शकते; जाणीवपूर्वक परिपक्वतेचा सल्ला दिला जातो.' if r7_hits else 'सुरक्षित: दोन्ही भागीदार त्यांच्या डेस्टिनी नंबरसाठी वैदिक वय-परिपक्वता मार्गदर्शक तत्त्वे पूर्ण करतात.')



        }[lang],



    })







    # Rule 8: D6 requires strong support (positive 2, 4, 8, or 9)



    r8_hits = []



    if b_dn == 6 and not any(n in boy_pos for n in (2, 4, 8, 9)):



        r8_hits.append(f"{boy_name} (D6 lacks positive 2/4/8/9 support)")



    if g_dn == 6 and not any(n in girl_pos for n in (2, 4, 8, 9)):



        r8_hits.append(f"{girl_name} (D6 lacks positive 2/4/8/9 support)")



    r8_detail = (



        ", ".join(r8_hits) if r8_hits else



        f"{boy_name} (D{b_dn}) · {girl_name} (D{g_dn})"



    )



    rules_checks.append({



        "rule": "Rule 8",



        "category": "matching",



        "status": "warn" if r8_hits else "ok",



        "title": {



            "en": "D6 requires strong support in the grid (good 2, 4, 8, or 9)",



            "hi": "भाग्यांक 6 को कुंडली में शुभ 2, 4, 8, या 9 का मजबूत सहयोग आवश्यक है",



            "gu": "ભાગ્યાંક 6 ને કુંડળીમાં શુભ 2, 4, 8 અથવા 9 નો મજબૂત ટેકો જરૂરી છે",

            "kn": 'D6 ಗೆ ಗ್ರಿಡ್\u200cನಲ್ಲಿ ಬಲವಾದ ಬೆಂಬಲದ ಅಗತ್ಯವಿದೆ (ಉತ್ತಮ 2, 4, 8, ಅಥವಾ 9)',
            "mr": 'D6 ला ग्रीडमध्ये मजबूत समर्थन आवश्यक आहे (चांगले 2, 4, 8, किंवा 9)'



        }[lang],



        "detail": r8_detail,



        "why_important": {



            "en": "Destiny 6 (Venus) governs luxury, romance, and family comfort, which requires grounding from 2, 4, 8, or 9 to stay balanced.",



            "hi": "भाग्यांक 6 (शुक्र) सुख-सुविधा और दांपत्य का कारक है, जिसे संतुलित रखने हेतु 2, 4, 8 या 9 का आधार जरूरी है।",



            "gu": "ભાગ્યાંક 6 (શુક્ર) સુખ-સુવિધા અને દાંપત્યનો કારક છે, જેને સંતુલિત રાખવા 2, 4, 8 કે 9 નો આધાર જરૂરી છે.",

            "kn": 'ಡೆಸ್ಟಿನಿ 6 (ಶುಕ್ರ) ಐಷಾರಾಮಿ, ಪ್ರಣಯ ಮತ್ತು ಕುಟುಂಬದ ಸೌಕರ್ಯವನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ, ಇದು ಸಮತೋಲಿತವಾಗಿರಲು 2, 4, 8, ಅಥವಾ 9 ರಿಂದ ಗ್ರೌಂಡಿಂಗ್ ಅಗತ್ಯವಿರುತ್ತದೆ.',
            "mr": 'डेस्टिनी 6 (शुक्र) लक्झरी, रोमान्स आणि कौटुंबिक सोईवर नियंत्रण ठेवते, ज्याला संतुलित राहण्यासाठी 2, 4, 8 किंवा 9 पासून ग्राउंडिंग आवश्यक आहे.'



        }[lang],



        "couple_effect": {



            "en": "CAUTION: D6 without grounding numbers may cause unrealistic expectations or financial overspending in marriage." if r8_hits else "Safe: D6 support requirement is satisfied, supporting domestic comfort and harmony.",



            "hi": "सावधानी: सहयोगी अंकों के बिना अवास्तविक अपेक्षाएं या अधिक खर्च की प्रवृत्ति हो सकती है।" if r8_hits else "सुरक्षित: भाग्यांक 6 के लिए आवश्यक सहयोग मौजूद है।",



            "gu": "સાવચેતી: સહાયક અંકો વગર અવાસ્તવિક અપેક્ષાઓ કે વધુ ખર્ચની વૃત્તિ થઈ શકે છે." if r8_hits else "સુરક્ષિત: ભાગ્યાંક 6 માટે જરૂરી સહયોગ હાજર છે.",

            "kn": ('ಎಚ್ಚರಿಕೆ: ಗ್ರೌಂಡಿಂಗ್ ಸಂಖ್ಯೆಗಳಿಲ್ಲದ D6 ಅವಾಸ್ತವಿಕ ನಿರೀಕ್ಷೆಗಳನ್ನು ಉಂಟುಮಾಡಬಹುದು ಅಥವಾ ಮದುವೆಯಲ್ಲಿ ಹಣಕಾಸಿನ ಅತಿಯಾದ ಖರ್ಚು ಮಾಡಬಹುದು.' if r8_hits else 'ಸುರಕ್ಷಿತ: D6 ಬೆಂಬಲದ ಅಗತ್ಯವನ್ನು ತೃಪ್ತಿಪಡಿಸಲಾಗಿದೆ, ದೇಶೀಯ ಸೌಕರ್ಯ ಮತ್ತು ಸಾಮರಸ್ಯವನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.'),
            "mr": ('सावधानता: ग्राउंडिंग नंबर नसलेल्या D6 मुळे विवाहात अवास्तव अपेक्षा किंवा आर्थिक जास्त खर्च होऊ शकतो.' if r8_hits else 'सुरक्षित: D6 समर्थनाची आवश्यकता समाधानी आहे, देशांतर्गत आराम आणि सुसंवाद समर्थन करते.')



        }[lang],



    })







    # 5-Year Litigation Check (Page 47 & 87: 9&4, 5&4, or -6 active for 2+ years in next 5 years)



    def _litigation_5yr(prof, label):



        ad_rows = prof["dasha"].get("lifetime_ad", [])



        act_idx = next((i for i, r in enumerate(ad_rows) if r.get("is_active")), 0)



        next5 = ad_rows[act_idx : act_idx + 5]



        nat_counts = prof["natal_grid"]["counts"]



        lit_years = []



        for yr_row in next5:



            comb = dict(nat_counts)



            comb[yr_row["md"]] = comb.get(yr_row["md"], 0) + 1



            comb[yr_row["ad"]] = comb.get(yr_row["ad"], 0) + 1



            v = evaluate_vibrations(comb, prof["core_numbers"]["dn"])



            has_94 = comb.get(9, 0) > 0 and comb.get(4, 0) > 0



            has_54 = comb.get(5, 0) > 0 and comb.get(4, 0) > 0



            has_neg6 = v.get(6) == "-"



            if has_94 or has_54 or has_neg6:



                lit_years.append(str(yr_row["year"]))



        return {



            "name": label,



            "risk": len(lit_years) >= 2,



            "years": lit_years,



        }







    litigation_check = {



        "boy": _litigation_5yr(boy_profile, boy_name),



        "girl": _litigation_5yr(girl_profile, girl_name),



    }







    same_bn_group = ((b_bn in grp_a and g_bn in grp_a) or (b_bn in grp_b and g_bn in grp_b))







    pillars = [



        {



            "key": "emotional",



            "title": {"en": "Emotional Quotient", "hi": "भावनात्मक सामंजस्य (Emotional Quotient)", "gu": "ભાવનાત્મક સુમેળ (Emotional Quotient)", "kn": 'ಭಾವನಾತ್ಮಕ ಅಂಶ', "mr": 'भावनिक अंश'}[lang],



            "score": p1_score,



            "max": 20,



            "desc": {



                "en": f"How each expresses emotion, handles conflict and stays steady day to day. Points for +2 in both grids — present in: {_presence_label(p1_b, p1_g)}.",



                "hi": f"दोनों भावनाओं को कैसे व्यक्त करते हैं और तनाव को कैसे संभालते हैं। दोनों में +2 के अंक — उपस्थित: {_presence_label(p1_b, p1_g)}।",



                "gu": f"બંને લાગણીઓ કેવી રીતે વ્યક્ત કરે છે અને તણાવ કેવી રીતે સંભાળે છે. બંનેમાં +2 ના ગુણ — હાજર: {_presence_label(p1_b, p1_g)}.",

                "kn": f"ಪ್ರತಿಯೊಬ್ಬರೂ ಹೇಗೆ ಭಾವನೆಯನ್ನು ವ್ಯಕ್ತಪಡಿಸುತ್ತಾರೆ, ಸಂಘರ್ಷವನ್ನು ನಿಭಾಯಿಸುತ್ತಾರೆ ಮತ್ತು ದಿನದಿಂದ ದಿನಕ್ಕೆ ಸ್ಥಿರವಾಗಿರುತ್ತಾರೆ. ಎರಡೂ ಗ್ರಿಡ್‌ಗಳಲ್ಲಿ +2 ಗಾಗಿ ಪಾಯಿಂಟ್‌ಗಳು — ಇದರಲ್ಲಿ ಇರುತ್ತವೆ: {_presence_label(p1_b, p1_g)} .",
                "mr": f"प्रत्येकजण भावना कशा प्रकारे व्यक्त करतो, संघर्ष हाताळतो आणि दिवसेंदिवस स्थिर राहतो. दोन्ही ग्रिडमध्ये +2 साठी गुण — यामध्ये उपस्थित आहेत: {_presence_label(p1_b, p1_g)} ."



            }[lang],



        },



        {



            "key": "practical",



            "title": {"en": "Practical Quotient", "hi": "व्यावहारिक तालमेल (Practical Quotient)", "gu": "વ્યવહારિક તાલમેલ (Practical Quotient)", "kn": 'ಪ್ರಾಯೋಗಿಕ ಅಂಶ', "mr": 'व्यावहारिक भागफल'}[lang],



            "score": p2_score,



            "max": 20,



            "desc": {



                "en": f"Decision-making, responsibility and long-term planning. Points for +1, +3 or +9 in both grids — present in: {_presence_label(p2_b, p2_g)}.",



                "hi": f"निर्णय क्षमता, जिम्मेदारी और दीर्घकालिक योजना। +1, +3 या +9 के अंक — उपस्थित: {_presence_label(p2_b, p2_g)}।",



                "gu": f"નિર્ણયશક્તિ, જવાબદારી અને લાંબા ગાળાનું આયોજન. +1, +3 કે +9 ના ગુણ — હાજર: {_presence_label(p2_b, p2_g)}.",

                "kn": f"ನಿರ್ಧಾರ, ಜವಾಬ್ದಾರಿ ಮತ್ತು ದೀರ್ಘಾವಧಿಯ ಯೋಜನೆ. ಎರಡೂ ಗ್ರಿಡ್‌ಗಳಲ್ಲಿ +1, +3 ಅಥವಾ +9 ಗಾಗಿ ಪಾಯಿಂಟ್‌ಗಳು — ಇದರಲ್ಲಿ ಇರುತ್ತವೆ: {_presence_label(p2_b, p2_g)} .",
                "mr": f"निर्णय घेणे, जबाबदारी आणि दीर्घकालीन नियोजन. दोन्ही ग्रिडमध्ये +1, +3 किंवा +9 साठी गुण — यामध्ये उपस्थित आहेत: {_presence_label(p2_b, p2_g)} ."



            }[lang],



        },



        {



            "key": "money",



            "title": {"en": "Money Compatibility", "hi": "आर्थिक अनुकूलता (Money Compatibility)", "gu": "આર્થિક સુસંગતતા (Money Compatibility)", "kn": 'ಹಣದ ಹೊಂದಾಣಿಕೆ', "mr": 'पैशाची सुसंगतता'}[lang],



            "score": p3_score,



            "max": 20,



            "desc": {



                "en": f"Spending, saving, financial discipline and money mindset. Points for +3, +5, +6 or +8 in both grids — present in: {_presence_label(p3_b, p3_g)}.",



                "hi": f"खर्च, बचत, आर्थिक अनुशासन और धन के प्रति दृष्टिकोण। +3, +5, +6 या +8 के अंक — उपस्थित: {_presence_label(p3_b, p3_g)}।",



                "gu": f"ખર્ચ, બચત, નાણાકીય શિસ્ત અને ધન પ્રત્યેની વિચારસરણી. +3, +5, +6 કે +8 ના ગુણ — હાજર: {_presence_label(p3_b, p3_g)}.",

                "kn": f"ಖರ್ಚು, ಉಳಿತಾಯ, ಆರ್ಥಿಕ ಶಿಸ್ತು ಮತ್ತು ಹಣದ ಮನಸ್ಥಿತಿ. ಎರಡೂ ಗ್ರಿಡ್‌ಗಳಲ್ಲಿ +3, +5, +6 ಅಥವಾ +8 ಗಾಗಿ ಪಾಯಿಂಟ್‌ಗಳು — ಇಲ್ಲಿವೆ: {_presence_label(p3_b, p3_g)} .",
                "mr": f"खर्च, बचत, आर्थिक शिस्त आणि पैशाची मानसिकता. दोन्ही ग्रिडमध्ये +3, +5, +6 किंवा +8 साठी गुण — यामध्ये उपस्थित आहेत: {_presence_label(p3_b, p3_g)} ."



            }[lang],



        },



        {



            "key": "root_destiny",



            "title": {"en": "Root & Destiny Matching", "hi": "मूलांक एवं भाग्यांक मिलान", "gu": "મૂળાંક અને ભાગ્યાંક મિલાન", "kn": 'ರೂಟ್ ಮತ್ತು ಡೆಸ್ಟಿನಿ ಹೊಂದಾಣಿಕೆ', "mr": 'रूट आणि डेस्टिनी मॅचिंग'}[lang],



            "score": p4_score,



            "max": 20,



            "desc": {



                "en": f"Basic Numbers {b_bn} and {g_bn} {bn_desc}. Destiny Numbers {b_dn} and {g_dn} {dn_desc} — how well their life purposes align.",



                "hi": f"मूलांक {b_bn} व {g_bn} ({bn_pts}/10) तथा भाग्यांक {b_dn} व {g_dn} ({dn_pts}/10) — जीवन के उद्देश्यों का तालमेल।",



                "gu": f"મૂળાંક {b_bn} અને {g_bn} ({bn_pts}/10) તથા ભાગ્યાંક {b_dn} અને {g_dn} ({dn_pts}/10) — જીવનના હેતુઓનો તાલમેલ.",

                "kn": f"ಮೂಲ ಸಂಖ್ಯೆಗಳು {b_bn} ಮತ್ತು {g_bn} {bn_desc} . ಡೆಸ್ಟಿನಿ ಸಂಖ್ಯೆಗಳು {b_dn} ಮತ್ತು {g_dn} {dn_desc} - ಅವರ ಜೀವನದ ಉದ್ದೇಶಗಳು ಎಷ್ಟು ಚೆನ್ನಾಗಿ ಹೊಂದಾಣಿಕೆಯಾಗುತ್ತವೆ.",
                "mr": f"मूलभूत संख्या {b_bn} आणि {g_bn} {bn_desc} . डेस्टिनी नंबर्स {b_dn} आणि {g_dn} {dn_desc} — त्यांचे जीवन उद्देश किती चांगले संरेखित करतात."



            }[lang],



        },



        {



            "key": "marriage_saving",



            "title": {"en": "Marriage-saving numbers", "hi": "विवाह-रक्षक अंक (+3, +7, +8)", "gu": "લગ્ન-રક્ષક અંકો (+3, +7, +8)", "kn": 'ಮದುವೆ ಉಳಿಸುವ ಸಂಖ್ಯೆಗಳು', "mr": 'विवाह-बचत संख्या'}[lang],



            "score": p5_score,



            "max": 20,



            "desc": {



                "en": (



                    f"Extra points for +3, +7 or +8 in either grid. Found: {', '.join('+' + str(n) for n in ms_nums)}."



                    if ms_nums else



                    "Extra points for +3, +7 or +8 in either grid. None found. +3 brings communication harmony, +7 spiritual bonding, +8 discipline and long-term commitment."



                ),



                "hi": (



                    f"किसी भी कुंडली में +3, +7 या +8 के अतिरिक्त अंक। प्राप्त: {', '.join('+' + str(n) for n in ms_nums)}।"



                    if ms_nums else



                    "किसी भी कुंडली में +3, +7 या +8 सकारात्मक रूप से नहीं हैं। +3 संवाद, +7 आध्यात्मिक जुड़ाव और +8 दीर्घकालिक समर्पण देता है।"



                ),



                "gu": (



                    f"બંનેમાંથી કોઈ કુંડળીમાં +3, +7 કે +8 ના વધારાના ગુણ. મળેલ: {', '.join('+' + str(n) for n in ms_nums)}."



                    if ms_nums else



                    "બંનેમાંથી કોઈ કુંડળીમાં +3, +7 કે +8 સકારાત્મક નથી. +3 સંવાદ, +7 આધ્યાત્મિક જોડાણ અને +8 લાંબા ગાળાનું સમર્પણ આપે છે."



                ),

                "kn": (f"ಗ್ರಿಡ್‌ನಲ್ಲಿ +3, +7 ಅಥವಾ +8 ಗಾಗಿ ಹೆಚ್ಚುವರಿ ಅಂಕಗಳು. ಕಂಡುಬಂದಿದೆ: {', '.join('+' + str(n) for n in ms_nums)} ." if ms_nums else 'ಗ್ರಿಡ್\u200cನಲ್ಲಿ +3, +7 ಅಥವಾ +8 ಗಾಗಿ ಹೆಚ್ಚುವರಿ ಅಂಕಗಳು. ಯಾವುದೂ ಕಂಡುಬಂದಿಲ್ಲ. +3 ಸಂವಹನ ಸಾಮರಸ್ಯ, +7 ಆಧ್ಯಾತ್ಮಿಕ ಬಂಧ, +8 ಶಿಸ್ತು ಮತ್ತು ದೀರ್ಘಾವಧಿಯ ಬದ್ಧತೆಯನ್ನು ತರುತ್ತದೆ.'),
                "mr": (f"कोणत्याही ग्रिडमध्ये +3, +7 किंवा +8 साठी अतिरिक्त गुण. सापडले: {', '.join('+' + str(n) for n in ms_nums)} ." if ms_nums else 'कोणत्याही ग्रिडमध्ये +3, +7 किंवा +8 साठी अतिरिक्त गुण. काहीही सापडले नाही. +3 संवाद सुसंवाद, +7 आध्यात्मिक बंधन, +8 शिस्त आणि दीर्घकालीन वचनबद्धता आणते.')



            }[lang],



        },



    ]







    weak_pillars = [p["title"].lower() for p in pillars if p["score"] < 15]



    weak_str = " and ".join(weak_pillars[:2]) if weak_pillars else "none"







    return {



        "lang": lang,



        "consultant": boy_profile["consultant"],



        "boy": {



            "name": boy_name,



            "dob": boy_profile["client"]["dob"].replace("/", "-"),



            "age": boy_age,



            "bn": b_bn,



            "dn": b_dn,



            "bn_planet": boy_profile["core_numbers"]["bn_planet"],



            "dn_planet": boy_profile["core_numbers"]["dn_planet"],



            "grid": boy_profile["natal_grid"],



            "vibrations": boy_profile["natal_vibrations"],



            "yogas": boy_profile["yogas"],



        },



        "girl": {



            "name": girl_name,



            "dob": girl_profile["client"]["dob"].replace("/", "-"),



            "age": girl_age,



            "bn": g_bn,



            "dn": g_dn,



            "bn_planet": girl_profile["core_numbers"]["bn_planet"],



            "dn_planet": girl_profile["core_numbers"]["dn_planet"],



            "grid": girl_profile["natal_grid"],



            "vibrations": girl_profile["natal_vibrations"],



            "yogas": girl_profile["yogas"],



        },



        "total_score": total_score,



        "verdict": verdict,



        "verdict_sub": verdict_sub,



        "verdict_level": verdict_level,



        "pillars": pillars,



        "rules_checks": rules_checks,



        "litigation_check": litigation_check,



        "same_bn_group": same_bn_group,



        "weak_summary": weak_str,



        "generated_on": today.strftime("%d %B %Y"),



        "boy_full": boy_profile,



        "girl_full": girl_profile,



        "boy_forward_grids": boy_forward_grids,



        "girl_forward_grids": girl_forward_grids,



    }











# Curated meaningful Indian & modern names by starting letter, tagged by gender ("M" or "F")



CURATED_NAMES_BY_ALPHA = {



    "A": [("Aarav", "M"), ("Aarush", "M"), ("Aaryan", "M"), ("Aayush", "M"), ("Advait", "M"), ("Agastya", "M"), ("Akash", "M"), ("Akshay", "M"), ("Aman", "M"), ("Amit", "M"), ("Anirudh", "M"), ("Ansh", "M"), ("Aravind", "M"), ("Arjun", "M"), ("Aryan", "M"), ("Atharv", "M"), ("Ayush", "M"), ("Aadya", "F"), ("Aahana", "F"), ("Aanya", "F"), ("Aditi", "F"), ("Ananya", "F"), ("Anika", "F"), ("Anjali", "F"), ("Arohi", "F"), ("Avani", "F"), ("Avni", "F")],



    "B": [("Bhavin", "M"), ("Brijesh", "M"), ("Bhavesh", "M"), ("Bhavna", "F"), ("Bhavya", "F"), ("Bhoomi", "F")],



    "C": [("Chaitanya", "M"), ("Chirag", "M"), ("Chetan", "M"), ("Charvi", "F"), ("Chitra", "F"), ("Chhaya", "F")],



    "D": [("Darsh", "M"), ("Darshan", "M"), ("Dev", "M"), ("Devansh", "M"), ("Devesh", "M"), ("Dhruv", "M"), ("Dinesh", "M"), ("Disha", "F"), ("Divya", "F"), ("Diya", "F"), ("Drishti", "F")],



    "E": [("Ekansh", "M"), ("Eshaan", "M"), ("Eesha", "F"), ("Esha", "F"), ("Ekta", "F")],



    "F": [("Farhan", "M"), ("Falgun", "M"), ("Forum", "F"), ("Falguni", "F")],



    "G": [("Gaurav", "M"), ("Gautam", "M"), ("Gopal", "M"), ("Gourav", "M"), ("Garima", "F"), ("Geeta", "F"), ("Gauri", "F"), ("Gunjan", "F")],



    "H": [("Harsh", "M"), ("Harshad", "M"), ("Harshil", "M"), ("Hemant", "M"), ("Hitesh", "M"), ("Hriday", "M"), ("Heena", "F"), ("Hetal", "F"), ("Himani", "F")],



    "I": [("Ishaan", "M"), ("Ishan", "M"), ("Indrajit", "M"), ("Ira", "F"), ("Isha", "F"), ("Ishita", "F")],



    "J": [("Jai", "M"), ("Jaideep", "M"), ("Jatin", "M"), ("Jay", "M"), ("Jayesh", "M"), ("Jigar", "M"), ("Jignesh", "M"), ("Janki", "F"), ("Jiya", "F"), ("Juhi", "F"), ("Jyoti", "F")],



    "K": [("Kabir", "M"), ("Kalpesh", "M"), ("Kamal", "M"), ("Karan", "M"), ("Kartik", "M"), ("Ketan", "M"), ("Keyur", "M"), ("Kishan", "M"), ("Krishna", "M"), ("Kunal", "M"), ("Kushal", "M"), ("Kajal", "F"), ("Kavita", "F"), ("Kavya", "F"), ("Khushi", "F"), ("Kiran", "F"), ("Komal", "F"), ("Krupa", "F")],



    "L": [("Laksh", "M"), ("Lakshay", "M"), ("Lalit", "M"), ("Lokesh", "M"), ("Lavanya", "F"), ("Laxmi", "F"), ("Leena", "F")],



    "M": [("Madhav", "M"), ("Mahesh", "M"), ("Manan", "M"), ("Manav", "M"), ("Manish", "M"), ("Mayank", "M"), ("Meet", "M"), ("Mihir", "M"), ("Milan", "M"), ("Mohit", "M"), ("Moksh", "M"), ("Mahima", "F"), ("Mansi", "F"), ("Meera", "F"), ("Mitali", "F"), ("Muskan", "F")],



    "N": [("Nakul", "M"), ("Naman", "M"), ("Naresh", "M"), ("Nikhil", "M"), ("Nilesh", "M"), ("Nirav", "M"), ("Nitesh", "M"), ("Nitin", "M"), ("Nandini", "F"), ("Navya", "F"), ("Neha", "F"), ("Nidhi", "F"), ("Nikita", "F"), ("Nisha", "F"), ("Nitya", "F")],



    "O": [("Om", "M"), ("Omkar", "M"), ("Ojas", "M"), ("Ojasvi", "F"), ("Oorja", "F")],



    "P": [("Pankaj", "M"), ("Paras", "M"), ("Parth", "M"), ("Pavan", "M"), ("Pranav", "M"), ("Prashant", "M"), ("Pratik", "M"), ("Prem", "M"), ("Palak", "F"), ("Pallavi", "F"), ("Payal", "F"), ("Pooja", "F"), ("Prachi", "F"), ("Priya", "F"), ("Priyanka", "F"), ("Purvi", "F")],



    "Q": [("Qasim", "M"), ("Qamar", "F")],



    "R": [("Rachit", "M"), ("Raghav", "M"), ("Rahul", "M"), ("Raj", "M"), ("Rajesh", "M"), ("Rakesh", "M"), ("Ramesh", "M"), ("Ravi", "M"), ("Rishabh", "M"), ("Rishi", "M"), ("Ritesh", "M"), ("Rohan", "M"), ("Rohit", "M"), ("Rudra", "M"), ("Radha", "F"), ("Rashi", "F"), ("Rashmi", "F"), ("Rency", "F"), ("Rhea", "F"), ("Riddhi", "F"), ("Riya", "F"), ("Roshni", "F"), ("Rupal", "F")],



    "S": [("Sagar", "M"), ("Sahil", "M"), ("Samarth", "M"), ("Sameer", "M"), ("Sandeep", "M"), ("Sanjay", "M"), ("Sanket", "M"), ("Sanskar", "M"), ("Sarthak", "M"), ("Saurabh", "M"), ("Shaurya", "M"), ("Shiv", "M"), ("Shivam", "M"), ("Shlok", "M"), ("Shubham", "M"), ("Siddharth", "M"), ("Soham", "M"), ("Sumit", "M"), ("Sunil", "M"), ("Sunny", "M"), ("Suraj", "M"), ("Suresh", "M"), ("Sakshi", "F"), ("Saloni", "F"), ("Sanjana", "F"), ("Seema", "F"), ("Shikha", "F"), ("Shivani", "F"), ("Shraddha", "F"), ("Shreya", "F"), ("Simran", "F"), ("Smita", "F"), ("Sneha", "F"), ("Sonal", "F"), ("Sonali", "F"), ("Suhani", "F"), ("Suman", "F"), ("Swati", "F")],



    "T": [("Tanay", "M"), ("Tanish", "M"), ("Tapan", "M"), ("Tarun", "M"), ("Tejas", "M"), ("Tirth", "M"), ("Tushar", "M"), ("Tanvi", "F"), ("Trisha", "F"), ("Tulsi", "F")],



    "U": [("Uday", "M"), ("Ujjwal", "M"), ("Umang", "M"), ("Umesh", "M"), ("Utkarsh", "M"), ("Uma", "F"), ("Urvi", "F"), ("Urvashi", "F")],



    "V": [("Vaibhav", "M"), ("Vansh", "M"), ("Varun", "M"), ("Ved", "M"), ("Vedant", "M"), ("Veer", "M"), ("Vihaan", "M"), ("Vijay", "M"), ("Vikas", "M"), ("Vikram", "M"), ("Vinay", "M"), ("Vipul", "M"), ("Viral", "M"), ("Vishal", "M"), ("Vivek", "M"), ("Vaishali", "F"), ("Vibha", "F"), ("Vidhi", "F"), ("Vrinda", "F")],



    "W": [("Wasim", "M"), ("Wafa", "F")],



    "X": [("Xavier", "M"), ("Xenia", "F")],



    "Y": [("Yash", "M"), ("Yogesh", "M"), ("Yuvraj", "M"), ("Yashvi", "F"), ("Yamini", "F")],



    "Z": [("Zubin", "M"), ("Zoya", "F"), ("Zara", "F")],



}











def _target_friendly_numbers(bn: int, dn: int) -> Tuple[List[int], List[int]]:



    """Returns (best_target_nums, all_friendly_nums) compatible with both BN and DN."""



    bn_f = {int(x.strip()) for x in PLANET_INFO[bn]["en"]["friendly_nums"].split(",") if x.strip().isdigit()}



    bn_e = {int(x.strip()) for x in PLANET_INFO[bn]["en"]["enemy_nums"].split(",") if x.strip().isdigit()}



    dn_f = {int(x.strip()) for x in PLANET_INFO[dn]["en"]["friendly_nums"].split(",") if x.strip().isdigit()}



    dn_e = {int(x.strip()) for x in PLANET_INFO[dn]["en"]["enemy_nums"].split(",") if x.strip().isdigit()}







    both_friendly = sorted((bn_f | {bn}) & (dn_f | {dn}) - bn_e - dn_e)



    safe_bn = sorted((bn_f | {bn}) - bn_e - dn_e)



    # Prefer universal wealth/harmony numbers 1, 5, 6, 3 first



    priority = [5, 6, 1, 3, 9, 2, 7, 4, 8]



    best = [n for n in priority if n in both_friendly] or [n for n in priority if n in safe_bn] or [5, 6, 1]



    return best, sorted(bn_f | {bn})











def analyze_and_suggest_names(name: str, dob_str: str, preferred_alpha: str = "", gender: str = "Male") -> Dict[str, Any]:



    """



    Analyzes existing name Chaldean vibrations against DOB (BN & DN),



    suggests minimal phonetic spelling corrections without changing meaning,



    and suggests gender-matched new names for given starting alphabet(s).



    """



    profile = compile_full_numerology_profile(name, dob_str, gender=gender)



    bn = profile["core_numbers"]["bn"]



    dn = profile["core_numbers"]["dn"]



    best_targets, friendly_bn = _target_friendly_numbers(bn, dn)



    target_g = "F" if str(gender).strip().lower().startswith("f") else "M"







    def _chaldean_stats(nm: str) -> Dict[str, Any]:



        cleaned = "".join(c for c in nm if c.isalpha() or c == " ")



        letters = [c.upper() for c in cleaned if c.isalpha()]



        total = sum(CHALDEAN_MAP.get(c, 0) for c in letters)



        single = reduce_to_single_digit(total) if total > 0 else 1



        breakdown = [{"ch": c, "val": CHALDEAN_MAP.get(c, 0)} for c in letters]



        harmony = evaluate_name_harmony(single, bn, dn, "en")



        return {



            "name": nm,



            "compound": total,



            "namank": single,



            "breakdown": breakdown,



            "harmony": harmony,



        }







    current = _chaldean_stats(name)







    # Generate meaning-preserving phonetic spelling variations on first word (or full name)



    parts = [p for p in name.strip().split() if p]



    first = parts[0] if parts else name.strip()



    rest = " ".join(parts[1:]) if len(parts) > 1 else ""







    candidates = []



    seen = {name.strip().lower()}







    def _add_cand(new_first: str, note: str):



        full = f"{new_first} {rest}".strip() if rest else new_first



        key = full.lower()



        if key in seen or not new_first:



            return



        seen.add(key)



        st = _chaldean_stats(full)



        if st["namank"] in best_targets:



            candidates.append({**st, "change_note": note, "is_best": st["namank"] == best_targets[0]})







    # 1. Double an existing vowel or soft consonant (preserves pronunciation & meaning)



    for idx, ch in enumerate(first):



        low = ch.lower()



        if low in "aeiourlmnsthk":



            doubled = first[:idx + 1] + low + first[idx + 1:]



            _add_cand(doubled, f"Double '{low}' (+{CHALDEAN_MAP.get(ch.upper(), 0)})")







    # 2. Insert silent 'h' after consonants (k->kh, t->th, s->sh, g->gh, b->bh, d->dh, p->ph) or 'a'/'e' at end



    for idx, ch in enumerate(first):



        if ch.lower() in "ktgbdspr":



            with_h = first[:idx + 1] + "h" + first[idx + 1:]



            _add_cand(with_h, f"Add 'h' after '{ch}' (+5)")



    for suffix in ("a", "e", "h", "i", "y"):



        _add_cand(first + suffix, f"Add trailing '{suffix}' (+{CHALDEAN_MAP.get(suffix.upper(), 0)})")







    # 3. Remove duplicate consecutive letter if present



    for idx in range(len(first) - 1):



        if first[idx].lower() == first[idx + 1].lower():



            trimmed = first[:idx + 1] + first[idx + 2:]



            _add_cand(trimmed, f"Single '{first[idx].lower()}' (-{CHALDEAN_MAP.get(first[idx].upper(), 0)})")







    # 4. Two-letter adjustments (e.g. double + trailing) if still few candidates



    if len(candidates) < 5:



        for idx, ch in enumerate(first):



            if ch.lower() in "aeiou":



                d = first[:idx + 1] + ch.lower() + first[idx + 1:]



                for suf in ("a", "e", "h"):



                    _add_cand(d + suf, f"Double '{ch.lower()}' & add '{suf}'")







    candidates.sort(key=lambda x: (0 if x["is_best"] else 1, best_targets.index(x["namank"]), abs(len(x["name"]) - len(name))))







    # Alphabet-based new name suggestions



    alpha_raw = (preferred_alpha or "").strip().upper()



    if not alpha_raw:



        alpha_raw = first[0].upper() if first else "A"



    alpha_letters = [c for c in alpha_raw if c.isalpha()]



    alpha_suggestions = []



    for al in alpha_letters[:3]:



        pool = CURATED_NAMES_BY_ALPHA.get(al, [])



        for nm, nm_gender in pool:



            if nm_gender != target_g:



                continue



            full_nm = f"{nm} {rest}".strip() if rest else nm



            st = _chaldean_stats(full_nm)



            if st["namank"] in best_targets:



                alpha_suggestions.append({**st, "starts_with": al, "gender": gender, "is_best": st["namank"] == best_targets[0]})



    alpha_suggestions.sort(key=lambda x: (0 if x["is_best"] else 1, best_targets.index(x["namank"])))







    return {



        "dob": profile["client"]["dob"].replace("/", "-"),



        "gender": "Female" if target_g == "F" else "Male",



        "bn": bn,



        "dn": dn,



        "bn_planet": profile["core_numbers"]["bn_planet"],



        "dn_planet": profile["core_numbers"]["dn_planet"],



        "best_targets": best_targets,



        "current": current,



        "spelling_suggestions": candidates[:12],



        "alphabet_query": "".join(alpha_letters[:3]),



        "alphabet_suggestions": alpha_suggestions[:15],



    }











def analyze_and_suggest_mobile(mobile: str, dob_str: str, compare_mobile: str = "") -> Dict[str, Any]:



    """



    Analyzes an existing mobile number against DOB (BN, DN, Natal Grid),



    flags harmful digit pairs, and optionally compares a second mobile number



    entered by the user side-by-side without modifying the existing number.



    """



    profile = compile_full_numerology_profile("Client", dob_str)



    bn = profile["core_numbers"]["bn"]



    dn = profile["core_numbers"]["dn"]



    natal_counts = profile["natal_grid"]["counts"]



    best_targets, _ = _target_friendly_numbers(bn, dn)







    def _clean_mob(raw: str) -> str:



        d = "".join(c for c in (raw or "") if c.isdigit())



        if len(d) > 10 and d.startswith("91"):



            d = d[2:]



        return d







    digits_only = _clean_mob(mobile)



    if len(digits_only) < 6:



        raise ValueError("Please enter a valid mobile number (at least 6–10 digits).")







    p_bn = PLANET_INFO[bn]["en"]



    friendly_bn = {int(x.strip()) for x in p_bn["friendly_nums"].split(",") if x.strip().isdigit()}



    enemy_bn = {int(x.strip()) for x in p_bn["enemy_nums"].split(",") if x.strip().isdigit()}







    harmful_pairs = {"28", "82", "48", "84", "49", "94", "24", "42", "18", "81", "68", "86"}



    lucky_pairs = {"15", "51", "16", "61", "35", "53", "36", "63", "56", "65", "19", "91", "13", "31"}







    def _eval_num(num_str: str) -> Dict[str, Any]:



        d_list = [int(c) for c in num_str]



        comp = sum(d_list)



        root = reduce_to_single_digit(comp)



        pairs = [num_str[i:i + 2] for i in range(len(num_str) - 1)]



        bad_found = sorted({p for p in pairs if p in harmful_pairs})



        good_found = sorted({p for p in pairs if p in lucky_pairs})



        fills_missing = sorted({d for d in d_list if d > 0 and natal_counts.get(d, 0) == 0 and d in (1, 3, 5, 6, 7)})



        ends_well = d_list[-1] in (1, 3, 5, 6, 9)







        score = 50



        if root in best_targets:



            score += 30



        elif root in friendly_bn or root == dn:



            score += 20



        elif root in enemy_bn:



            score -= 20



        score += min(15, len(good_found) * 5)



        score -= min(25, len(bad_found) * 10)



        if ends_well:



            score += 10



        if fills_missing:



            score += 5



        score = max(0, min(100, score))







        verdict = "Highly Lucky" if score >= 75 else ("Balanced / Usable" if score >= 50 else "Needs Correction")



        return {



            "mobile": num_str,



            "compound": comp,



            "root": root,



            "score": score,



            "verdict": verdict,



            "bad_pairs": bad_found,



            "good_pairs": good_found,



            "fills_missing": fills_missing,



            "ends_well": ends_well,



        }







    current = _eval_num(digits_only)



    candidate = None



    comparison_summary = ""



    comp_digits = _clean_mob(compare_mobile)



    if comp_digits:



        if len(comp_digits) < 6:



            raise ValueError("Please enter a valid second mobile number (at least 6–10 digits).")



        candidate = _eval_num(comp_digits)



        if candidate["score"] > current["score"]:



            comparison_summary = f"New number {candidate['mobile']} ({candidate['score']}/100) is stronger for your DOB than existing {current['mobile']} ({current['score']}/100)."



        elif candidate["score"] < current["score"]:



            comparison_summary = f"Existing number {current['mobile']} ({current['score']}/100) is stronger for your DOB than {candidate['mobile']} ({candidate['score']}/100)."



        else:



            comparison_summary = f"Both numbers score {current['score']}/100 for your DOB."







    return {



        "dob": profile["client"]["dob"].replace("/", "-"),



        "bn": bn,



        "dn": dn,



        "bn_planet": profile["core_numbers"]["bn_planet"],



        "dn_planet": profile["core_numbers"]["dn_planet"],



        "best_targets": best_targets,



        "current": current,



        "compare": candidate,



        "comparison_summary": comparison_summary,



    }











def compile_business_partnership_report(



    partners: List[Dict[str, str]],



    business_name: str = "",



    lang: str = "en",



) -> Dict[str, Any]:



    """



    Computes a comprehensive Business Partnership Numerology Report for 1, 2, 3, or N partners



    using their dates of birth, Lo Shu/Vedic Grids, Yogas, and active Dashas.



    Supports English ('en'), Hindi ('hi'), and Gujarati ('gu').



    """



    from vedic_translations import PLANET_INFO







    lang = lang if lang in ("en", "hi", "gu", "kn", "mr") else "en"



    clean_partners = [



        {"name": (p.get("name") or "").strip(), "dob": (p.get("dob") or "").strip()}



        for p in (partners or [])



        if (p.get("name") or "").strip() and (p.get("dob") or "").strip()



    ]



    if not clean_partners:



        raise ValueError("At least one partner with Name and Date of Birth is required.")







    ROLE_BY_BN = {



        1: {"en": "Visionary Leader & Managing Director", "hi": "मुख्य नेतृत्वकर्ता एवं प्रबंध निदेशक (MD)", "gu": "મુખ્ય નેતૃત્વકર્તા અને મેનેજિંગ ડિરેક્ટર (MD)", "kn": 'ದೂರದೃಷ್ಟಿಯ ನಾಯಕ ಮತ್ತು ವ್ಯವಸ್ಥಾಪಕ ನಿರ್ದೇಶಕ', "mr": 'दूरदर्शी नेते आणि व्यवस्थापकीय संचालक'},



        2: {"en": "Client Relations, Diplomacy & Creative Lead", "hi": "क्लाइंट संबंध, कूटनीति एवं रचनात्मक प्रमुख", "gu": "ક્લાયન્ટ સંબંધો, કૂટનીતિ અને ક્રિએટિવ વડા", "kn": 'ಗ್ರಾಹಕ ಸಂಬಂಧಗಳು, ರಾಜತಾಂತ್ರಿಕತೆ ಮತ್ತು ಸೃಜನಾತ್ಮಕ ನಾಯಕತ್ವ', "mr": 'क्लायंट रिलेशन, डिप्लोमसी आणि क्रिएटिव्ह लीड'},



        3: {"en": "Strategy, Expansion, Advisory & PR", "hi": "रणनीति, विस्तार, सलाह एवं जनसंपर्क (PR)", "gu": "વ્યૂહરચના, વિસ્તરણ, સલાહ અને જનસંપર્ક (PR)", "kn": 'ಕಾರ್ಯತಂತ್ರ, ವಿಸ್ತರಣೆ, ಸಲಹಾ & PR', "mr": 'धोरण, विस्तार, सल्लागार आणि जनसंपर्क'},



        4: {"en": "Systems, Tech Architecture & Execution", "hi": "सिस्टम, तकनीकी संरचना एवं निष्पादन", "gu": "સિસ્ટમ, ટેકનિકલ માળખું અને અમલીકરણ", "kn": 'ಸಿಸ್ಟಮ್ಸ್, ಟೆಕ್ ಆರ್ಕಿಟೆಕ್ಚರ್ & ಎಕ್ಸಿಕ್ಯೂಶನ್', "mr": 'प्रणाली, टेक आर्किटेक्चर आणि अंमलबजावणी'},



        5: {"en": "Commerce, Sales, Marketing & Cash Flow", "hi": "व्यापार, बिक्री, मार्केटिंग एवं नकदी प्रवाह", "gu": "વ્યાપાર, વેચાણ, માર્કેટિંગ અને રોકડ પ્રવાહ", "kn": 'ವಾಣಿಜ್ಯ, ಮಾರಾಟ, ಮಾರ್ಕೆಟಿಂಗ್ ಮತ್ತು ನಗದು ಹರಿವು', "mr": 'वाणिज्य, विक्री, विपणन आणि रोख प्रवाह'},



        6: {"en": "Brand Luxury, Finance & Customer Experience", "hi": "ब्रांड प्रतिष्ठा, वित्त एवं ग्राहक अनुभव", "gu": "બ્રાન્ડ પ્રતિષ્ઠા, નાણાં અને ગ્રાહક અનુભવ", "kn": 'ಬ್ರಾಂಡ್ ಐಷಾರಾಮಿ, ಹಣಕಾಸು ಮತ್ತು ಗ್ರಾಹಕರ ಅನುಭವ', "mr": 'ब्रँड लक्झरी, वित्त आणि ग्राहक अनुभव'},



        7: {"en": "Research, Analytics, Risk & Quality Audit", "hi": "शोध, विश्लेषण, जोखिम एवं गुणवत्ता जांच", "gu": "સંશોધન, વિશ્લેષણ, જોખમ અને ગુણવત્તા તપાસ", "kn": 'ಸಂಶೋಧನೆ, ವಿಶ್ಲೇಷಣೆ, ಅಪಾಯ ಮತ್ತು ಗುಣಮಟ್ಟದ ಆಡಿಟ್', "mr": 'संशोधन, विश्लेषण, जोखीम आणि गुणवत्ता ऑडिट'},



        8: {"en": "Operations, Legal Compliance & Asset Scaling", "hi": "संचालन, कानूनी अनुपालन एवं संपत्ति निर्माण", "gu": "સંચાલન, કાયદાકીય વ્યવસ્થા અને મિલકત નિર્માણ", "kn": 'ಕಾರ್ಯಾಚರಣೆಗಳು, ಕಾನೂನು ಅನುಸರಣೆ ಮತ್ತು ಆಸ್ತಿ ಸ್ಕೇಲಿಂಗ್', "mr": 'ऑपरेशन्स, कायदेशीर अनुपालन आणि मालमत्ता स्केलिंग'},



        9: {"en": "High-Energy Execution, Territory & Crisis Lead", "hi": "ऊर्जावान निष्पादन, विस्तार एवं संकट प्रबंधन", "gu": "ઊર્જાવાન અમલીકરણ, વિસ્તરણ અને કટોકટી વ્યવસ્થાપન", "kn": 'ಹೈ-ಎನರ್ಜಿ ಎಕ್ಸಿಕ್ಯೂಶನ್, ಟೆರಿಟರಿ ಮತ್ತು ಕ್ರೈಸಿಸ್ ಲೀಡ್', "mr": 'उच्च-ऊर्जा अंमलबजावणी, प्रदेश आणि संकट आघाडी'},



    }







    BUSINESS_SECTORS_BY_NUM = {



        1: {



            "en": ("Leadership, Government & Venture Building", "Startups, Corporate Consulting, Administration, Solar/Energy, Executive Coaching"),



            "hi": ("नेतृत्व, प्रशासन एवं नया उद्यम", "स्टार्टअप, कॉर्पोरेट कंसल्टिंग, प्रशासन, ऊर्जा/सोलर, लीडरशिप कोचिंग"),



            "gu": ("નેતૃત્વ, વહીવટ અને નવું સાહસ", "સ્ટાર્ટઅપ, કોર્પોરેટ કન્સલ્ટિંગ, વહીવટ, ઊર્જા/સોલાર, લીડરશિપ કોચિંગ"),

            "kn": ("Leadership, Government & Venture Building", "Startups, Corporate Consulting, Administration, Solar/Energy, Executive Coaching"),
            "mr": ("Leadership, Government & Venture Building", "Startups, Corporate Consulting, Administration, Solar/Energy, Executive Coaching")



        },



        2: {



            "en": ("Hospitality, Wellness & Creative Media", "Healthcare, Dairy/Beverages, Hospitality, Counseling, Content & Design"),



            "hi": ("आतिथ्य, स्वास्थ्य एवं रचनात्मक मीडिया", "स्वास्थ्य सेवा, डेयरी/पेय, हॉस्पिटैलिटी, परामर्श, कंटेंट एवं डिजाइन"),



            "gu": ("હોસ્પિટાલિટી, આરોગ્ય અને ક્રિએટિવ મીડિયા", "આરોગ્ય સેવા, ડેરી/પીણાં, હોસ્પિટાલિટી, કાઉન્સેલિંગ, કન્ટેન્ટ અને ડિઝાઇન"),

            "kn": ("Hospitality, Wellness & Creative Media", "Healthcare, Dairy/Beverages, Hospitality, Counseling, Content & Design"),
            "mr": ("Hospitality, Wellness & Creative Media", "Healthcare, Dairy/Beverages, Hospitality, Counseling, Content & Design")



        },



        3: {



            "en": ("Education, Advisory & Knowledge Brands", "EdTech, Training Academies, Legal/Tax/Financial Advisory, Publishing, Spiritual & Astro Consulting"),



            "hi": ("शिक्षा, सलाहकार एवं ज्ञान आधारित व्यवसाय", "एडटेक, प्रशिक्षण संस्थान, कानूनी/कर/वित्तीय सलाह, प्रकाशन, आध्यात्मिक परामर्श"),



            "gu": ("શિક્ષણ, સલાહકાર અને જ્ઞાન આધારિત વ્યવસાય", "એડટેક, તાલીમ સંસ્થા, કાનૂની/ટેક્સ/નાણાકીય સલાહ, પ્રકાશન, જ્યોતિષ/વાસ્તુ સલાહ"),

            "kn": ("Education, Advisory & Knowledge Brands", "EdTech, Training Academies, Legal/Tax/Financial Advisory, Publishing, Spiritual & Astro Consulting"),
            "mr": ("Education, Advisory & Knowledge Brands", "EdTech, Training Academies, Legal/Tax/Financial Advisory, Publishing, Spiritual & Astro Consulting")



        },



        4: {



            "en": ("Technology, Engineering & Logistics", "Software/IT, AI & Automation, Civil/Structural Engineering, Supply Chain, Manufacturing"),



            "hi": ("तकनीक, इंजीनियरिंग एवं लॉजिस्टिक्स", "सॉफ्टवेयर/IT, AI, सिविल/मैकेनिकल इंजीनियरिंग, सप्लाई चेन, विनिर्माण"),



            "gu": ("ટેકનોલોજી, એન્જિનિયરિંગ અને લોજિસ્ટિક્સ", "સોફ્ટવેર/IT, AI, સિવિલ/મિકેનિકલ એન્જિનિયરિંગ, સપ્લાય ચેઇન, ઉત્પાદન"),

            "kn": ("Technology, Engineering & Logistics", "Software/IT, AI & Automation, Civil/Structural Engineering, Supply Chain, Manufacturing"),
            "mr": ("Technology, Engineering & Logistics", "Software/IT, AI & Automation, Civil/Structural Engineering, Supply Chain, Manufacturing")



        },



        5: {



            "en": ("Trading, E-Commerce, Marketing & FinTech", "Import-Export, Wholesale/Retail Trading, Digital Marketing, E-Commerce, Stock/Broking"),



            "hi": ("व्यापार, ई-कॉमर्स, मार्केटिंग एवं फिनटेक", "आयात-निर्यात, थोक/खुदरा व्यापार, डिजिटल मार्केटिंग, ई-कॉमर्स, शेयर/ब्रोकिंग"),



            "gu": ("વ્યાપાર, ઈ-કોમર્સ, માર્કેટિંગ અને ફિનટેક", "આયાત-નિકાસ, હોલસેલ/રિટેલ વ્યાપાર, ડિજિટલ માર્કેટિંગ, ઈ-કોમર્સ, શેર/બ્રોકિંગ"),

            "kn": ("Trading, E-Commerce, Marketing & FinTech", "Import-Export, Wholesale/Retail Trading, Digital Marketing, E-Commerce, Stock/Broking"),
            "mr": ("Trading, E-Commerce, Marketing & FinTech", "Import-Export, Wholesale/Retail Trading, Digital Marketing, E-Commerce, Stock/Broking")



        },



        6: {



            "en": ("Luxury, Fashion, Real Estate Interiors & FMCG", "Jewellery/Apparel, Interior Design, Boutiques, Fine Dining, Cosmetics & Lifestyle Brands"),



            "hi": ("लक्जरी, फैशन, इंटीरियर एवं लाइफस्टाइल", "ज्वैलरी/फैशन, इंटीरियर डिजाइन, बुटीक, रेस्टोरेंट, कॉस्मेटिक्स एवं लाइफस्टाइल ब्रांड"),



            "gu": ("લક્ઝરી, ફેશન, ઇન્ટિરિયર અને લાઇફસ્ટાઇલ", "જ્વેલરી/ફેશન, ઇન્ટિરિયર ડિઝાઇન, બુટિક, રેસ્ટોરન્ટ, કોસ્મેટિક્સ અને લાઇફસ્ટાઇલ બ્રાન્ડ"),

            "kn": ("Luxury, Fashion, Real Estate Interiors & FMCG", "Jewellery/Apparel, Interior Design, Boutiques, Fine Dining, Cosmetics & Lifestyle Brands"),
            "mr": ("Luxury, Fashion, Real Estate Interiors & FMCG", "Jewellery/Apparel, Interior Design, Boutiques, Fine Dining, Cosmetics & Lifestyle Brands")



        },



        7: {



            "en": ("Research, Data Science, Niche Consulting & Healing", "AI/ML R&D, Cybersecurity, Deep Analytics, Holistic Healing, Spiritual Retreats"),



            "hi": ("शोध, डेटा एनालिटिक्स एवं विशिष्ट परामर्श", "AI/ML शोध, साइबर सुरक्षा, डेटा विश्लेषण, हीलिंग, आध्यात्मिक केंद्र"),



            "gu": ("સંશોધન, ડેટા એનાલિટિક્સ અને વિશિષ્ટ સલાહ", "AI/ML સંશોધન, સાયબર સુરક્ષા, ડેટા વિશ્લેષણ, હીલિંગ, આધ્યાत्मिक કેન્દ્ર"),

            "kn": ("Research, Data Science, Niche Consulting & Healing", "AI/ML R&D, Cybersecurity, Deep Analytics, Holistic Healing, Spiritual Retreats"),
            "mr": ("Research, Data Science, Niche Consulting & Healing", "AI/ML R&D, Cybersecurity, Deep Analytics, Holistic Healing, Spiritual Retreats")



        },



        8: {



            "en": ("Real Estate, Infrastructure, Finance & Heavy Industry", "Property Development, Banking/NBFC, CA/Tax Firm, Construction, Metals & Energy"),



            "hi": ("रियल एस्टेट, इन्फ्रास्ट्रक्चर, वित्त एवं उद्योग", "प्रॉपर्टी डेवलपमेंट, बैंकिंग/फाइनेंस, CA/टैक्स फर्म, निर्माण, मेटल एवं ऊर्जा"),



            "gu": ("રિયલ એસ્ટેટ, ઇન્ફ્રાસ્ટ્રક્ચર, ફાઇનાન્સ અને ઉદ્યોગ", "પ્રોપર્ટી ડેવલપમેન્ટ, બેંકિંગ/ફાઇનાન્સ, CA/ટેક્સ ફર્મ, બાંધકામ, મેટલ અને ઊર્જા"),

            "kn": ("Real Estate, Infrastructure, Finance & Heavy Industry", "Property Development, Banking/NBFC, CA/Tax Firm, Construction, Metals & Energy"),
            "mr": ("Real Estate, Infrastructure, Finance & Heavy Industry", "Property Development, Banking/NBFC, CA/Tax Firm, Construction, Metals & Energy")



        },



        9: {



            "en": ("Defence, Medical/Pharma, Sports & Land", "Healthcare/Clinics, Pharma, Gym/Sports, Security Services, Agricultural/Land Ventures"),



            "hi": ("चिकित्सा, फार्मा, खेल एवं भूमि संबंधित व्यवसाय", "हेल्थकेयर/क्लिनिक, फार्मा, फिटनेस/स्पोर्ट्स, सुरक्षा सेवा, भूमि/कृषि उद्यम"),



            "gu": ("તબીબી, ફાર્મા, રમતગમત અને જમીન સંબંધિત વ્યવસાય", "હેલ્થકેર/ક્લિનિક, ફાર્મા, ફિટનેસ/સ્પોર્ટ્સ, સુરક્ષા સેવા, જમીન/ખેતી સાહસ"),

            "kn": ("Defence, Medical/Pharma, Sports & Land", "Healthcare/Clinics, Pharma, Gym/Sports, Security Services, Agricultural/Land Ventures"),
            "mr": ("Defence, Medical/Pharma, Sports & Land", "Healthcare/Clinics, Pharma, Gym/Sports, Security Services, Agricultural/Land Ventures")



        },



    }







    partner_profiles = []



    collective_pos_counts = {n: 0 for n in range(1, 10)}



    collective_raw_counts = {n: 0 for n in range(1, 10)}







    for p in clean_partners:



        prof = compile_full_numerology_profile(p["name"], p["dob"], gender="Male", lang=lang)



        bn = prof["core_numbers"]["bn"]



        dn = prof["core_numbers"]["dn"]



        pos_nums = sorted({v["number"] for v in prof["natal_vibrations"] if v["type"] == "+"})



        neg_nums = sorted({v["number"] for v in prof["natal_vibrations"] if v["type"] == "-"})



        for n in pos_nums:



            collective_pos_counts[n] += 1



        for n, cnt in prof["natal_grid"]["counts"].items():



            collective_raw_counts[int(n)] += cnt







        fwd_grids = calculate_nine_year_grids_and_outlook(



            prof["natal_grid"]["counts"], bn, dn, prof["dasha"]["lifetime_ad"], lang, forward_only=True



        )



        # Score partner's business strength (Grid + Yogas + Active Dasha + Next 3 yrs)



        biz_nums_hit = sum(1 for n in (1, 3, 5, 6, 8) if n in pos_nums)



        ausp_yogas = [y for y in prof["yogas"] if y.get("category") == "auspicious"]



        next3 = fwd_grids[:3]



        up_yrs = sum(1 for g in next3 if g["money"][0] == "up")



        fric_yrs = sum(1 for g in next3 if g["disputes"][0] == "friction")







        strength_score = min(100, 35 + biz_nums_hit * 8 + min(3, len(ausp_yogas)) * 7 + up_yrs * 6 - fric_yrs * 5)



        strength_score = max(30, strength_score)







        act_md = prof["dasha"]["active_md"]



        act_ad = prof["dasha"]["active_ad"]



        partner_profiles.append({



            "name": p["name"],



            "dob": prof["client"]["dob"].replace("/", "-"),



            "bn": bn,



            "dn": dn,



            "bn_planet": prof["core_numbers"]["bn_planet"],



            "dn_planet": prof["core_numbers"]["dn_planet"],



            "grid": prof["natal_grid"],



            "pos_nums": pos_nums,



            "neg_nums": neg_nums,



            "yogas": prof["yogas"],



            "auspicious_yogas_count": len(ausp_yogas),



            "active_md": act_md.get("number"),



            "active_ad": act_ad.get("ad_number"),



            "active_md_range": f"{act_md.get('start_str', '').replace('/', '-')} – {act_md.get('end_str', '').replace('/', '-')}",



            "active_ad_range": f"{act_ad.get('start_str', '').replace('/', '-')} – {act_ad.get('end_str', '').replace('/', '-')}",



            "role": ROLE_BY_BN.get(bn, ROLE_BY_BN[1])[lang],



            "strength_score": strength_score,



            "up_money_years_next3": up_yrs,



            "forward_grids": fwd_grids[:5],



            "full_profile": prof,



        })







    # Identify Strongest Anchor Partner



    sorted_by_strength = sorted(partner_profiles, key=lambda x: (x["strength_score"], x["auspicious_yogas_count"], x["up_money_years_next3"]), reverse=True)



    strongest = sorted_by_strength[0]



    strongest_reason = {



        "en": f"{strongest['name']} holds the strongest business chart ({strongest['strength_score']}/100) with Basic {strongest['bn']}, Destiny {strongest['dn']}, {strongest['auspicious_yogas_count']} auspicious Yoga(s), and {strongest['up_money_years_next3']}/3 upcoming high-growth financial years (Active MD {strongest['active_md']} / AD {strongest['active_ad']}). Recommended as Managing Partner / Primary Signing Authority & Firm Registration Anchor.",



        "hi": f"{strongest['name']} का व्यापारिक चार्ट सबसे मजबूत ({strongest['strength_score']}/100) है — मूलांक {strongest['bn']}, भाग्यांक {strongest['dn']}, {strongest['auspicious_yogas_count']} शुभ योग और आगामी 3 में से {strongest['up_money_years_next3']} उत्तम धन वर्ष (सक्रिय MD {strongest['active_md']} / AD {strongest['active_ad']})। इन्हें मुख्य प्रबंध साझेदार (Managing Partner) और फर्म पंजीकरण/हस्ताक्षर प्रमुख बनाना सर्वाधिक लाभदायक रहेगा।",



        "gu": f"{strongest['name']} નો વ્યાપારિક ચાર્ટ સૌથી મજબૂત ({strongest['strength_score']}/100) છે — મૂળાંક {strongest['bn']}, ભાગ્યાંક {strongest['dn']}, {strongest['auspicious_yogas_count']} શુભ યોગ અને આગામી 3 માંથી {strongest['up_money_years_next3']} ઉત્તમ ધન વર્ષ (સક્રિય MD {strongest['active_md']} / AD {strongest['active_ad']}). તેમને મુખ્ય મેનેજિંગ પાર્ટનર અને ફર્મ રજીસ્ટ્રેશન/સહીના મુખ્ય અધિકારી રાખવા શ્રેષ્ઠ રહેશે.",

        "kn": f"{strongest['name']} ಮೂಲಭೂತ {strongest['bn']} , ಡೆಸ್ಟಿನಿ {strongest['dn']} , {strongest['auspicious_yogas_count']} ಮಂಗಳಕರ ಯೋಗ(ಗಳು), ಮತ್ತು {strongest['up_money_years_next3']} /3 ಮುಂಬರುವ ಉನ್ನತ-ಬೆಳವಣಿಗೆಯ ಹಣಕಾಸು ವರ್ಷಗಳಲ್ಲಿ (ಸಕ್ರಿಯ MD {strongest['active_md']} / ADEXPR6X) ಪ್ರಬಲ ವ್ಯಾಪಾರ ಚಾರ್ಟ್ ( {strongest['strength_score']} /100) ಹೊಂದಿದೆ. ವ್ಯವಸ್ಥಾಪಕ ಪಾಲುದಾರ / ಪ್ರಾಥಮಿಕ ಸಹಿ ಪ್ರಾಧಿಕಾರ ಮತ್ತು ಸಂಸ್ಥೆಯ ನೋಂದಣಿ ಆಂಕರ್ ಆಗಿ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.",
        "mr": f"{strongest['name']} कडे बेसिक {strongest['bn']} , डेस्टिनी {strongest['dn']} , {strongest['auspicious_yogas_count']} शुभ योग आणि {strongest['up_money_years_next3']} /3 आगामी उच्च-वाढीची आर्थिक वर्षे (सक्रिय MD {strongest['active_md']} / AD {strongest['active_ad']} ) सह सर्वात मजबूत व्यवसाय चार्ट ( {strongest['strength_score']} /100) आहे. व्यवस्थापकीय भागीदार / प्राथमिक स्वाक्षरी प्राधिकरण आणि फर्म नोंदणी अँकर म्हणून शिफारस केली आहे."



    }[lang]







    # Pairwise Compatibility Matrix (when 2+ partners)



    pairwise_matrix = []



    if len(partner_profiles) >= 2:



        for i in range(len(partner_profiles)):



            for j in range(i + 1, len(partner_profiles)):



                p1, p2 = partner_profiles[i], partner_profiles[j]



                # Bhagyank alignment (50% weight) + Moolank harmony (30%) + Complementary grid coverage (20%)



                en_dn1 = [int(x.strip()) for x in PLANET_INFO[p1["dn"]]["en"]["enemy_nums"].split(",") if x.strip().isdigit()]



                fr_dn1 = [int(x.strip()) for x in PLANET_INFO[p1["dn"]]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



                dn_pts = 50 if (p2["dn"] in fr_dn1 or p1["dn"] == p2["dn"]) else (15 if p2["dn"] in en_dn1 else 35)







                en_bn1 = [int(x.strip()) for x in PLANET_INFO[p1["bn"]]["en"]["enemy_nums"].split(",") if x.strip().isdigit()]



                fr_bn1 = [int(x.strip()) for x in PLANET_INFO[p1["bn"]]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



                bn_pts = 30 if (p2["bn"] in fr_bn1 or p1["bn"] == p2["bn"]) else (10 if p2["bn"] in en_bn1 else 22)







                comp_set = set(p1["pos_nums"]) ^ set(p2["pos_nums"])



                comp_pts = min(20, len(comp_set) * 5)



                pair_score = dn_pts + bn_pts + comp_pts



                pair_status = "strong" if pair_score >= 75 else ("moderate" if pair_score >= 55 else "friction")



                pair_note = {



                    "en": f"Destiny {p1['dn']} & {p2['dn']} alignment ({dn_pts}/50), Basic {p1['bn']} & {p2['bn']} rhythm ({bn_pts}/30), Complementary grid boost ({comp_pts}/20).",



                    "hi": f"भाग्यांक {p1['dn']} व {p2['dn']} तालमेल ({dn_pts}/50), मूलांक {p1['bn']} व {p2['bn']} सामंजस्य ({bn_pts}/30), पूरक ग्रिड सहयोग ({comp_pts}/20)।",



                    "gu": f"ભાગ્યાંક {p1['dn']} અને {p2['dn']} તાલમેલ ({dn_pts}/50), મૂળાંક {p1['bn']} અને {p2['bn']} સુમેળ ({bn_pts}/30), પૂરક ગ્રીડ સહયોગ ({comp_pts}/20).",

                    "kn": f"ಡೆಸ್ಟಿನಿ {p1['dn']} & {p2['dn']} ಜೋಡಣೆ ( {dn_pts} /50), ಬೇಸಿಕ್ {p1['bn']} & {p2['bn']} ರಿದಮ್ ( {bn_pts} /30), ಕಾಂಪ್ಲಿಮೆಂಟರಿ ಗ್ರಿಡ್ ಬೂಸ್ಟ್ ( {comp_pts} /20).",
                    "mr": f"डेस्टिनी {p1['dn']} आणि {p2['dn']} संरेखन ( {dn_pts} /50), मूलभूत {p1['bn']} आणि {p2['bn']} ताल ( {bn_pts} /30), पूरक ग्रिड बूस्ट ( {comp_pts} /20)."



                }[lang]



                pairwise_matrix.append({



                    "partner_a": p1["name"],



                    "partner_b": p2["name"],



                    "score": pair_score,



                    "status": pair_status,



                    "note": pair_note,



                })







    # Collective Team Strengths & Missing Business Blind Spots



    team_covered = sorted([n for n, cnt in collective_pos_counts.items() if cnt > 0])



    team_missing = sorted([n for n, cnt in collective_pos_counts.items() if cnt == 0])



    key_biz_missing = [n for n in (1, 3, 5, 6, 8) if n in team_missing]







    # Overall Partnership Synergy Score



    avg_strength = sum(p["strength_score"] for p in partner_profiles) / len(partner_profiles)



    avg_pair = (sum(x["score"] for x in pairwise_matrix) / len(pairwise_matrix)) if pairwise_matrix else avg_strength



    coverage_bonus = len(team_covered) * 2.5



    overall_score = int(round(min(98, max(35, avg_pair * 0.55 + avg_strength * 0.35 + coverage_bonus * 0.4))))







    if overall_score >= 75:



        verdict = {"en": "High-Synergy Power Partnership", "hi": "अत्यंत शुभ एवं शक्तिशाली साझेदारी", "gu": "અત્યંત શુભ અને શક્તિશાળી ભાગીદારી", "kn": 'ಹೈ-ಸಿನರ್ಜಿ ಪವರ್ ಪಾಲುದಾರಿಕೆ', "mr": 'उच्च-सिनर्जी पॉवर भागीदारी'}[lang]



        verdict_level = "good"



    elif overall_score >= 55:



        verdict = {"en": "Workable Partnership with Clear Role Split", "hi": "स्पष्ट कार्य विभाजन के साथ अनुकूल साझेदारी", "gu": "સ્પષ્ટ કાર્ય વિભાજન સાથે અનુકૂળ ભાગીદારી", "kn": 'ಸ್ಪಷ್ಟ ಪಾತ್ರ ವಿಭಜನೆಯೊಂದಿಗೆ ಕಾರ್ಯಸಾಧ್ಯ ಪಾಲುದಾರಿಕೆ', "mr": 'स्पष्ट भूमिका विभाजनासह कार्यक्षम भागीदारी'}[lang]



        verdict_level = "moderate"



    else:



        verdict = {"en": "High-Friction Partnership — Needs Remedies & Structure", "hi": "चुनौतीपूर्ण साझेदारी — उपाय एवं अनुबंध आवश्यक", "gu": "પડકારજનક ભાગીદારી — ઉપાયો અને સ્પષ્ટ કરાર જરૂરી", "kn": 'ಹೆಚ್ಚಿನ ಘರ್ಷಣೆ ಪಾಲುದಾರಿಕೆ - ಪರಿಹಾರಗಳು ಮತ್ತು ರಚನೆಯ ಅಗತ್ಯವಿದೆ', "mr": 'उच्च-घर्षण भागीदारी - उपाय आणि संरचना आवश्यक आहे'}[lang]



        verdict_level = "low"







    # Common Recommended Businesses Together (prioritize team's strongest positive numbers + Anchor's BN/DN)



    ranked_biz_nums = sorted(



        range(1, 10),



        key=lambda n: (collective_pos_counts[n] * 3 + (2 if n in (strongest["bn"], strongest["dn"]) else 0) + (1 if n in (5, 6, 3, 8, 1) else 0)),



        reverse=True,



    )



    recommended_businesses = []



    for n in ranked_biz_nums[:4]:



        title, sectors = BUSINESS_SECTORS_BY_NUM[n][lang]



        supporters = [p["name"] for p in partner_profiles if (n in p["pos_nums"] or p["bn"] == n or p["dn"] == n)]



        recommended_businesses.append({



            "number": n,



            "planet": PLANET_INFO[n][lang]["planet"],



            "title": title,



            "sectors": sectors,



            "supporters": supporters or [strongest["name"]],



        })







    # Best Business Name Numbers (friendly to Anchor + majority of partners)



    anchor_friendly = [int(x.strip()) for x in PLANET_INFO[strongest["bn"]]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



    best_biz_namank = [n for n in (5, 6, 3, 1, 9) if n in anchor_friendly or n == strongest["bn"]][:3]



    if not best_biz_namank:



        best_biz_namank = [5, 6, 3]







    biz_name_eval = None



    if (business_name or "").strip():



        chaldean_map = {"A":1,"I":1,"J":1,"Q":1,"Y":1,"B":2,"K":2,"R":2,"C":3,"G":3,"L":3,"S":3,"D":4,"M":4,"T":4,"E":5,"H":5,"N":5,"X":5,"U":6,"V":6,"W":6,"O":7,"Z":7,"F":8,"P":8}



        tot = sum(chaldean_map.get(ch, 0) for ch in business_name.upper() if ch.isalpha())



        red = tot



        while red > 9:



            red = sum(int(d) for d in str(red))



        biz_name_eval = {



            "name": business_name.strip(),



            "compound": tot,



            "namank": red,



            "is_auspicious": red in best_biz_namank or red in (1, 3, 5, 6),



        }







    # 5-Year Joint Forward Business Outlook (from Anchor partner's 5-year window + all partners' MD/AD)



    joint_5yr = []



    for idx in range(min(5, len(strongest["forward_grids"]))):



        yr = strongest["forward_grids"][idx]["year"]



        row_partners = []



        up_cnt = 0



        fric_cnt = 0



        for p in partner_profiles:



            fg = p["forward_grids"][idx] if idx < len(p["forward_grids"]) else None



            if fg:



                if fg["money"][0] == "up":



                    up_cnt += 1



                if fg["disputes"][0] == "friction":



                    fric_cnt += 1



                row_partners.append({



                    "name": p["name"],



                    "md": fg["md"],



                    "ad": fg["ad"],



                    "money": fg["money"][1],



                    "disputes": fg["disputes"][1],



                })



        joint_5yr.append({



            "year": yr,



            "is_active": strongest["forward_grids"][idx].get("is_active", False),



            "partners": row_partners,



            "up_count": up_cnt,



            "friction_count": fric_cnt,



        })







    return {



        "lang": lang,



        "consultant": partner_profiles[0]["full_profile"]["consultant"],



        "partner_count": len(partner_profiles),



        "partners": partner_profiles,



        "strongest_partner": {



            "name": strongest["name"],



            "score": strongest["strength_score"],



            "bn": strongest["bn"],



            "dn": strongest["dn"],



            "role": strongest["role"],



            "reason": strongest_reason,



        },



        "overall_score": overall_score,



        "verdict": verdict,



        "verdict_level": verdict_level,



        "pairwise_matrix": pairwise_matrix,



        "team_covered": team_covered,



        "team_missing": team_missing,



        "key_biz_missing": key_biz_missing,



        "recommended_businesses": recommended_businesses,



        "best_biz_namank": best_biz_namank,



        "business_name_eval": biz_name_eval,



        "joint_5yr": joint_5yr,



        "generated_on": date.today().strftime("%d %B %Y"),



    }











def generate_baby_names(



    dob_str: str,



    surname: str = "",



    gender: str = "Male",



    preferred_alpha: str = "",



) -> Dict[str, Any]:



    """



    Generates gender-matched Baby Name suggestions aligned with the baby's Basic Number,



    Destiny Number, and friendly Chaldean Namank targets.



    """



    from vedic_translations import PLANET_INFO







    profile = compile_full_numerology_profile("Baby", dob_str, gender=gender)



    bn = profile["core_numbers"]["bn"]



    dn = profile["core_numbers"]["dn"]







    bn_friends = [int(x.strip()) for x in PLANET_INFO[bn]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



    dn_friends = [int(x.strip()) for x in PLANET_INFO[dn]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



    both_friends = [n for n in (5, 6, 3, 1, 9, 2) if n in bn_friends and n in dn_friends]



    best_targets = both_friends or [n for n in (5, 6, 3, 1) if n in bn_friends or n == bn] or [5, 6, 3]







    chaldean_map = {



        "A": 1, "I": 1, "J": 1, "Q": 1, "Y": 1,



        "B": 2, "K": 2, "R": 2,



        "C": 3, "G": 3, "L": 3, "S": 3,



        "D": 4, "M": 4, "T": 4,



        "E": 5, "H": 5, "N": 5, "X": 5,



        "U": 6, "V": 6, "W": 6,



        "O": 7, "Z": 7,



        "F": 8, "P": 8,



    }



    target_g = "F" if str(gender).strip().lower().startswith("f") or "girl" in str(gender).lower() else "M"



    surname_clean = (surname or "").strip()







    alpha_raw = (preferred_alpha or "").strip().upper()



    alpha_letters = [c for c in alpha_raw if c.isalpha()]



    search_letters = alpha_letters[:4] if alpha_letters else list(CURATED_NAMES_BY_ALPHA.keys())







    suggestions = []



    seen = set()



    for al in search_letters:



        for nm, nm_g in CURATED_NAMES_BY_ALPHA.get(al, []):



            if nm_g != target_g:



                continue



            full_nm = f"{nm} {surname_clean}".strip() if surname_clean else nm



            if full_nm.lower() in seen:



                continue



            seen.add(full_nm.lower())



            tot = sum(chaldean_map.get(c, 0) for c in full_nm.upper() if c.isalpha())



            namank = tot



            while namank > 9:



                namank = sum(int(d) for d in str(namank))



            if namank in best_targets:



                suggestions.append({



                    "first_name": nm,



                    "full_name": full_nm,



                    "starts_with": al,



                    "compound": tot,



                    "namank": namank,



                    "planet": PLANET_INFO[namank]["en"]["planet"].split("(")[0].strip(),



                    "is_best": namank == best_targets[0],



                })







    suggestions.sort(key=lambda x: (0 if x["is_best"] else 1, best_targets.index(x["namank"]), x["full_name"]))



    return {



        "dob": profile["client"]["dob"].replace("/", "-"),



        "gender": "Girl (Female)" if target_g == "F" else "Boy (Male)",



        "surname": surname_clean,



        "bn": bn,



        "dn": dn,



        "bn_planet": profile["core_numbers"]["bn_planet"],



        "dn_planet": profile["core_numbers"]["dn_planet"],



        "best_targets": best_targets,



        "alphabet_filter": ", ".join(alpha_letters[:4]) if alpha_letters else "All Auspicious Letters",



        "suggestions": suggestions[:24],



    }











def analyze_house_and_vehicle(



    dob_str: str,



    house_number: str = "",



    vehicle_number: str = "",



    property_type: str = "Home / Flat",



    lang: str = "en",



) -> Dict[str, Any]:



    """



    Analyzes House/Flat/Shop Number and Vehicle Registration Number against the owner's



    DOB (Basic Number, Destiny Number, and Friendly/Enemy Matrix).



    """



    from vedic_translations import PLANET_INFO







    lang = lang if lang in ("en", "hi", "gu", "kn", "mr") else "en"



    profile = compile_full_numerology_profile("Owner", dob_str, lang=lang)



    bn = profile["core_numbers"]["bn"]



    dn = profile["core_numbers"]["dn"]







    bn_friends = [int(x.strip()) for x in PLANET_INFO[bn]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



    bn_enemies = [int(x.strip()) for x in PLANET_INFO[bn]["en"]["enemy_nums"].split(",") if x.strip().isdigit()]



    dn_friends = [int(x.strip()) for x in PLANET_INFO[dn]["en"]["friendly_nums"].split(",") if x.strip().isdigit()]



    dn_enemies = [int(x.strip()) for x in PLANET_INFO[dn]["en"]["enemy_nums"].split(",") if x.strip().isdigit()]



    best_nums = sorted({n for n in (1, 3, 5, 6, 9) if (n in bn_friends or n == bn) and n not in bn_enemies and n not in dn_enemies}) or [5, 6, 3]







    chaldean_map = {



        "A": 1, "I": 1, "J": 1, "Q": 1, "Y": 1,



        "B": 2, "K": 2, "R": 2,



        "C": 3, "G": 3, "L": 3, "S": 3,



        "D": 4, "M": 4, "T": 4,



        "E": 5, "H": 5, "N": 5, "X": 5,



        "U": 6, "V": 6, "W": 6,



        "O": 7, "Z": 7,



        "F": 8, "P": 8,



    }







    HOUSE_MEANINGS = {



        1: {"en": "Leadership, independence & fresh starts — ideal for founders & executives.", "hi": "नेतृत्व, स्वतंत्रता और नई शुरुआत — उद्यमियों के लिए उत्तम।", "gu": "નેતૃત્વ, સ્વતંત્રતા અને નવી શરૂઆત — ઉદ્યોગસાહસિકો માટે ઉત્તમ.", "kn": 'ನಾಯಕತ್ವ, ಸ್ವಾತಂತ್ರ್ಯ ಮತ್ತು ಹೊಸ ಆರಂಭಗಳು - ಸಂಸ್ಥಾಪಕರು ಮತ್ತು ಕಾರ್ಯನಿರ್ವಾಹಕರಿಗೆ ಸೂಕ್ತವಾಗಿದೆ.', "mr": 'नेतृत्व, स्वातंत्र्य आणि नवीन सुरुवात — संस्थापक आणि अधिकारी यांच्यासाठी आदर्श.'},



        2: {"en": "Peace, family bonding & emotional warmth — soothing domestic vibe.", "hi": "शांति, पारिवारिक स्नेह और भावनात्मक सुकून।", "gu": "શાંતિ, પારિવારિક સ્નેહ અને ભાવનાત્મક સુમેળ.", "kn": 'ಶಾಂತಿ, ಕೌಟುಂಬಿಕ ಬಾಂಧವ್ಯ ಮತ್ತು ಭಾವನಾತ್ಮಕ ಉಷ್ಣತೆ - ಹಿತವಾದ ದೇಶೀಯ ವೈಬ್.', "mr": 'शांतता, कौटुंबिक बंधन आणि भावनिक उबदारपणा — सुखदायक घरगुती वातावरण.'},



        3: {"en": "Expansion, wisdom, education & prosperity — blessed by Jupiter.", "hi": "विस्तार, ज्ञान, शिक्षा और समृद्धि — गुरु की कृपा।", "gu": "વિસ્તાર, જ્ઞાન, શિક્ષણ અને સમૃદ્ધિ — ગુરુની કૃપા.", "kn": 'ವಿಸ್ತರಣೆ, ಬುದ್ಧಿವಂತಿಕೆ, ಶಿಕ್ಷಣ ಮತ್ತು ಸಮೃದ್ಧಿ - ಗುರುವಿನ ಆಶೀರ್ವಾದ.', "mr": 'विस्तार, शहाणपण, शिक्षण आणि समृद्धी - बृहस्पति द्वारे आशीर्वादित.'},



        4: {"en": "Disciplined work & sudden shifts — keep corners clutter-free & organized.", "hi": "मेहनत और अचानक बदलाव — वास्तु और व्यवस्था साफ रखें।", "gu": "મહેનત અને અચાનક ફેરફાર — વાસ્તુ અને વ્યવસ્થા સ્વચ્છ રાખવી.", "kn": 'ಶಿಸ್ತಿನ ಕೆಲಸ ಮತ್ತು ಹಠಾತ್ ಪಾಳಿಗಳು - ಮೂಲೆಗಳನ್ನು ಗೊಂದಲ-ಮುಕ್ತ ಮತ್ತು ಸಂಘಟಿತವಾಗಿರಿಸಿಕೊಳ್ಳಿ.', "mr": 'शिस्तबद्ध काम आणि अचानक बदल — कोपरे गोंधळमुक्त आणि व्यवस्थित ठेवा.'},



        5: {"en": "Vibrant cash flow, networking & youthfulness — top number for shops & offices.", "hi": "धन प्रवाह, नेटवर्किंग और व्यापार — दुकान/ऑफिस के लिए सर्वश्रेष्ठ।", "gu": "ધન પ્રવાહ, નેટવર્કિંગ અને વ્યાપાર — દુકાન/ઓફિસ માટે શ્રેષ્ઠ.", "kn": 'ರೋಮಾಂಚಕ ನಗದು ಹರಿವು, ನೆಟ್\u200cವರ್ಕಿಂಗ್ ಮತ್ತು ತಾರುಣ್ಯ - ಅಂಗಡಿಗಳು ಮತ್ತು ಕಚೇರಿಗಳಿಗೆ ಉನ್ನತ ಸಂಖ್ಯೆ.', "mr": 'दोलायमान रोख प्रवाह, नेटवर्किंग आणि तरुणपणा — दुकाने आणि कार्यालयांसाठी शीर्ष क्रमांक.'},



        6: {"en": "Luxury, harmony, beauty & comfort — supreme number for family homes.", "hi": "सुख-सुविधा, सौंदर्य और पारिवारिक सामंजस्य — घर के लिए सर्वोत्तम।", "gu": "સુખ-સુવિધા, સૌંદર્ય અને પારિવારિક સુમેળ — ઘર માટે સર્વોત્તમ.", "kn": 'ಐಷಾರಾಮಿ, ಸಾಮರಸ್ಯ, ಸೌಂದರ್ಯ ಮತ್ತು ಸೌಕರ್ಯ - ಕುಟುಂಬದ ಮನೆಗಳಿಗೆ ಅತ್ಯುನ್ನತ ಸಂಖ್ಯೆ.', "mr": 'लक्झरी, सुसंवाद, सौंदर्य आणि आराम - कौटुंबिक घरांसाठी सर्वोच्च संख्या.'},



        7: {"en": "Spiritual peace, research & introspection — quiet sanctuary energy.", "hi": "आध्यात्मिक शांति, शोध और एकांत चिंतन के लिए उत्तम।", "gu": "આધ્યાત્મિક શાંતિ, સંશોધન અને એકાંત ચિંતન માટે ઉત્તમ.", "kn": 'ಆಧ್ಯಾತ್ಮಿಕ ಶಾಂತಿ, ಸಂಶೋಧನೆ ಮತ್ತು ಆತ್ಮಾವಲೋಕನ - ಶಾಂತ ಅಭಯಾರಣ್ಯ ಶಕ್ತಿ.', "mr": 'आध्यात्मिक शांती, संशोधन आणि आत्मनिरीक्षण - शांत अभयारण्य ऊर्जा.'},



        8: {"en": "Wealth building & authority — requires patience, cleanliness & Saturn discipline.", "hi": "संपत्ति निर्माण और अधिकार — धैर्य और अनुशासन आवश्यक।", "gu": "સંપત્તિ નિર્માણ અને સત્તા — ધીરજ અને શિસ્ત જરૂરી.", "kn": 'ಸಂಪತ್ತು ನಿರ್ಮಾಣ ಮತ್ತು ಅಧಿಕಾರ — ತಾಳ್ಮೆ, ಶುಚಿತ್ವ ಮತ್ತು ಶನಿಯ ಶಿಸ್ತು ಅಗತ್ಯ.', "mr": 'संपत्ती निर्माण आणि अधिकार - संयम, स्वच्छता आणि शनि शिस्त आवश्यक आहे.'},



        9: {"en": "High energy, courage & protection — keep calm communication at home.", "hi": "उच्च ऊर्जा, साहस और सुरक्षा — घर में शांत संवाद बनाए रखें।", "gu": "ઉચ્ચ ઊર્જા, સાહસ અને સુરક્ષા — ઘરમાં શાંત સંવાદ જાળવવો.", "kn": 'ಹೆಚ್ಚಿನ ಶಕ್ತಿ, ಧೈರ್ಯ ಮತ್ತು ರಕ್ಷಣೆ - ಮನೆಯಲ್ಲಿ ಶಾಂತ ಸಂವಹನವನ್ನು ಇರಿಸಿ.', "mr": 'उच्च ऊर्जा, धैर्य आणि संरक्षण - घरी शांत संवाद ठेवा.'},



    }







    def _eval_code(raw: str, kind: str) -> Optional[Dict[str, Any]]:



        txt = (raw or "").strip().upper()



        if not txt:



            return None



        tot = 0



        parts = []



        for ch in txt:



            if ch.isdigit():



                v = int(ch)



                tot += v



                parts.append(str(v))



            elif ch.isalpha():



                v = chaldean_map.get(ch, 0)



                tot += v



                parts.append(f"{ch}({v})")



        if tot == 0:



            return None



        root = tot



        while root > 9:



            root = sum(int(d) for d in str(root))



        breakdown = " + ".join(parts) + f" = {tot} → {root}"







        score = 65



        if root in bn_friends or root == bn:



            score += 18



        elif root in bn_enemies:



            score -= 22



        if root in dn_friends or root == dn:



            score += 15



        elif root in dn_enemies:



            score -= 18



        if root in (3, 5, 6):



            score += 5



        score = max(20, min(98, score))







        VASTU_BY_ROOT = {



            1: {



                "house": {"en": "Keep the East / North-East entrance bright and clutter-free; use warm cream/gold tones and morning sunlight.", "hi": "पूर्व / ईशान कोण को उजला और स्वच्छ रखें; हल्के सुनहरे/क्रीम रंग और सुबह की धूप का लाभ लें।", "gu": "પૂર્વ / ઈશાન ખૂણો પ્રકાશિત અને સ્વચ્છ રાખવો; આછા સોનેરી/ક્રીમ રંગ અને સવારનો તડકો ઉત્તમ.", "kn": 'ಪೂರ್ವ / ಈಶಾನ್ಯ ಪ್ರವೇಶವನ್ನು ಪ್ರಕಾಶಮಾನವಾಗಿ ಮತ್ತು ಗೊಂದಲವಿಲ್ಲದೆ ಇರಿಸಿ; ಬೆಚ್ಚಗಿನ ಕೆನೆ / ಚಿನ್ನದ ಟೋನ್ಗಳನ್ನು ಮತ್ತು ಬೆಳಿಗ್ಗೆ ಸೂರ್ಯನ ಬೆಳಕನ್ನು ಬಳಸಿ.', "mr": 'पूर्व/उत्तर-पूर्व प्रवेशद्वार उजळ आणि गोंधळमुक्त ठेवा; उबदार क्रीम/गोल्ड टोन आणि सकाळचा सूर्यप्रकाश वापरा.'},



                "vehicle": {"en": "Park facing East/North when possible; keep a small copper Sun emblem or warm yellow cloth on dashboard.", "hi": "संभव हो तो वाहन पूर्व/उत्तर दिशा में पार्क करें; डैशबोर्ड पर तांबे का सूर्य प्रतीक रखें।", "gu": "શક્ય હોય તો વાહન પૂર્વ/ઉત્તર તરફ પાર્ક કરવું; ડેશબોર્ડ પર તાંબાનું સૂર્ય ચિહ્ન રાખવું.", "kn": 'ಸಾಧ್ಯವಾದಾಗ ಪೂರ್ವ/ಉತ್ತರಕ್ಕೆ ಎದುರಾಗಿರುವ ಪಾರ್ಕ್; ಡ್ಯಾಶ್\u200cಬೋರ್ಡ್\u200cನಲ್ಲಿ ಸಣ್ಣ ತಾಮ್ರದ ಸೂರ್ಯನ ಲಾಂಛನ ಅಥವಾ ಬೆಚ್ಚಗಿನ ಹಳದಿ ಬಟ್ಟೆಯನ್ನು ಇರಿಸಿ.', "mr": 'शक्य असेल तेव्हा पूर्व/उत्तर दिशेला असलेले उद्यान; डॅशबोर्डवर लहान तांब्याचे सूर्य चिन्ह किंवा उबदार पिवळे कापड ठेवा.'},



            },



            2: {



                "house": {"en": "Keep North-West & North clean with a small indoor water bowl or white/silver decor for emotional calm.", "hi": "उत्तर-पश्चिम व उत्तर दिशा स्वच्छ रखें; मानसिक शांति हेतु सफेद/सिल्वर सजावट रखें।", "gu": "ઉત્તર-પશ્ચિમ અને ઉત્તર દિશા સ્વચ્છ રાખવી; માનસિક શાંતિ માટે સફેદ/સિલ્વર સજાવટ ઉત્તમ.", "kn": 'ಭಾವನಾತ್ಮಕ ಶಾಂತತೆಗಾಗಿ ಸಣ್ಣ ಒಳಾಂಗಣ ನೀರಿನ ಬೌಲ್ ಅಥವಾ ಬಿಳಿ/ಬೆಳ್ಳಿಯ ಅಲಂಕಾರದೊಂದಿಗೆ ವಾಯುವ್ಯ ಮತ್ತು ಉತ್ತರವನ್ನು ಸ್ವಚ್ಛವಾಗಿಡಿ.', "mr": 'भावनिक शांततेसाठी लहान घरातील पाण्याच्या भांड्याने किंवा पांढऱ्या/चांदीच्या सजावटीने उत्तर-पश्चिम आणि उत्तर स्वच्छ ठेवा.'},



                "vehicle": {"en": "Keep interiors spotless and fresh-scented; place a small Moonstone/white crystal for calm journeys.", "hi": "वाहन का इंटीरियर स्वच्छ व सुगंधित रखें; शांत यात्रा हेतु छोटा मूनस्टोन/सफेद क्रिस्टल रखें।", "gu": "વાહનનું ઇન્ટિરિયર સ્વચ્છ રાખવું; શાંત મુસાફરી માટે નાનો સફેદ ક્રિસ્ટલ રાખવો.", "kn": 'ಒಳಾಂಗಣವನ್ನು ನಿಷ್ಕಳಂಕವಾಗಿ ಮತ್ತು ತಾಜಾ ಪರಿಮಳಯುಕ್ತವಾಗಿರಿಸಿಕೊಳ್ಳಿ; ಶಾಂತ ಪ್ರಯಾಣಕ್ಕಾಗಿ ಸಣ್ಣ ಚಂದ್ರನ ಕಲ್ಲು/ಬಿಳಿ ಸ್ಫಟಿಕವನ್ನು ಇರಿಸಿ.', "mr": 'आतील भाग निष्कलंक आणि ताजे सुगंधित ठेवा; शांत प्रवासासाठी एक छोटा मूनस्टोन/पांढरा क्रिस्टल ठेवा.'},



            },



            3: {



                "house": {"en": "Strengthen North-East (Ishan) with yellow/tulsi accents and a dedicated study/prayer corner.", "hi": "ईशान कोण में पीले रंग या तुलसी/पूजा स्थान से गुरु ऊर्जा को और प्रबल करें।", "gu": "ઈશાન ખૂણામાં પીળો રંગ કે તુલસી/પૂજા સ્થાન રાખી ગુરુની ઊર્જા મજબૂત કરવી.", "kn": 'ಹಳದಿ/ತುಳಸಿ ಉಚ್ಚಾರಣೆಗಳು ಮತ್ತು ಮೀಸಲಾದ ಅಧ್ಯಯನ/ಪ್ರಾರ್ಥನೆಯ ಮೂಲೆಯೊಂದಿಗೆ ಈಶಾನ್ಯವನ್ನು (ಇಶಾನ್) ಬಲಪಡಿಸಿ.', "mr": 'पिवळे/तुळशी उच्चार आणि समर्पित अभ्यास/प्रार्थनेच्या कोपऱ्यासह उत्तर-पूर्व (इशान) मजबूत करा.'},



                "vehicle": {"en": "Keep a small yellow thread/Swastik or Citrine crystal inside for wisdom and smooth long trips.", "hi": "शुभ व सुरक्षित यात्रा हेतु वाहन में पीला स्वस्तिक या सिट्रीन क्रिस्टल रखें।", "gu": "શુભ અને સુરક્ષિત મુસાફરી માટે વાહનમાં પીળો સ્વસ્તિક કે સિટ્રીન ક્રિસ્ટલ રાખવો.", "kn": 'ಸಣ್ಣ ಹಳದಿ ದಾರ/ಸ್ವಸ್ತಿಕ್ ಅಥವಾ ಸಿಟ್ರಿನ್ ಸ್ಫಟಿಕವನ್ನು ಬುದ್ಧಿವಂತಿಕೆಗಾಗಿ ಮತ್ತು ಸುಗಮ ದೀರ್ಘ ಪ್ರಯಾಣಕ್ಕಾಗಿ ಒಳಗೆ ಇರಿಸಿ.', "mr": 'शहाणपणासाठी आणि लांबच्या प्रवासासाठी एक छोटा पिवळा धागा/स्वस्तिक किंवा सायट्रिन क्रिस्टल ठेवा.'},



            },



            4: {



                "house": {"en": "Avoid clutter in South-West; ensure proper lighting at the main door and avoid broken electronics.", "hi": "दक्षिण-पश्चिम में कबाड़ न रखें; मुख्य द्वार पर पर्याप्त रोशनी रखें और खराब इलेक्ट्रॉनिक्स हटाएं।", "gu": "દક્ષિણ-પશ્ચિમમાં ભંગાર ન રાખવો; મુખ્ય દ્વારે પૂરતો પ્રકાશ રાખવો અને બગડેલા ઇલેક્ટ્રોનિક્સ દૂર કરવા.", "kn": 'ನೈಋತ್ಯದಲ್ಲಿ ಗೊಂದಲವನ್ನು ತಪ್ಪಿಸಿ; ಮುಖ್ಯ ಬಾಗಿಲಿನಲ್ಲಿ ಸರಿಯಾದ ಬೆಳಕನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ ಮತ್ತು ಮುರಿದ ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್ ಅನ್ನು ತಪ್ಪಿಸಿ.', "mr": 'दक्षिण-पश्चिम मध्ये गोंधळ टाळा; मुख्य दरवाजावर योग्य प्रकाशाची खात्री करा आणि तुटलेली इलेक्ट्रॉनिक्स टाळा.'},



                "vehicle": {"en": "Keep tyres, brakes and wiring serviced regularly; place a grounding Hematite or Black Tourmaline stone.", "hi": "टायर व वायरिंग नियमित जांचें; स्थिरता हेतु वाहन में हेमेटाइट या ब्लैक टूमलाइन रखें।", "gu": "ટાયર અને વાયરિંગ નિયમિત તપાસવા; સ્થિરતા માટે હેમેટાઇટ કે બ્લેક ટૂર્મેલાઇન રાખવું.", "kn": 'ಟೈರ್\u200cಗಳು, ಬ್ರೇಕ್\u200cಗಳು ಮತ್ತು ವೈರಿಂಗ್ ಅನ್ನು ನಿಯಮಿತವಾಗಿ ಸರ್ವಿಸ್ ಮಾಡಿ; ಗ್ರೌಂಡಿಂಗ್ ಹೆಮಟೈಟ್ ಅಥವಾ ಕಪ್ಪು ಟೂರ್\u200cಮ್ಯಾಲಿನ್ ಕಲ್ಲು ಇರಿಸಿ.', "mr": 'टायर, ब्रेक आणि वायरिंगची नियमित सर्व्हिसिंग ठेवा; ग्राउंडिंग हेमॅटाइट किंवा ब्लॅक टूमलाइन स्टोन ठेवा.'},



            },



            5: {



                "house": {"en": "Activate North zone with green plants (Money Plant / Tulsi) to boost business, communication and cash flow.", "hi": "उत्तर दिशा में हरे पौधे (मनी प्लांट/तुलसी) रखें ताकि व्यापार और धन प्रवाह बढ़े।", "gu": "ઉત્તર દિશામાં લીલા છોડ (મની પ્લાન્ટ/તુલસી) રાખવાથી વેપાર અને ધન પ્રવાહ વધે છે.", "kn": 'ವ್ಯಾಪಾರ, ಸಂವಹನ ಮತ್ತು ಹಣದ ಹರಿವನ್ನು ಹೆಚ್ಚಿಸಲು ಹಸಿರು ಸಸ್ಯಗಳೊಂದಿಗೆ (ಮನಿ ಪ್ಲಾಂಟ್ / ತುಳಸಿ) ಉತ್ತರ ವಲಯವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ.', "mr": 'व्यवसाय, दळणवळण आणि रोख प्रवाह वाढवण्यासाठी ग्रीन प्लांट (मनी प्लांट / तुळशी) सह उत्तर क्षेत्र सक्रिय करा.'},



                "vehicle": {"en": "Keep a Green Aventurine stone in the glovebox/dashboard for profitable business travel & clarity.", "hi": "व्यापारिक यात्राओं में लाभ हेतु डैशबोर्ड में ग्रीन एवेंचुरिन क्रिस्टल रखें।", "gu": "વ્યાપારિક મુસાફરીમાં લાભ માટે ડેશબોર્ડમાં ગ્રીન એવેન્ચુરિન ક્રિસ્ટલ રાખવો.", "kn": 'ಲಾಭದಾಯಕ ವ್ಯಾಪಾರ ಪ್ರಯಾಣ ಮತ್ತು ಸ್ಪಷ್ಟತೆಗಾಗಿ ಗ್ಲೋವ್\u200cಬಾಕ್ಸ್/ಡ್ಯಾಶ್\u200cಬೋರ್ಡ್\u200cನಲ್ಲಿ ಹಸಿರು ಅವೆಂಚುರಿನ್ ಕಲ್ಲನ್ನು ಇರಿಸಿ.', "mr": 'फायदेशीर व्यावसायिक प्रवास आणि स्पष्टतेसाठी ग्लोव्हबॉक्स/डॅशबोर्डमध्ये ग्रीन ॲव्हेंच्युरिन स्टोन ठेवा.'},



            },



            6: {



                "house": {"en": "Enhance South-East & entrance with clean white/pastel accents, pleasant aroma, and soft warm lighting.", "hi": "आग्नेय कोण और मुख्य द्वार को स्वच्छ, सुगंधित और हल्के सफेद/पेस्टल रंग से सजाएं।", "gu": "અગ્નિ ખૂણો અને મુખ્ય દ્વાર સ્વચ્છ, સુગંધિત અને આછા સફેદ/પેસ્ટલ રંગથી સજાવવા.", "kn": 'ಶುಭ್ರವಾದ ಬಿಳಿ/ನೀಲಿಬಣ್ಣದ ಉಚ್ಚಾರಣೆಗಳು, ಆಹ್ಲಾದಕರ ಪರಿಮಳ ಮತ್ತು ಮೃದುವಾದ ಬೆಚ್ಚಗಿನ ಬೆಳಕಿನೊಂದಿಗೆ ಆಗ್ನೇಯ ಮತ್ತು ಪ್ರವೇಶವನ್ನು ವರ್ಧಿಸಿ.', "mr": 'स्वच्छ पांढरे/पेस्टल उच्चारण, आनंददायी सुगंध आणि मऊ उबदार प्रकाशासह दक्षिण-पूर्व आणि प्रवेशद्वार वाढवा.'},



                "vehicle": {"en": "Keep a Clear Quartz or Rose Quartz inside for luxury, comfort, and harmonious family rides.", "hi": "पारिवारिक सुख व आरामदायक यात्रा हेतु वाहन में क्लियर क्वार्ट्ज या रोज़ क्वार्ट्ज रखें।", "gu": "પારિવારિક સુખ અને આરામદાયક મુસાફરી માટે ક્લિયર ક્વાર્ટ્ઝ કે રોઝ ક્વાર્ટ્ઝ રાખવો.", "kn": 'ಐಷಾರಾಮಿ, ಸೌಕರ್ಯ ಮತ್ತು ಸಾಮರಸ್ಯದ ಕುಟುಂಬ ಸವಾರಿಗಳಿಗಾಗಿ ಒಳಗೆ ಸ್ಪಷ್ಟವಾದ ಸ್ಫಟಿಕ ಶಿಲೆ ಅಥವಾ ಗುಲಾಬಿ ಸ್ಫಟಿಕ ಶಿಲೆಯನ್ನು ಇರಿಸಿ.', "mr": 'लक्झरी, आराम आणि सामंजस्यपूर्ण कौटुंबिक राइडसाठी आत क्लिअर क्वार्ट्ज किंवा रोझ क्वार्ट्ज ठेवा.'},



            },



            7: {



                "house": {"en": "Keep a serene meditation/reading space in North-East; use soft earthy tones and avoid noisy clutter.", "hi": "ईशान कोण में शांत ध्यान/अध्ययन कक्ष रखें; हल्के प्राकृतिक रंग प्रयोग करें।", "gu": "ઈશાન ખૂણામાં શાંત ધ્યાન/વાંચન સ્થાન રાખવું; હળવા કુદરતી રંગો વાપરવા.", "kn": 'ಈಶಾನ್ಯದಲ್ಲಿ ಪ್ರಶಾಂತವಾದ ಧ್ಯಾನ/ಓದುವ ಜಾಗವನ್ನು ಇರಿಸಿ; ಮೃದುವಾದ ಮಣ್ಣಿನ ಟೋನ್ಗಳನ್ನು ಬಳಸಿ ಮತ್ತು ಗದ್ದಲದ ಅಸ್ತವ್ಯಸ್ತತೆಯನ್ನು ತಪ್ಪಿಸಿ.', "mr": 'ईशान्येला शांत ध्यान/वाचन जागा ठेवा; मऊ मातीचे टोन वापरा आणि गोंगाट करणारा गोंधळ टाळा.'},



                "vehicle": {"en": "Place a small Amethyst or Ketu-balancing brass Swastik for focus and calm highway driving.", "hi": "एकाग्रता व शांत ड्राइविंग हेतु छोटा एमेथिस्ट या पीतल का स्वस्तिक रखें।", "gu": "એકાग्रता અને શાંત ડ્રાઇવિંગ માટે નાનો એમેથિસ્ટ કે પિત્તળનો સ્વસ્તિક રાખવો.", "kn": 'ಗಮನ ಮತ್ತು ಶಾಂತ ಹೆದ್ದಾರಿ ಚಾಲನೆಗಾಗಿ ಸಣ್ಣ ಅಮೆಥಿಸ್ಟ್ ಅಥವಾ ಕೇತು-ಸಮತೋಲನ ಹಿತ್ತಾಳೆ ಸ್ವಸ್ತಿಕ್ ಅನ್ನು ಇರಿಸಿ.', "mr": 'फोकस आणि शांत हायवे ड्रायव्हिंगसाठी एक लहान ॲमेथिस्ट किंवा केतू-संतुलित ब्रास स्वस्तिक ठेवा.'},



            },



            8: {



                "house": {"en": "Keep South-West heavy & well-organized, staircases/shoes tidy, and entrance well-lit for steady wealth.", "hi": "नैऋत्य (दक्षिण-पश्चिम) को व्यवस्थित व भारी रखें, जूते-चप्पल व सीढ़ियां साफ रखें।", "gu": "નૈઋત્ય (દક્ષિણ-પશ્ચિમ) વ્યવસ્થિત અને ભારે રાખવો, બૂટ-ચંપલ તથા સીડી સ્વચ્છ રાખવી.", "kn": 'ನೈರುತ್ಯ-ಪಶ್ಚಿಮವನ್ನು ಭಾರವಾಗಿ ಮತ್ತು ಸುಸಂಘಟಿತವಾಗಿ ಇರಿಸಿ, ಮೆಟ್ಟಿಲುಗಳು/ಬೂಟುಗಳನ್ನು ಅಚ್ಚುಕಟ್ಟಾಗಿ ಇರಿಸಿ ಮತ್ತು ಸ್ಥಿರ ಸಂಪತ್ತಿಗೆ ಪ್ರವೇಶವನ್ನು ಚೆನ್ನಾಗಿ ಬೆಳಗಿಸಿ.', "mr": 'स्थिर संपत्तीसाठी दक्षिण-पश्चिम जड आणि सुव्यवस्थित, जिने/शूज नीटनेटके ठेवा आणि प्रवेशद्वार व्यवस्थित ठेवा.'},



                "vehicle": {"en": "Keep the vehicle clean inside-out and service on schedule; keep a Blue Sapphire-toned or Pyrite token.", "hi": "वाहन को हमेशा साफ रखें और समय पर सर्विस कराएं; पायराइट क्रिस्टल साथ रखें।", "gu": "વાહન હંમેશા સ્વચ્છ રાખવું અને સમયસર સર્વિસ કરાવવી; પાયરાઇટ ક્રિસ્ટલ સાથે રાખવો.", "kn": 'ವಾಹನವನ್ನು ಒಳಗೆ-ಹೊರಗೆ ಸ್ವಚ್ಛವಾಗಿಡಿ ಮತ್ತು ನಿಗದಿತ ಸಮಯಕ್ಕೆ ಸೇವೆ ಸಲ್ಲಿಸಿ; ನೀಲಿ ನೀಲಮಣಿ-ಟೋನ್ ಅಥವಾ ಪೈರೈಟ್ ಟೋಕನ್ ಅನ್ನು ಇರಿಸಿ.', "mr": 'वाहन आतून स्वच्छ ठेवा आणि वेळापत्रकानुसार सेवा द्या; ब्लू सॅफायर टोन्ड किंवा पायराइट टोकन ठेवा.'},



            },



            9: {



                "house": {"en": "Balance South/South-East energy with warm lighting, keep kitchen tidy, and avoid sharp red-on-red excess.", "hi": "दक्षिण/आग्नेय दिशा में संतुलित रोशनी और रसोई को व्यवस्थित रखें; अत्यधिक लाल रंग से बचें।", "gu": "દક્ષિણ/અગ્નિ દિશામાં સંતુલિત પ્રકાશ અને રસોડું વ્યવસ્થિત રાખવું; વધુ પડતા લાલ રંગથી બચવું.", "kn": 'ಬೆಚ್ಚಗಿನ ಬೆಳಕಿನೊಂದಿಗೆ ದಕ್ಷಿಣ/ಆಗ್ನೇಯ ಶಕ್ತಿಯನ್ನು ಸಮತೋಲನಗೊಳಿಸಿ, ಅಡುಗೆಮನೆಯನ್ನು ಅಚ್ಚುಕಟ್ಟಾಗಿ ಇರಿಸಿ ಮತ್ತು ತೀಕ್ಷ್ಣವಾದ ಕೆಂಪು-ಕೆಂಪು-ಹೆಚ್ಚುವರಿಯನ್ನು ತಪ್ಪಿಸಿ.', "mr": 'उबदार प्रकाशासह दक्षिण/दक्षिण-पूर्व ऊर्जा संतुलित करा, स्वयंपाकघर नीटनेटका ठेवा आणि लाल-लाल-लाल जादा टाळा.'},



                "vehicle": {"en": "Avoid aggressive speeding; keep a small copper Hanuman Yantra or Red Jasper for protection.", "hi": "तेज गति से बचें; सुरक्षा हेतु तांबे का छोटा हनुमान यंत्र या रेड जैस्पर रखें।", "gu": "વધુ પડતી ઝડપ ટાળવી; સુરક્ષા માટે તાંબાનું નાનું હનુમાન યંત્ર કે રેડ જેસ્પર રાખવું.", "kn": 'ಆಕ್ರಮಣಕಾರಿ ವೇಗವನ್ನು ತಪ್ಪಿಸಿ; ರಕ್ಷಣೆಗಾಗಿ ಸಣ್ಣ ತಾಮ್ರದ ಹನುಮಾನ್ ಯಂತ್ರ ಅಥವಾ ಕೆಂಪು ಜಾಸ್ಪರ್ ಅನ್ನು ಇರಿಸಿ.', "mr": 'आक्रमक वेग टाळा; संरक्षणासाठी लहान तांब्याचे हनुमान यंत्र किंवा लाल जास्पर ठेवा.'},



            },



        }



        vastu_tips = VASTU_BY_ROOT[root]["house" if kind == "house" else "vehicle"][lang]







        if score >= 70:



            status = "auspicious"



            verdict = {"en": "Good & Auspicious Match (70+)", "hi": "शुभ एवं अनुकूल मिलान (70+)", "gu": "શુભ અને અનુકૂળ મેચ (70+)", "kn": 'ಉತ್ತಮ ಮತ್ತು ಮಂಗಳಕರ ಹೊಂದಾಣಿಕೆ (70+)', "mr": 'चांगला आणि शुभ जुळणी (७०+)'}[lang]



            vedic_remedies = (



                {"en": f"Already aligned! For even stronger prosperity, place a clean brass nameplate, light a ghee/camphor lamp on Thursdays/Fridays, and energize the home with {best_nums[0]} or {best_nums[-1]} accents.",



                 "hi": f"यह नंबर पहले से शुभ है! और अधिक समृद्धि हेतु पीतल का नेमप्लेट लगाएं, गुरुवार/शुक्रवार को घी/कपूर का दीपक जलाएं और {best_nums[0]} या {best_nums[-1]} ऊर्जा बढ़ाएं।",



                 "gu": f"આ નંબર પહેલેથી જ શુભ છે! વધુ સમૃદ્ધિ માટે પિત્તળની નેમપ્લેટ લગાવવી, ગુરુવાર/શુક્રવારે ઘી/કપૂરનો દીવો કરવો અને {best_nums[0]} કે {best_nums[-1]} ઊર્જા વધારવી.",

                 "kn": f"ಈಗಾಗಲೇ ಜೋಡಿಸಲಾಗಿದೆ! ಇನ್ನೂ ಬಲವಾದ ಸಮೃದ್ಧಿಗಾಗಿ, ಸ್ವಚ್ಛವಾದ ಹಿತ್ತಾಳೆಯ ನಾಮಫಲಕವನ್ನು ಇರಿಸಿ, ಗುರುವಾರ/ಶುಕ್ರವಾರದಂದು ತುಪ್ಪ/ಕರ್ಪೂರದ ದೀಪವನ್ನು ಬೆಳಗಿಸಿ ಮತ್ತು {best_nums[0]} ಅಥವಾ {best_nums[-1]} ಉಚ್ಚಾರಣೆಗಳೊಂದಿಗೆ ಮನೆಗೆ ಶಕ್ತಿ ತುಂಬಿರಿ.",
                 "mr": f"आधीच संरेखित! आणखी मजबूत समृद्धीसाठी, स्वच्छ पितळी नेमप्लेट लावा, गुरुवार/शुक्रवारी तुप/कापूरचा दिवा लावा आणि {best_nums[0]} किंवा {best_nums[-1]} उच्चारांनी घराला ऊर्जा द्या."}



                if kind == "house" else



                {"en": f"Naturally supportive vehicle number! For extra protection & growth, tie a fresh Raksha Sutra on auspicious days, keep a Pyrite/Citrine crystal, and chant Ganesha mantra before long trips.",



                 "hi": f"यह वाहन नंबर स्वाभाविक रूप से शुभ है! अतिरिक्त सुरक्षा हेतु शुभ दिन रक्षा सूत्र बांधें, सिट्रीन/पायराइट रखें और लंबी यात्रा से पहले गणेश मंत्र बोलें।",



                 "gu": f"આ વાહન નંબર કુદરતી રીતે શુભ છે! વધારાની સુરક્ષા માટે શુભ દિવસે રક્ષાસૂત્ર બાંધવો, સિટ્રીન/પાયરાઇટ રાખવો અને લાંબી મુસાફરી પહેલાં ગણેશ મંત્ર બોલવો.",

                 "kn": f"ನೈಸರ್ಗಿಕವಾಗಿ ಬೆಂಬಲಿತ ವಾಹನ ಸಂಖ್ಯೆ! ಹೆಚ್ಚುವರಿ ರಕ್ಷಣೆ ಮತ್ತು ಬೆಳವಣಿಗೆಗಾಗಿ, ಮಂಗಳಕರ ದಿನಗಳಲ್ಲಿ ತಾಜಾ ರಕ್ಷಾ ಸೂತ್ರವನ್ನು ಕಟ್ಟಿಕೊಳ್ಳಿ, ಪೈರೈಟ್/ಸಿಟ್ರಿನ್ ಸ್ಫಟಿಕವನ್ನು ಇಟ್ಟುಕೊಳ್ಳಿ ಮತ್ತು ದೀರ್ಘ ಪ್ರಯಾಣದ ಮೊದಲು ಗಣೇಶ ಮಂತ್ರವನ್ನು ಪಠಿಸಿ.",
                 "mr": f"साहजिकच आधार देणारा वाहन क्रमांक! अतिरिक्त संरक्षण आणि वाढीसाठी, शुभ दिवसांवर नवीन रक्षासूत्र बांधा, पायराइट/सिट्रिन क्रिस्टल ठेवा आणि लांबच्या प्रवासापूर्वी गणेश मंत्राचा जप करा."}



            )[lang]



        elif score >= 50:



            status = "neutral"



            verdict = {"en": "Moderate / Neutral Match (50–69)", "hi": "मध्यम / संतुलित मिलान (50–69)", "gu": "મધ્યમ / સંતુલિત મેચ (50–69)", "kn": 'ಮಧ್ಯಮ / ತಟಸ್ಥ ಪಂದ್ಯ (50–69)', "mr": 'मध्यम / तटस्थ जुळणी (५०–६९)'}[lang]



            vedic_remedies = (



                {"en": f"Place a brass/gold Swastik or Om on the main door, add a balancing prefix/letter on the nameplate totaling {best_nums[0]} if feasible, and offer water/prayers on {PLANET_INFO[bn][lang]['planet']} days.",



                 "hi": f"मुख्य द्वार पर पीतल का स्वस्तिक/ॐ लगाएं, संभव हो तो नेमप्लेट में {best_nums[0]} के योग वाला अक्षर जोड़ें और अपने मूलांक स्वामी के दिन प्रार्थना करें।",



                 "gu": f"મુખ્ય દ્વાર પર પિત્તળનો સ્વસ્તિક/ૐ લગાવવો, શક્ય હોય તો નેમપ્લેટમાં {best_nums[0]} ના સરવાળા વાળો અક્ષર ઉમેરવો અને મૂળાંક સ્વામીના દિવસે પ્રાર્થના કરવી.",

                 "kn": f"ಮುಖ್ಯ ಬಾಗಿಲಿನ ಮೇಲೆ ಹಿತ್ತಾಳೆ/ಚಿನ್ನದ ಸ್ವಸ್ತಿಕ್ ಅಥವಾ ಓಂ ಅನ್ನು ಇರಿಸಿ, ಕಾರ್ಯಸಾಧ್ಯವಾದರೆ {best_nums[0]} ಒಟ್ಟು ನಾಮಫಲಕದಲ್ಲಿ ಸಮತೋಲನ ಪೂರ್ವಪ್ರತ್ಯಯ/ಅಕ್ಷರವನ್ನು ಸೇರಿಸಿ ಮತ್ತು {PLANET_INFO[bn][lang]['planet']} ದಿನಗಳಲ್ಲಿ ನೀರು/ಪ್ರಾರ್ಥನೆಗಳನ್ನು ಸಲ್ಲಿಸಿ.",
                 "mr": f"मुख्य दरवाजावर पितळ/सोन्याचा स्वस्तिक किंवा ओम लावा, शक्य असल्यास नेमप्लेटवर एकूण {best_nums[0]} असा समतोल उपसर्ग/अक्षर जोडा आणि {PLANET_INFO[bn][lang]['planet']} दिवसांवर पाणी/प्रार्थना करा."}



                if kind == "house" else



                {"en": f"Keep a Citrine or Pyrite crystal on the dashboard, keep a small silver/brass Swastik sticker inside, and donate/feed birds on Saturdays for smooth travel.",



                 "hi": "डैशबोर्ड पर सिट्रीन या पायराइट क्रिस्टल रखें, अंदर छोटा पीतल का स्वस्तिक लगाएं और शनिवार को पक्षियों को दाना डालें।",



                 "gu": "ડેશબોર્ડ પર સિટ્રીન કે પાયરાઇટ ક્રિસ્ટલ રાખવો, અંદર નાનો પિત્તળનો સ્વસ્તિક લગાવવો અને શનિવારે પક્ષીઓને દાણા નાખવા.",

                 "kn": f"ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿ ಸಿಟ್ರಿನ್ ಅಥವಾ ಪೈರೈಟ್ ಸ್ಫಟಿಕವನ್ನು ಇರಿಸಿ, ಸಣ್ಣ ಬೆಳ್ಳಿ/ಹಿತ್ತಾಳೆ ಸ್ವಸ್ತಿಕ್ ಸ್ಟಿಕರ್ ಅನ್ನು ಇರಿಸಿ ಮತ್ತು ಸುಗಮ ಪ್ರಯಾಣಕ್ಕಾಗಿ ಶನಿವಾರದಂದು ಪಕ್ಷಿಗಳಿಗೆ ದಾನ/ಆಹಾರ ನೀಡಿ.",
                 "mr": f"डॅशबोर्डवर Citrine किंवा Pyrite क्रिस्टल ठेवा, एक छोटा चांदीचा/पितळेचा स्वस्तिक स्टिकर आत ठेवा आणि सुरळीत प्रवासासाठी शनिवारी पक्ष्यांना दान/खायला द्या."}



            )[lang]



        else:



            status = "challenging"



            verdict = {"en": "Challenging / Remedy Needed (<50)", "hi": "प्रतिकूल / उपाय आवश्यक (<50)", "gu": "પ્રતિકૂળ / ઉપાય જરૂરી (<50)", "kn": 'ಸವಾಲಿನ / ಪರಿಹಾರದ ಅಗತ್ಯವಿದೆ (<50)', "mr": 'आव्हानात्मक / उपाय आवश्यक (<50)'}[lang]



            vedic_remedies = (



                {"en": f"Important: Adjust nameplate vibration by adding an auspicious letter/symbol so the total becomes {best_nums[0]} or {best_nums[-1]}; install a Sri Yantra / Vastu Pyramid at the entrance and chant Navagraha / Ganesha stotra.",



                 "hi": f"महत्वपूर्ण उपाय: नेमप्लेट पर शुभ अक्षर जोड़कर योग को {best_nums[0]} या {best_nums[-1]} पर लाएं; प्रवेश द्वार पर श्री यंत्र / वास्तु पिरामिड रखें और गणेश/नवग्रह स्तोत्र का पाठ करें।",



                 "gu": f"મહત્વનો ઉપાય: નેમપ્લેટ પર શુભ અક્ષર ઉમેરી સરવાળો {best_nums[0]} કે {best_nums[-1]} પર લાવવો; પ્રવેશદ્વાર પર શ્રી યંત્ર / વાસ્તુ પિરામિડ રાખવો અને ગણેશ/નવગ્રહ સ્તોત્ર બોલવું.",

                 "kn": f"ಪ್ರಮುಖ: ಮಂಗಳಕರ ಅಕ್ಷರ/ಚಿಹ್ನೆಯನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ನಾಮಫಲಕ ಕಂಪನವನ್ನು ಹೊಂದಿಸಿ ಇದರಿಂದ ಒಟ್ಟು {best_nums[0]} ಅಥವಾ {best_nums[-1]} ಆಗುತ್ತದೆ ; ಪ್ರವೇಶದ್ವಾರದಲ್ಲಿ ಶ್ರೀ ಯಂತ್ರ / ವಾಸ್ತು ಪಿರಮಿಡ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ನವಗ್ರಹ / ಗಣೇಶ ಸ್ತೋತ್ರವನ್ನು ಪಠಿಸಿ.",
                 "mr": f"महत्त्वाचे: शुभ अक्षर/चिन्ह जोडून नेमप्लेटचे कंपन समायोजित करा जेणेकरून एकूण {best_nums[0]} किंवा {best_nums[-1]} होईल; प्रवेशद्वारावर श्री यंत्र / वास्तु पिरॅमिड स्थापित करा आणि नवग्रह / गणेशस्तोत्राचा जप करा."}



                if kind == "house" else



                {"en": "Important: Place a Hanuman Yantra & Tiger's Eye crystal in the vehicle, perform vehicle puja on an auspicious day, drive defensively, and avoid high-risk trips on Tuesdays/Saturdays.",



                 "hi": "महत्वपूर्ण उपाय: वाहन में हनुमान यंत्र व टाइगर आई क्रिस्टल रखें, शुभ मुहूर्त में वाहन पूजन कराएं और मंगलवार/शनिवार को सावधानी से चलाएं।",



                 "gu": "મહત્વનો ઉપાય: વાહનમાં હનુમાન યંત્ર અને ટાઇગર આઈ ક્રિસ્ટલ રાખવો, શુભ દિવસે વાહન પૂજન કરાવવું અને મંગળવાર/શનિવારે સાવચેતીથી ચલાવવું.",

                 "kn": 'ಪ್ರಮುಖ: ವಾಹನದಲ್ಲಿ ಹನುಮಾನ್ ಯಂತ್ರ ಮತ್ತು ಹುಲಿಯ ಕಣ್ಣಿನ ಸ್ಫಟಿಕವನ್ನು ಇರಿಸಿ, ಮಂಗಳಕರ ದಿನದಂದು ವಾಹನ ಪೂಜೆಯನ್ನು ಮಾಡಿ, ರಕ್ಷಣಾತ್ಮಕವಾಗಿ ಚಾಲನೆ ಮಾಡಿ ಮತ್ತು ಮಂಗಳವಾರ/ಶನಿವಾರದಂದು ಹೆಚ್ಚಿನ ಅಪಾಯದ ಪ್ರವಾಸಗಳನ್ನು ತಪ್ಪಿಸಿ.',
                 "mr": 'महत्त्वाचे: वाहनात हनुमान यंत्र आणि टायगर आय क्रिस्टल ठेवा, शुभ दिवशी वाहन पूजा करा, बचावात्मक वाहन चालवा आणि मंगळवार/शनिवारी उच्च जोखमीच्या सहली टाळा.'}



            )[lang]







        return {



            "raw": txt,



            "compound": tot,



            "root": root,



            "breakdown": breakdown,



            "planet": PLANET_INFO[root][lang]["planet"],



            "score": score,



            "status": status,



            "verdict": verdict,



            "meaning": HOUSE_MEANINGS[root][lang],



            "vastu_tips": vastu_tips,



            "vedic_remedies": vedic_remedies,



            "remedy": vedic_remedies,



        }







    house_eval = _eval_code(house_number, "house")



    vehicle_eval = _eval_code(vehicle_number, "vehicle")



    if not house_eval and not vehicle_eval:



        raise ValueError("Please enter at least a House/Flat/Shop Number or a Vehicle Number.")







    return {



        "lang": lang,



        "dob": profile["client"]["dob"].replace("/", "-"),



        "property_type": property_type,



        "bn": bn,



        "dn": dn,



        "bn_planet": profile["core_numbers"]["bn_planet"],



        "dn_planet": profile["core_numbers"]["dn_planet"],



        "best_numbers": best_nums,



        "house": house_eval,



        "vehicle": vehicle_eval,



    }



