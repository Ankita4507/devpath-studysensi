import os
import re

translations = {
    'kn': {
        "Role": "ಪಾತ್ರ",
        "Farmer 👨🌾": "ರೈತ 👨🌾",
        "Buyer / Consumer 🛒": "ಖರೀದಿದಾರ / ಗ್ರಾಹಕ 🛒",
        "Phone Number": "ದೂರವಾಣಿ ಸಂಖ್ಯೆ",
        "WhatsApp Phone Number": "ವಾಟ್ಸಾಪ್ ದೂರವಾಣಿ ಸಂಖ್ಯೆ",
        "Please enter a valid phone number with at least 10 digits.": "ಕನಿಷ್ಠ 10 ಅಂಕಿಗಳಿರುವ ಮಾನ್ಯ ದೂರವಾಣಿ ಸಂಖ್ಯೆಯನ್ನು ನಮೂದಿಸಿ.",
        "Enter WhatsApp phone number (e.g., 9876543210)": "ವಾಟ್ಸಾಪ್ ದೂರವಾಣಿ ಸಂಖ್ಯೆಯನ್ನು ನಮೂದಿಸಿ (ಉದಾಹರಣೆಗೆ, 9876543210)",
        "e.g. Organic Tomatoes": "ಉದಾ. ಸಾವಯವ ಟೊಮೆಟೊ",
        "Price in ₹ per Kg": "ಪ್ರತಿ ಕೆಜಿಗೆ ₹ ಬೆಲೆ",
        "Available quantity in Kg": "ಲಭ್ಯವಿರುವ ಪ್ರಮಾಣ ಕೆಜಿಯಲ್ಲಿ",
        "e.g. Kolar, Karnataka": "ಉದಾ. ಕೋಲಾರ, ಕರ್ನಾಟಕ",
        "Grains 🌾": "ಧಾನ್ಯಗಳು 🌾",
        "Vegetables 🥦": "ತರಕಾರಿಗಳು 🥦",
        "Fruits 🍎": "ಹಣ್ಣುಗಳು 🍎",
        "Pulses 🫘": "ಬೇಳೆಕಾಳುಗಳು 🫘",
        "Farmer": "ರೈತ",
        "Crop Title": "ಬೆಳೆಯ ಹೆಸರು",
        "Category": "ವರ್ಗ",
        "Price per Kg (₹)": "ಪ್ರತಿ ಕೆಜಿ ಬೆಲೆ (₹)",
        "Quantity (Kg)": "ಪ್ರಮಾಣ (ಕೆಜಿ)",
        "Location": "ಸ್ಥಳ",
        "Image": "ಚಿತ್ರ",
        "Created At": "ರಚಿಸಿದ ದಿನಾಂಕ",
        "Crop Listing": "ಬೆಳೆ ಪಟ್ಟಿ",
        "Crop Listings": "ಬೆಳೆ ಪಟ್ಟಿಗಳು",
        "Sell Produce": "ಉತ್ಪನ್ನ ಮಾರಾಟ ಮಾಡಿ",
        "Fill out the details below to list your fresh crops directly on the marketplace.": "ನಿಮ್ಮ ತಾಜಾ ಬೆಳೆಗಳನ್ನು ಮಾರುಕಟ್ಟೆಯಲ್ಲಿ ನೇರವಾಗಿ ಪಟ್ಟಿ ಮಾಡಲು ಕೆಳಗಿನ ವಿವರಗಳನ್ನು ತುಂಬಿ.",
        "Cancel": "ರದ್ದುಮಾಡು",
        "Add Crop Listing": "ಬೆಳೆ ಪಟ್ಟಿಯನ್ನು ಸೇರಿಸಿ",
        "AgriDirect": "ಅಗ್ರಿಡೈರೆಕ್ಟ್",
        "Logout": "ಲಾಗ್ ಔಟ್",
        "Login": "ಲಾಗಿನ್",
        "Register": "ನೋಂದಣಿ",
        "Local Farmer Market Portal": "ಸ್ಥಳೀಯ ರೈತ ಮಾರುಕಟ್ಟೆ ಪೋರ್ಟಲ್",
        "Farmer Portal": "ರೈತ ಪೋರ್ಟಲ್",
        "Fresh Market Harvests": "ತಾಜಾ ಮಾರುಕಟ್ಟೆ ಬೆಳೆಗಳು",
        "Buy fresh produce directly from local farmers with no middlemen. Supported in Kannada, Hindi, Bengali and English.": "ಮಧ್ಯವರ್ತಿಗಳಿಲ್ಲದೆ ನೇರವಾಗಿ ಸ್ಥಳೀಯ ರೈತರಿಂದ ತಾಜಾ ಉತ್ಪನ್ನಗಳನ್ನು ಖರೀದಿಸಿ. ಕನ್ನಡ, ಹಿಂದಿ, ಬಂಗಾಳಿ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಭಾಷೆಗಳಲ್ಲಿ ಬೆಂಬಲವಿದೆ.",
        "Search tomato, grains, location...": "ಟೊಮೆಟೊ, ಧಾನ್ಯಗಳು, ಸ್ಥಳ ಹುಡುಕಿ...",
        "Voice Search": "ಧ್ವನಿ ಹುಡುಕಾಟ",
        "Listening...": "ಕೇಳುತ್ತಿರುವೆ...",
        "Showing results for:": "ಫಲಿತಾಂಶಗಳು:",
        "Clear Search": "ಹುಡುಕಾಟವನ್ನು ತೆರವುಗೊಳಿಸಿ",
        "No Image Provided": "ಯಾವುದೇ ಚಿತ್ರ ಒದಗಿಸಿಲ್ಲ",
        "Available Stock": "ಲಭ್ಯವಿರುವ ದಾಸ್ತಾನು",
        "Contact via WhatsApp": "ವಾಟ್ಸಾಪ್ ಮೂಲಕ ಸಂಪರ್ಕಿಸಿ",
        "Sold by": "ಮಾರಾಟಗಾರರು",
        "No listings found": "ಯಾವುದೇ ಪಟ್ಟಿಗಳು ಕಂಡುಬಂದಿಲ್ಲ",
        "We couldn't find any produce listings matching your search. Try adjusting the keywords or region.": "ನಿಮ್ಮ ಹುಡುಕಾಟಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುವ ಯಾವುದೇ ಉತ್ಪನ್ನ ಪಟ್ಟಿಗಳು ಕಂಡುಬಂದಿಲ್ಲ. ಕೀವರ್ಡ್‌ಗಳನ್ನು ಅಥವಾ ಪ್ರದೇಶವನ್ನು ಹೊಂದಿಸಿ ನೋಡಿ.",
        "Speech Recognition is not supported by your browser.": "ನಿಮ್ಮ ಬ್ರೌಸರ್ ಧ್ವನಿ ಗುರುತಿಸುವಿಕೆಯನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ.",
        "Welcome Back": "ಮರಳಿ ಸ್ವಾಗತ",
        "Log in to manage crop listings or contact farmers.": "ಬೆಳೆ ಪಟ್ಟಿಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಅಥವಾ ರೈತರನ್ನು ಸಂಪರ್ಕಿಸಲು ಲಾಗಿನ್ ಮಾಡಿ.",
        "Invalid username or password. Please try again.": "ಅಮಾನ್ಯ ಬಳಕೆದಾರಹೆಸರು ಅಥವಾ ಪಾಸ್‌ವರ್ಡ್. ದಯವಿಟ್ಟು ಮತ್ತೊಮ್ಮೆ ಪ್ರಯತ್ನಿಸಿ.",
        "Username": "ಬಳಕೆದಾರಹೆಸರು",
        "Enter your username": "ನಿಮ್ಮ ಬಳಕೆದಾರ ಹೆಸರನ್ನು ನಮೂದಿಸಿ",
        "Password": "ಪಾಸ್‌ವರ್ಡ್",
        "Don't have an account?": "ಖಾತೆ ಇಲ್ಲವೇ?",
        "Register here": "ಇಲ್ಲಿ ನೋಂದಾಯಿಸಿ",
        "Create Account": "ಖಾತೆಯನ್ನು ರಚಿಸಿ",
        "Join the community to sell crops or buy fresh produce directly.": "ಬೆಳೆಗಳನ್ನು ಮಾರಾಟ ಮಾಡಲು ಅಥವಾ ನೇರವಾಗಿ ತಾಜಾ ಉತ್ಪನ್ನಗಳನ್ನು ಖರೀದಿಸಲು ಸಮುದಾಯಕ್ಕೆ ಸೇರಿ.",
        "Register & Log In": "ನೋಂದಾಯಿಸಿ ಮತ್ತು ಲಾಗಿನ್ ಮಾಡಿ",
        "Already have an account?": "ಈಗಾಗಲೇ ಖಾತೆ ಹೊಂದಿರುವಿರಾ?",
        "Login here": "ಇಲ್ಲಿ ಲಾಗಿನ್ ಮಾಡಿ"
    },
    'hi': {
        "Role": "भूमिका",
        "Farmer 👨🌾": "किसान 👨🌾",
        "Buyer / Consumer 🛒": "खरीदार / उपभोक्ता 🛒",
        "Phone Number": "फ़ोन नंबर",
        "WhatsApp Phone Number": "व्हाट्सएप फ़ोन नंबर",
        "Please enter a valid phone number with at least 10 digits.": "कृपया कम से कम 10 अंकों का एक वैध फ़ोन नंबर दर्ज करें।",
        "Enter WhatsApp phone number (e.g., 9876543210)": "व्हाट्सएप फ़ोन नंबर दर्ज करें (जैसे, 9876543210)",
        "e.g. Organic Tomatoes": "जैसे, जैविक टमाटर",
        "Price in ₹ per Kg": "₹ प्रति किलोग्राम मूल्य",
        "Available quantity in Kg": "किलोग्राम में उपलब्ध मात्रा",
        "e.g. Kolar, Karnataka": "जैसे, कोलार, कर्नाटक",
        "Grains 🌾": "अनाज 🌾",
        "Vegetables 🥦": "सब्जियां 🥦",
        "Fruits 🍎": "फल 🍎",
        "Pulses 𫫘": "दालें 𫫘",
        "Pulses 🫘": "दालें 🫘",
        "Farmer": "किसान",
        "Crop Title": "फसल का नाम",
        "Category": "श्रेणी",
        "Price per Kg (₹)": "प्रति किलोग्राम मूल्य (₹)",
        "Quantity (Kg)": "मात्रा (किलोग्राम)",
        "Location": "स्थान",
        "Image": "छवि",
        "Created At": "बनाया गया",
        "Crop Listing": "फसल सूची",
        "Crop Listings": "फसल सूचियां",
        "Sell Produce": "उत्पाद बेचें",
        "Fill out the details below to list your fresh crops directly on the marketplace.": "बाजार में अपनी ताजा फसल सीधे सूचीबद्ध करने के लिए नीचे दिए गए विवरण भरें।",
        "Cancel": "रद्द करें",
        "Add Crop Listing": "फसल सूची जोड़ें",
        "AgriDirect": "एग्रीडायरेक्ट",
        "Logout": "लॉग आउट",
        "Login": "लॉगिन",
        "Register": "पंजीकरण",
        "Local Farmer Market Portal": "स्थानीय किसान बाजार पोर्टल",
        "Farmer Portal": "किसान पोर्टल",
        "Fresh Market Harvests": "ताजा बाजार की फसलें",
        "Buy fresh produce directly from local farmers with no middlemen. Supported in Kannada, Hindi, Bengali and English.": "बिना किसी बिचौलिये के सीधे स्थानीय किसानों से ताजा उत्पाद खरीदें। कन्नड़, हिंदी, बंगाली और अंग्रेजी में समर्थित।",
        "Search tomato, grains, location...": "टमाटर, अनाज, स्थान खोजें...",
        "Voice Search": "आवाज खोज",
        "Listening...": "सुन रहा हूँ...",
        "Showing results for:": "के लिए परिणाम दिखाए जा रहे हैं:",
        "Clear Search": "खोज साफ़ करें",
        "No Image Provided": "कोई छवि प्रदान नहीं की गई",
        "Available Stock": "उपलब्ध स्टॉक",
        "Contact via WhatsApp": "व्हाट्सएप के माध्यम से संपर्क करें",
        "Sold by": "विक्रेता",
        "No listings found": "कोई सूची नहीं मिली",
        "We couldn't find any produce listings matching your search. Try adjusting the keywords or region.": "हमें आपकी खोज से मेल खाने वाली कोई उत्पाद सूची नहीं मिली। कीवर्ड या क्षेत्र को बदलने का प्रयास करें।",
        "Speech Recognition is not supported by your browser.": "आपका ब्राउज़र भाषण पहचान का समर्थन नहीं करता है।",
        "Welcome Back": "आपका स्वागत है",
        "Log in to manage crop listings or contact farmers.": "फसल सूची प्रबंधित करने या किसानों से संपर्क करने के लिए लॉगिन करें।",
        "Invalid username or password. Please try again.": "अमान्या उपयोगकर्ता नाम या पासवर्ड। कृपया पुनः प्रयास करें।",
        "Username": "उपयोगकर्ता नाम",
        "Enter your username": "अपना उपयोगकर्ता नाम दर्ज करें",
        "Password": "पासवर्ड",
        "Don't have an account?": "क्या आपके पास खाता नहीं है?",
        "Register here": "यहाँ पंजीकरण करें",
        "Create Account": "खाता बनाएं",
        "Join the community to sell crops or buy fresh produce directly.": "फसलों को बेचने या सीधे ताजा उत्पाद खरीदने के लिए समुदाय में शामिल हों।",
        "Register & Log In": "पंजीकरण करें और लॉगिन करें",
        "Already have an account?": "क्या आपके पास पहले से ही एक खाता है?",
        "Login here": "यहाँ लॉगिन करें"
    },
    'bn': {
        "Role": "ভূমিকা",
        "Farmer 👨🌾": "কৃষক 👨🌾",
        "Buyer / Consumer 🛒": "ক্রেতা / ভোক্তা 🛒",
        "Phone Number": "ফোন নম্বর",
        "WhatsApp Phone Number": "হোয়াটসঅ্যাপ ফোন নম্বর",
        "Please enter a valid phone number with at least 10 digits.": "অনুগ্রহ করে কমপক্ষে ১০ ডিজিটের একটি বৈধ ফোন নম্বর লিখুন।",
        "Enter WhatsApp phone number (e.g., 9876543210)": "হোয়াটসঅ্যাপ ফোন নম্বর লিখুন (যেমন, 9876543210)",
        "e.g. Organic Tomatoes": "যেমন, জৈব টমেটো",
        "Price in ₹ per Kg": "প্রতি কেজি মূল্য ₹",
        "Available quantity in Kg": "কেজিতে উপলব্ধ পরিমাণ",
        "e.g. Kolar, Karnataka": "যেমন, কোলার, কর্ণাটক",
        "Grains 🌾": "শস্য 🌾",
        "Vegetables 🥦": "সবজি 🥦",
        "Fruits 🍎": "ফল 🍎",
        "Pulses 🫘": "ডাল 🫘",
        "Farmer": "কৃষক",
        "Crop Title": "ফসলের নাম",
        "Category": "বিভাগ",
        "Price per Kg (₹)": "প্রতি কেজি মূল্য (₹)",
        "Quantity (Kg)": "পরিমাণ (কেজি)",
        "Location": "স্থান",
        "Image": "ছবি",
        "Created At": "তৈরি হয়েছে",
        "Crop Listing": "ফসলের তালিকা",
        "Crop Listings": "ফসলের তালিকা সমূহ",
        "Sell Produce": "পণ্য বিক্রি করুন",
        "Fill out the details below to list your fresh crops directly on the marketplace.": "বাজারে সরাসরি আপনার তাজা ফসল তালিকাভুক্ত করতে নিচের বিবরণগুলি পূরণ করুন।",
        "Cancel": "বাতিল করুন",
        "Add Crop Listing": "ফসলের তালিকা যোগ করুন",
        "AgriDirect": "অ্যাগরিডাইরেক্ট",
        "Logout": "লগ আউট",
        "Login": "লগইন",
        "Register": "নিবন্ধন করুন",
        "Local Farmer Market Portal": "স্থানীয় কৃষক বাজার পোর্টাল",
        "Farmer Portal": "কৃষক পোর্টাল",
        "Fresh Market Harvests": "তাজা বাজারের ফসল",
        "Buy fresh produce directly from local farmers with no middlemen. Supported in Kannada, Hindi, Bengali and English.": "মধ্যস্থতাকারী ছাড়া সরাসরি স্থানীয় কৃষকদের কাছ থেকে তাজা ফসল কিনুন। কন্নড়, হিন্দি, বাংলা এবং ইংরেজিতে সমর্থিত।",
        "Search tomato, grains, location...": "টমেটো, শস্য, স্থান খুঁজুন...",
        "Voice Search": "কণ্ঠ অনুসন্ধান",
        "Listening...": "শুনছি...",
        "Showing results for:": "ফলাফল দেখানো হচ্ছে:",
        "Clear Search": "অনুসন্ধান মুছুন",
        "No Image Provided": "কোন ছবি দেওয়া হয়নি",
        "Available Stock": "উপলব্ধ স্টক",
        "Contact via WhatsApp": "হোয়াটসঅ্যাপের মাধ্যমে যোগাযোগ করুন",
        "Sold by": "বিক্রেতা",
        "No listings found": "কোন তালিকা পাওয়া যায়নি",
        "We couldn't find any produce listings matching your search. Try adjusting the keywords or region.": "আমরা আপনার অনুসন্ধানের সাথে মেলানো কোনো ফসলের তালিকা খুঁজে পাইনি। কীওয়ার্ড বা অঞ্চল পরিবর্তন করার চেষ্টা করুন।",
        "Speech Recognition is not supported by your browser.": "আপনার ব্রাউজার কণ্ঠ অনুসন্ধান সমর্থন করে না।",
        "Welcome Back": "স্বাগতম",
        "Log in to manage crop listings or contact farmers.": "ফসলের তালিকা পরিচালনা করতে বা কৃষকদের সাথে যোগাযোগ করতে লগইন করুন।",
        "Invalid username or password. Please try again.": "অকার্যকর ব্যবহারকারীর নাম বা পাসওয়ার্ড। অনুগ্রহ করে আবার চেষ্টা করুন।",
        "Username": "ব্যবহারকারীর নাম",
        "Enter your username": "আপনার ব্যবহারকারীর নাম লিখুন",
        "Password": "পাসওয়ার্ড",
        "Don't have an account?": "অ্যাকাউন্ট নেই?",
        "Register here": "এখানে নিবন্ধন করুন",
        "Create Account": "অ্যাকাউন্ট তৈরি করুন",
        "Join the community to sell crops or buy fresh produce directly.": "ফসলে বিক্রি করতে বা সরাসরি তাজা পণ্য কিনতে সম্প্রদায়ে যোগ দিন।",
        "Register & Log In": "নিবন্ধন করুন ও লগইন করুন",
        "Already have an account?": "ইতিমধ্যে একটি অ্যাকাউন্ট আছে?",
        "Login here": "এখানে লগইন করুন"
    }
}

for lang, dict_trans in translations.items():
    po_path = f"locale/{lang}/LC_MESSAGES/django.po"
    if not os.path.exists(po_path):
        print(f"File not found: {po_path}")
        continue
    
    with open(po_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('msgid '):
            match = re.match(r'^msgid\s+"(.*)"$', line)
            if match:
                msgid = match.group(1)
                new_lines.append(line)
                i += 1
                if i < len(lines) and lines[i].startswith('msgstr '):
                    msgstr_line = lines[i]
                    if msgstr_line == 'msgstr ""' and msgid in dict_trans:
                        new_lines.append(f'msgstr "{dict_trans[msgid]}"')
                    else:
                        new_lines.append(msgstr_line)
                else:
                    if i < len(lines):
                        new_lines.append(lines[i])
            else:
                new_lines.append(line)
        else:
            new_lines.append(line)
        i += 1

    with open(po_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(new_lines))
    print(f"Updated translations for {lang}")
