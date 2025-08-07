    # server/translations.py

    # This module handles the translation logic for announcements.
    # For demonstration purposes, simple dictionary mappings are used.
    # In a real application, this would integrate with a robust translation API
    # like Google Cloud Translation API.

def get_state_language(city_state: str) -> str:
        """
        Determines the primary language of an Indian state/city for announcements.
        This is a simplified mapping for demonstration.
        """
        city_state = city_state.lower()
        if 'maharashtra' in city_state or 'mumbai' in city_state or 'pune' in city_state:
            return 'marathi'
        elif 'tamil nadu' in city_state or 'chennai' in city_state:
            return 'tamil'
        elif 'karnataka' in city_state or 'bengaluru' in city_state:
            return 'kannada'
        elif 'west bengal' in city_state or 'kolkata' in city_state:
            return 'bengali'
        elif 'telangana' in city_state or 'hyderabad' in city_state:
            return 'telugu'
        elif 'kerala' in city_state or 'kochi' in city_state:
            return 'malayalam'
        elif 'gujarat' in city_state or 'ahmedabad' in city_state:
            return 'gujarati'
        elif 'punjab' in city_state or 'chandigarh' in city_state:
            return 'punjabi'
        elif 'delhi' in city_state: # Delhi is primarily Hindi-speaking
            return 'hindi'
        # Add more states/languages as needed
        return 'english' # Default to English if not found

