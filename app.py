import streamlit as st
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="REDEMPTION – Christmas Bible Crossword",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# CROSSWORD DATA (EXACT CLUES, ANSWERS, AND SPINE INTERSECTIONS)
# Spine Word: R E D E M P T I O N (vertical)
# Spine Column Index (0-based): 5 (max letters left of spine = 5 from AUGUSTUS)
# Total Grid Size: 10 rows x 11 columns (cols 0..10)
# -----------------------------------------------------------------------------
SPINE_WORD = "REDEMPTION"
SPINE_COL = 5
TOTAL_COLS = 11

CLUES = [
    {
        "num": 1,
        "spine_letter": "R",
        "answer": "MYRRH",
        "intersect_idx": 2,  # 3rd letter (R)
        "ref": "Matthew 2:11; John 19:39",
        "en": "The Wise Men's gift that was actually a burial spice—foreshadowing that the Word became flesh to die (5).",
        "hi": "ज्योतिषियों का वह उपहार जो वास्तव में दफ़नाने का एक सुगंधित मसाला था—यह दर्शाते हुए कि वचन मरने के लिए देहधारी हुआ (5)",
        "ta": "ஞானிகள் கொண்டு வந்த பரிசுகளில் உண்மையில் அடக்கத்திற்குப் பயன்படுத்தப்படும் வாசனைப் பொருள்—வார்த்தை மரிப்பதற்காகவே மாம்சமானது என்பதை முன்னறிவிக்கிறது (5)",
    },
    {
        "num": 2,
        "spine_letter": "E",
        "answer": "HOUSE",
        "intersect_idx": 4,  # 5th letter (E)
        "ref": "Matthew 2:11",
        "en": "Where the Wise Men actually found Jesus—not a stable or a barn (5).",
        "hi": "वह जगह जहाँ ज्योतिषियों ने वास्तव में यीशु को पाया—कोई अस्तबल या गौशाला नहीं (5)",
        "ta": "ஞானிகள் இயேசுவை உண்மையில் கண்ட இடம்—தொழுவமோ கொட்டகையோ அல்ல (5)",
    },
    {
        "num": 3,
        "spine_letter": "D",
        "answer": "DOVES",
        "intersect_idx": 0,  # 1st letter (D)
        "ref": "Luke 2:24",
        "en": "The poor family's temple offering Mary and Joseph brought for baby Jesus—proving the Word became flesh in poverty (5).",
        "hi": "वह गरीब परिवार की मंदिर भेंट जो मरियम और यूसुफ बालक यीशु के लिए लाए थे—यह साबित करते हुए कि वचन गरीबी में देहधारी हुआ (5)",
        "ta": "குழந்தை இயேசுவுக்காக மரியாளும் யோசேப்பும் தேவாலயத்திற்குக் கொண்டு வந்த ஏழைக் குடும்பத்தின் காணிக்கை—வார்த்தை ஏழ்மையில் மாம்சமானது என்பதை நிரூபிக்கிறது (5)",
    },
    {
        "num": 4,
        "spine_letter": "E",
        "answer": "BREAD",
        "intersect_idx": 2,  # 3rd letter (E)
        "ref": "John 6:35",
        "en": 'Bethlehem literally means "House of ___," foreshadowing Jesus calling himself the ___ of Life (5).',
        "hi": 'बेतलेहेम का शाब्दिक अर्थ है "___ का घर", जो यीशु के स्वयं को जीवन की ___ कहने की ओर इशारा करता है (5)',
        "ta": 'பெத்லகேம் என்பதன் நேரடிப் பொருள் "___ வீடு"—இயேசு தன்னை ஜீவ ___ என்று அழைப்பதை முன்னறிவிக்கிறது (5)',
    },
    {
        "num": 5,
        "spine_letter": "M",
        "answer": "UNNAMED",
        "intersect_idx": 4,  # 5th letter (M)
        "ref": "Matthew 1:20",
        "en": "The name of the angel who appeared to Joseph in a dream (7).",
        "hi": "उस स्वर्गदूत का नाम जो यूसुफ को सपने में दिखाई दिया था (7)",
        "ta": "யோசேப்புக்குக் கனவில் தோன்றிய தேவதூதனின் பெயர் (7)",
    },
    {
        "num": 6,
        "spine_letter": "P",
        "answer": "PRAISE",
        "intersect_idx": 0,  # 1st letter (P)
        "ref": "Luke 2:13–14",
        "en": "What the heavenly host actually gave God in Luke 2:13—contrary to every Christmas carol (6).",
        "hi": "लूका 2:13 में स्वर्गदूतों की सेना ने वास्तव में परमेश्वर को क्या दिया—हर क्रिसमस कैरल के विपरीत (6)",
        "ta": "ஒவ்வொரு கிறிஸ்துமஸ் பாடலுக்கும் மாறாக, லூக்கா 2:13-ல் பரம சேனை உண்மையில் தேவனுக்குச் செலுத்தியது என்ன? (6)",
    },
    {
        "num": 7,
        "spine_letter": "T",
        "answer": "AUGUSTUS",
        "intersect_idx": 5,  # 6th letter (T) — mathematically aligns T with REDEMPTION
        "ref": "Luke 2:1",
        "en": "The Roman emperor whose census unknowingly fulfilled prophecy by moving Mary and Joseph to Bethlehem (8).",
        "hi": "वह रोमी सम्राट जिसकी जनगणना ने अनजाने में मरियम और यूसुफ को बेतलेहेम भेजकर भविष्यवाणी पूरी की (8)",
        "ta": "மரியாளையும் யோசேப்பையும் பெத்லகேமுக்குச் செல்ல வைத்து, அறியாமலேயே தீர்க்கதரிசனத்தை நிறைவேற்றிய குடிமதிப்பு ஆணையைப் பிறப்பித்த ரோமப் பேரரசர் (8)",
    },
    {
        "num": 8,
        "spine_letter": "I",
        "answer": "SIMEON",
        "intersect_idx": 1,  # 2nd letter (I)
        "ref": "Luke 2:25–26",
        "en": "The devout man promised by the Holy Spirit that he wouldn't die before seeing the Lord's Messiah (6).",
        "hi": "वह भक्त व्यक्ति जिसे पवित्र आत्मा ने वचन दिया था कि वह प्रभु के मसीह को देखे बिना नहीं मरेगा (6)",
        "ta": "கர்த்தருடைய கிறிஸ்துவைக் காணுமுன்னே மரணமடைய மாட்டான் என்று பரிசுத்த ஆவியினால் வாக்குத்தத்தம் பெற்ற பக்தியுள்ள மனிதன் (6)",
    },
    {
        "num": 9,
        "spine_letter": "O",
        "answer": "JOHN",
        "intersect_idx": 1,  # 2nd letter (O)
        "ref": "John 1:14",
        "en": 'The Gospel that declares "The Word became flesh" but skips the manger, shepherds, and wise men entirely (4).',
        "hi": 'वह सुसमाचार जो घोषित करता है कि "वचन देहधारी हुआ", लेकिन चरनी, चरवाहों और ज्योतिषियों का बिल्कुल जिक्र नहीं करता (4)',
        "ta": '"வார்த்தை மாம்சமானது" என்று அறிவிக்கும், ஆனால் முன்னணை, மேய்ப்பர்கள் மற்றும் ஞானிகளைப் பற்றி எதுவுமே குறிப்பிடாத சுவிசேஷம் (4)',
    },
    {
        "num": 10,
        "spine_letter": "N",
        "answer": "ANNA",
        "intersect_idx": 2,  # 3rd letter (N)
        "ref": "Luke 2:36–38",
        "en": "The 84-year-old prophetess in the temple who recognized baby Jesus alongside Simeon (4).",
        "hi": "मंदिर में मौजूद वह 84 वर्षीय भविष्यद्वक्तिन जिसने शिमोन के साथ बालक यीशु को पहचाना (4)",
        "ta": "தேவாலயத்தில் சிமியோனுடன் சேர்ந்து குழந்தை இயேசுவை அடையாளம் கண்ட 84 வயது தீர்க்கதரிசினி (4)",
    },
]

# Verify mathematical integrity of every intersection at startup
for _item in CLUES:
    assert _item["answer"][_item["intersect_idx"]] == _item["spine_letter"], (
        f"Intersection mismatch for {_item['answer']}"
    )

# -----------------------------------------------------------------------------
# SESSION STATE INITIALIZATION
# -----------------------------------------------------------------------------
if "current_clue" not in st.session_state:
    st.session_state.current_clue = 0  # 0-based index (0..9)
if "solved" not in st.session_state:
    st.session_state.solved = set()  # Set of solved clue numbers (1..10)
if "feedback" not in st.session_state:
    st.session_state.feedback = None  # Tuple: ("success"|"error"|"revealed", msg)
if "sound_on" not in st.session_state:
    st.session_state.sound_on = True
if "sound_event" not in st.session_state:
    st.session_state.sound_event = None
if "sound_nonce" not in st.session_
