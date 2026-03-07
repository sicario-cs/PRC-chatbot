import re

patterns = {
    "SymptomCheck": re.compile(r"(صداع|ألم|سعال|دوخة|حلق)"),

    "MedicationAdvice": re.compile(r"(دواء|جرعة|باراسيتامول|ماذا آخذ)"),

    "FeverConcern": re.compile(r"(حرارتي\s*\d+\.?\d*|\d+\.?\d*\s*(درجة|خطيرة|حرارة)|حرارة|أخفض الحرارة)"),

    "DoctorVisit": re.compile(r"(متى أزور الطبيب|حالتي خطيرة|أحتاج فحص|زيارة الطبيب)"),

    "AsthmaInfo": re.compile(r"(الربو|ربو|أسباب الربو)"),

    "DiseaseInfo": re.compile(r"(أعراض|أخبرني عن|ما أسباب|ما هو)"),

    "Emergency": re.compile(r"(لا أستطيع التنفس|ألم شديد في الصدر|نزيف)"),

    "Greeting": re.compile(r"(مرحبا|مرحباً|أهلاً|اهلا|السلام عليكم|هاي|هلا)"),

    "Goodbye": re.compile(r"(مع السلامة|الى اللقاء|إلى اللقاء|وداعاً|وداعا|باي)")
}


responses = {
    "SymptomCheck": "يبدو أنك تعاني من أعراض صحية. يفضل الراحة وشرب السوائل وإذا استمرت الأعراض راجع الطبيب.",

    "MedicationAdvice": "لا يمكنني وصف دواء محدد، لكن يمكنك استشارة الصيدلي أو الطبيب قبل تناول أي دواء.",

    "FeverConcern": "إذا كانت الحرارة مرتفعة حاول شرب السوائل واستخدام خافض حرارة، وإذا تجاوزت 39 يفضل مراجعة الطبيب.",

    "DoctorVisit": "إذا استمرت الأعراض أو كانت شديدة فمن الأفضل زيارة الطبيب لإجراء الفحص اللازم.",

    "DiseaseInfo": "يمكنني إعطاؤك معلومات عامة عن المرض، لكن للحصول على تشخيص دقيق يجب استشارة الطبيب.",

    "AsthmaInfo": "الربو مرض تنفسي مزمن. من أسبابه الشائعة: الاستعداد الوراثي، الحساسية (غبار، حبوب لقاح، وبر حيوانات)، التهابات الجهاز التنفسي، الهواء البارد أو الملوث، المجهود البدني، وبعض الأدوية. الالتزام بالعلاج وتجنب المحفزات يخفف الأعراض. للتشخيص والعلاج المناسب راجع الطبيب.",

    "Emergency": "هذه حالة طارئة. يجب طلب المساعدة الطبية فوراً أو الذهاب إلى أقرب مستشفى.",

    "Greeting": "مرحباً بك! كيف أستطيع مساعدتك في استفسارك الطبي؟",

    "Goodbye": "شكراً لتواصلك. أتمنى لك الصحة والسلامة دائماً.",

    "Unknown": "عذراً، لم أفهم سؤالك الطبي. حاول صياغته بطريقة أخرى."
}



def detect_intent(user_input):

    for intent, pattern in patterns.items():
        if pattern.search(user_input):
            return intent

    return "Unknown"


def get_bot_reply(user_input):

    intent = detect_intent(user_input)

    return intent, responses[intent]


RTL_MARK = "\u200F"  # Right-to-left mark

def run_bot():
    print(RTL + "البوت الطبي جاهز. اكتب 'خروج' لإنهاء المحادثة.\n")

    while True:
        user_input = input("أنت: ")

        if user_input == "خروج":
            print(RTL + "البوت: أتمنى لك الصحة والسلامة.")
            break

        intent, reply = get_bot_reply(user_input)

        print("Intent:", intent)
        print(RTL + "البوت: " + reply)
        print()


if __name__ == "__main__":
    run_bot()