def translate_announcement(flight_data: dict, language: str) -> str:
        """
        Translates the flight announcement into the specified language.
        This uses simple string formatting and predefined phrases.
        """
        flight_number = flight_data.get('flight_number', 'N/A')
        destination = flight_data.get('destination', 'N/A')
        boarding_location = flight_data.get('boarding_location', 'N/A')
        time = flight_data.get('time', 'N/A')
        gate = flight_data.get('gate', 'N/A')
        status = flight_data.get('status', 'N/A')

        # Basic status phrases
        status_phrases = {
            'boarding': {
                'english': 'is now boarding',
                'hindi': 'अब बोर्डिंग कर रहा है',
                'marathi': 'आता बोर्डिंग करत आहे',
                'tamil': 'இப்போது போர்டிங் செய்கிறது',
                'kannada': 'ಈಗ ಬೋರ್ಡಿಂಗ್ ಆಗುತ್ತಿದೆ',
                'bengali': 'এখন বোর্ডিং করছে',
                'telugu': 'ఇప్పుడు బోర్డింగ్ అవుతోంది',
                'malayalam': 'ഇപ്പോൾ ബോർഡിംഗ് ചെയ്യുന്നു',
                'gujarati': 'હવે બોર્ડિંગ કરી રહ્યું છે',
                'punjabi': 'ਹੁਣ ਬੋਰਡਿੰਗ ਕਰ ਰਿਹਾ ਹੈ'
            },
            'delayed': {
                'english': 'is delayed',
                'hindi': 'विलंबित है',
                'marathi': 'विलंबित आहे',
                'tamil': 'தாமதமாக உள்ளது',
                'kannada': 'ವಿಳಂಬವಾಗಿದೆ',
                'bengali': 'বিলম্বিত হয়েছে',
                'telugu': 'ఆలస్యంగా ఉంది',
                'malayalam': 'വൈകിയിരിക്കുന്നു',
                'gujarati': 'વિલંબિત છે',
                'punjabi': 'ਦੇਰੀ ਹੋ ਗਈ ਹੈ'
            },
            'departed': {
                'english': 'has departed',
                'hindi': 'प्रस्थान कर चुका है',
                'marathi': 'प्रस्थान केले आहे',
                'tamil': 'புறப்பட்டுவிட்டது',
                'kannada': 'ಹೊರಟಿದೆ',
                'bengali': 'প্রস্থান করেছে',
                'telugu': 'బయలుదేరింది',
                'malayalam': 'പുറപ്പെട്ടു',
                'gujarati': 'પ્રસ્થાન કરી ચૂક્યું છે',
                'punjabi': 'ਰਵਾਨਾ ਹੋ ਗਿਆ ਹੈ'
            },
            'cancelled': {
                'english': 'is cancelled',
                'hindi': 'रद्द कर दिया गया है',
                'marathi': 'रद्द करण्यात आले आहे',
                'tamil': 'ரத்து செய்யப்பட்டுள்ளது',
                'kannada': 'ರದ್ದುಗೊಂಡಿದೆ',
                'bengali': 'বাতিল করা হয়েছে',
                'telugu': 'రద్దు చేయబడింది',
                'malayalam': 'റദ്ദുചെയ്തു',
                'gujarati': 'રદ કરવામાં આવ્યું છે',
                'punjabi': 'ਰੱਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ'
            },
            'final_call': {
                'english': 'is on final call',
                'hindi': 'अंतिम कॉल पर है',
                'marathi': 'अंतिम कॉलवर आहे',
                'tamil': 'இறுதி அழைப்பில் உள்ளது',
                'kannada': 'ಅಂತಿಮ ಕರೆಗೆ ಇದೆ',
                'bengali': 'চূড়ান্ত কলে আছে',
                'telugu': 'చివరి కాల్‌లో ఉంది',
                'malayalam': 'അവസാന കോളിലാണ്',
                'gujarati': 'અંતિમ કૉલ પર છે',
                'punjabi': 'ਅੰਤਿਮ ਕਾਲ ਤੇ ਹੈ'
            }
        }

        status_phrase = status_phrases.get(status, {}).get(language, status_phrases[status]['english'])

        announcement_templates = {
            'english': f"Attention passengers, Flight {flight_number} to {destination}, scheduled for {time}, from {boarding_location}, at Gate {gate}, {status_phrase}. Please proceed to your gate.",
            'hindi': f"यात्रियों कृपया ध्यान दें, उड़ान संख्या {flight_number} जो {destination} के लिए {time} बजे निर्धारित है, {boarding_location} से, गेट नंबर {gate} पर, {status_phrase}. कृपया अपने गेट पर जाएं।",
            'marathi': f"प्रवाशांनी कृपया लक्ष द्या, विमान क्रमांक {flight_number} जे {destination} साठी {time} वाजता नियोजित आहे, {boarding_location} येथून, गेट क्रमांक {gate} वर, {status_phrase}. कृपया आपल्या गेटवर जा.",
            'tamil': f"பயணிகளின் கவனத்திற்கு, {destination} செல்லும் விமானம் {flight_number}, {time} மணிக்கு புறப்பட உள்ளது, {boarding_location} இருந்து, கேட் எண் {gate} இல், {status_phrase}. தயவுசெய்து உங்கள் கேட்டை நோக்கிச் செல்லவும்.",
            'kannada': f"ಪ್ರಯಾಣಿಕರ ಗಮನಕ್ಕೆ, {destination} ಗೆ ತೆರಳುವ ವಿಮಾನ ಸಂಖ್ಯೆ {flight_number}, {time} ಕ್ಕೆ ನಿಗದಿಯಾಗಿದೆ, {boarding_location} ನಿಂದ, ಗೇಟ್ ಸಂಖ್ಯೆ {gate} ನಲ್ಲಿ, {status_phrase}. ದಯವಿಟ್ಟು ನಿಮ್ಮ ಗೇಟ್‌ಗೆ ತೆರಳಿ.",
            'bengali': f"যাত্রীদের দৃষ্টি আকর্ষণ করছি, {destination} গামী ফ্লাইট {flight_number}, {time} টায় নির্ধারিত, {boarding_location} থেকে, গেট {gate} এ, {status_phrase}। অনুগ্রহ করে আপনার গেটে যান।",
            'telugu': f"ప్రయాణికుల దృష్టికి, {destination} వెళ్లే విమానం {flight_number}, {time} గంటలకు షెడ్యూల్ చేయబడింది, {boarding_location} నుండి, గేట్ {gate} వద్ద, {status_phrase}. దయచేసి మీ గేట్‌కు వెళ్లండి.",
            'malayalam': f"യാത്രക്കാരുടെ ശ്രദ്ധയ്ക്ക്, {destination} ലേക്കുള്ള ഫ്ലൈറ്റ് {flight_number}, {time} മണിക്ക് ഷെഡ്യൂൾ ചെയ്തത്, {boarding_location} ൽ നിന്ന്, ഗേറ്റ് {gate} ൽ, {status_phrase}. ദയവായി നിങ്ങളുടെ ഗേറ്റിലേക്ക് പോകുക.",
            'gujarati': f"પ્રવાસીઓ કૃપા કરીને ધ્યાન આપો, ફ્લાઇટ નંબર {flight_number} જે {destination} માટે {time} વાગ્યે નિર્ધારિત છે, {boarding_location} થી, ગેટ નંબર {gate} પર, {status_phrase}. કૃપા કરીને તમારા ગેટ પર જાઓ.",
            'punjabi': f"ਯਾਤਰੀਆਂ ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਦਿਓ, ਫਲਾਈਟ ਨੰਬਰ {flight_number} ਜੋ {destination} ਲਈ {time} ਵਜੇ ਨਿਰਧਾਰਤ ਹੈ, {boarding_location} ਤੋਂ, ਗੇਟ ਨੰਬਰ {gate} 'ਤੇ, {status_phrase}। ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੇ ਗੇਟ 'ਤੇ ਜਾਓ।"
        }

        return announcement_templates.get(language, announcement_templates['english'])

def generate_announcements(flight_data: dict) -> dict:
        """
        Generates announcements in English, Hindi, Destination State Language,
        and Boarding State Language.
        """
        announcements = {}

        # English announcement
        announcements['english'] = translate_announcement(flight_data, 'english')

        # Hindi announcement
        announcements['hindi'] = translate_announcement(flight_data, 'hindi')

        # Destination State Language
        dest_state_lang = get_state_language(flight_data.get('destination', ''))
        announcements['destination_state_language'] = translate_announcement(flight_data, dest_state_lang)

        # Boarding State Language
        boarding_state_lang = get_state_language(flight_data.get('boarding_location', ''))
        announcements['boarding_state_language'] = translate_announcement(flight_data, boarding_state_lang)

        return announcements
    