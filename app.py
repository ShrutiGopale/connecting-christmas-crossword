import time
import streamlit as st
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="BORN TO SAVE – Christmas Bible Crossword",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# CROSSWORD DATA (MATHEMATICALLY VERIFIED INTERSECTIONS FOR "BORN TO SAVE")
# -----------------------------------------------------------------------------
CLUES = [
    {
        "num": 1,
        "spine": "B",
        "answer": "BREAD",
        "intersect_idx": 0,  # B-R-E-A-D -> 1st letter (B)
        "gap_after": False,
        "reference": "John 6:35; Micah 5:2",
        "en": 'Bethlehem literally means "House of ___," foreshadowing Jesus calling himself the ___ of Life (5).',
        "hi": 'बेतलेहेम का शाब्दिक अर्थ है "___ का घर", जो यीशु के स्वयं को जीवन की ___ कहने की ओर इशारा करता है (5)',
        "ta": 'பெத்லகேம் என்பதன் நேரடிப் பொருள் "___ வீடு"—இயேசு தன்னை ஜீவ ___ என்று அழைப்பதை முன்னறிவிக்கிறது (5)',
        "why": "Everyone knows the town's name, but few remember its Hebrew meaning (Beit Lechem) or how it ties to Jesus's ministry.",
    },
    {
        "num": 2,
        "spine": "O",
        "answer": "JOHN",
        "intersect_idx": 1,  # J-O-H-N -> 2nd letter (O)
        "gap_after": False,
        "reference": "John 1:14",
        "en": 'The Gospel that declares "The Word became flesh" but skips the manger, shepherds, and wise men entirely (4).',
        "hi": 'वह सुसमाचार जो घोषित करता है कि "वचन देहधारी हुआ", लेकिन चरनी, चरवाहों और ज्योतिषियों का बिल्कुल जिक्र नहीं करता (4)',
        "ta": '"வார்த்தை மாம்சமானது" என்று அறிவிக்கும், ஆனால் முன்னணை, மேய்ப்பர்கள் மற்றும் ஞானிகளைப் பற்றி எதுவுமே குறிப்பிடாத சுவிசேஷம் (4)',
        "why": "People assume all four Gospels tell the Christmas story; Mark and John skip the birth narrative completely.",
    },
    {
        "num": 3,
        "spine": "R",
        "answer": "MYRRH",
        "intersect_idx": 2,  # M-Y-R-R-H -> 3rd letter (R)
        "gap_after": False,
        "reference": "Matthew 2:11; John 19:39",
        "en": "The Wise Men's gift that was actually a burial spice—foreshadowing that the Word became flesh to die (5).",
        "hi": "ज्योतिषियों का वह उपहार जो वास्तव में दफ़नाने का एक सुगंधित मसाला था—यह दर्शाते हुए कि वचन मरने के लिए देहधारी हुआ (5)",
        "ta": "ஞானிகள் கொண்டு வந்த பரிசுகளில் உண்மையில் அடக்கத்திற்குப் பயன்படுத்தப்படும் வாசனைப் பொருள்—வார்த்தை மரிப்பதற்காகவே மாம்சமானது என்பதை முன்னறிவிக்கிறது (5)",
        "why": 'Everyone can recite "gold, frankincense, and myrrh," but most forget that myrrh was used for embalming bodies (John 19:39).',
    },
    {
        "num": 4,
        "spine": "N",
        "answer": "ANNA",
        "intersect_idx": 2,  # A-N-N-A -> 3rd letter (N)
        "gap_after": True,   # Visual gap between BORN and TO
        "reference": "Luke 2:36–38",
        "en": "The 84-year-old prophetess in the temple who recognized baby Jesus alongside Simeon (4).",
        "hi": "मंदिर में मौजूद वह 84 वर्षीय भविष्यद्वक्तिन जिसने शिमोन के साथ बालक यीशु को पहचाना (4)",
        "ta": "தேவாலயத்தில் சிமியோனுடன் சேர்ந்து குழந்தை இயேசுவை அடையாளம் கண்ட 84 வயது தீர்க்கதரிசினி (4)",
        "why": "Simeon gets a famous song (Nunc Dimittis), while Anna's immediate evangelism in Luke 2:36–38 is rarely mentioned.",
    },
    {
        "num": 5,
        "spine": "T",
        "answer": "AUGUSTUS",
        "intersect_idx": 5,  # A-U-G-U-S-T-U-S -> 6th letter (T)
        "gap_after": False,
        "reference": "Luke 2:1–4",
        "en": "The Roman emperor whose census unknowingly fulfilled prophecy by moving Mary and Joseph to Bethlehem (8).",
        "hi": "वह रोमी सम्राट जिसकी जनगणना ने अनजाने में मरियम और यूसुफ को बेतलेहेम भेजकर भविष्यवाणी पूरी की (8)",
        "ta": "மரியாளையும் யோசேப்பையும் பெத்லகேமுக்குச் செல்ல வைத்து, அறியாமலேயே தீர்க்கதரிசனத்தை நிறைவேற்றிய குடிமதிப்பு ஆணையைப் பிறப்பித்த ரோமப் பேரரசர் (8)",
        "why": 'Herod and Pilate get all the name recognition; Caesar Augustus (Luke 2:1) is usually reduced to "the emperor."',
    },
    {
        "num": 6,
        "spine": "O",
        "answer": "HOUSE",
        "intersect_idx": 1,  # H-O-U-S-E -> 2nd letter (O)
        "gap_after": True,   # Visual gap between TO and SAVE
        "reference": "Matthew 2:11",
        "en": "Where the Wise Men actually found Jesus—not a stable or a barn (5).",
        "hi": "वह जगह जहाँ ज्योतिषियों ने वास्तव में यीशु को पाया—कोई अस्तबल या गौशाला नहीं (5)",
        "ta": "ஞானிகள் இயேசுவை உண்மையில் கண்ட இடம்—தொழுவமோ கொட்டகையோ அல்ல (5)",
        "why": "Nativity sets put the Magi at the manger, but Matthew 2:11 says they entered a house when Jesus was a young child.",
    },
    {
        "num": 7,
        "spine": "S",
        "answer": "SIMEON",
        "intersect_idx": 0,  # S-I-M-E-O-N -> 1st letter (S)
        "gap_after": False,
        "reference": "Luke 2:25–35",
        "en": "The devout man promised by the Holy Spirit that he wouldn't die before seeing the Lord's Messiah (6).",
        "hi": "वह भक्त व्यक्ति जिसे पवित्र आत्मा ने वचन दिया था कि वह प्रभु के मसीह को देखे बिना नहीं मरेगा (6)",
        "ta": "கர்த்தருடைய கிறிஸ்துவைக் காணுமுன்னே மரணமடைய மாட்டான் என்று பரிசுத்த ஆவியினால் வாக்குத்தத்தம் பெற்ற பக்தியுள்ள மனிதன் (6)",
        "why": 'He\'s a major figure in Luke 2:25–35 who physically held "the Word became flesh," yet he almost never makes it into Christmas pageants.',
    },
    {
        "num": 8,
        "spine": "A",
        "answer": "GABRIEL",
        "intersect_idx": 1,  # G-A-B-R-I-E-L -> 2nd letter (A)
        "gap_after": False,
        "reference": "Luke 1:19, 26; Matthew 1:20",
        "en": "The only angel named in the Christmas story—he appeared to Zechariah and Mary, though never to Joseph (7).",
        "hi": "क्रिसमस की कहानी में नाम से बताया गया एकमात्र स्वर्गदूत—वह जकरियाह और मरियम को दिखाई दिया, लेकिन यूसुफ को कभी नहीं (7)",
        "ta": "கிறிஸ்துமஸ் கதையில் பெயர் குறிப்பிடப்பட்ட ஒரே தேவதூதன்—இவர் சகரியாவுக்கும் மரியாளுக்கும் தோன்றினார், ஆனால் யோசேப்புக்கு ஒருபோதும் தோன்றவில்லை (7)",
        "why": "People assume Gabriel appeared to Joseph and the shepherds too, but he is only named in Luke (1:19, 26); Matthew never names Joseph's angel.",
    },
    {
        "num": 9,
        "spine": "V",
        "answer": "DOVES",
        "intersect_idx": 2,  # D-O-V-E-S -> 3rd letter (V)
        "gap_after": False,
        "reference": "Luke 2:24; Leviticus 12:8",
        "en": "The poor family's temple offering Mary and Joseph brought for baby Jesus—proving the Word became flesh in poverty (5).",
        "hi": "वह गरीब परिवार की मंदिर भेंट जो मरियम और यूसुफ बालक यीशु के लिए लाए थे—यह साबित करते हुए कि वचन गरीबी में देहधारी हुआ (5)",
        "ta": "குழந்தை இயேசுவுக்காக மரியாளும் யோசேப்பும் தேவாலயத்திற்குக் கொண்டு வந்த ஏழைக் குடும்பத்தின் காணிக்கை—வார்த்தை ஏழ்மையில் மாம்சமானது என்பதை நிரூபிக்கிறது (5)",
        "why": "Most people forget that Mary and Joseph couldn't afford a lamb, so they brought the Levitical backup offering for the poor: a pair of doves or two young pigeons (Luke 2:24).",
    },
    {
        "num": 10,
        "spine": "E",
        "answer": "PRAISE",
        "intersect_idx": 5,  # P-R-A-I-S-E -> 6th letter (E)
        "gap_after": False,
        "reference": "Luke 2:13–14",
        "en": "What the heavenly host actually gave God in Luke 2:13—contrary to every Christmas carol (6).",
        "hi": "लूका 2:13 में स्वर्गदूतों की सेना ने वास्तव में परमेश्वर को क्या दिया—हर क्रिसमस कैरल के विपरीत (6)",
        "ta": "ஒவ்வொரு கிறிஸ்துமஸ் பாடலுக்கும் மாறாக, லூக்கா 2:13-ல் பரம சேனை உண்மையில் தேவனுக்குச் செலுத்தியது என்ன? (6)",
        "why": 'The Bible says the angels were "praising God and saying," never singing.',
    },
]

# Verify intersections at startup
for _c in CLUES:
    assert _c["answer"][_c["intersect_idx"]] == _c["spine"], (
        f"Intersection mismatch for {_c['answer']} and spine {_c['spine']}"
    )

SPINE_COL = max(c["intersect_idx"] for c in CLUES)
MAX_RIGHT = max(len(c["answer"]) - 1 - c["intersect_idx"] for c in CLUES)
TOTAL_COLS = SPINE_COL + 1 + MAX_RIGHT  # 5 + 1 + 5 = 11 columns

# -----------------------------------------------------------------------------
# SESSION STATE INITIALIZATION
# -----------------------------------------------------------------------------
if "current_idx" not in st.session_state:
    st.session_state.current_idx = 0
if "solved" not in st.session_state:
    st.session_state.solved = set()
if "sound_on" not in st.session_state:
    st.session_state.sound_on = True
if "feedback" not in st.session_state:
    st.session_state.feedback = None  # tuple: (type, message)
if "reset_counter" not in st.session_state:
    st.session_state.reset_counter = 0
if "sound_trigger" not in st.session_state:
    st.session_state.sound_trigger = None  # tuple: (kind, timestamp)
if "celebrated" not in st.session_state:
    st.session_state.celebrated = False


def trigger_sound(kind: str):
    if st.session_state.sound_on:
        st.session_state.sound_trigger = (kind, time.time())


def play_sound_component():
    """Plays lightweight Web Audio tones with zero external audio files."""
    if not st.session_state.sound_on or not st.session_state.sound_trigger:
        return
    kind, ts = st.session_state.sound_trigger
    # Clear trigger immediately so unrelated reruns do not replay
    st.session_state.sound_trigger = None

    if kind == "correct":
        notes_js = "[[523.25, 0, 0.14], [659.25, 0.12, 0.14], [783.99, 0.24, 0.28]]"
    elif kind == "wrong":
        notes_js = "[[260, 0, 0.16], [210, 0.14, 0.22]]"
    elif kind == "victory":
        notes_js = (
            "[[523.25, 0, 0.14], [659.25, 0.13, 0.14], [783.99, 0.26, 0.14], "
            "[1046.5, 0.40, 0.35], [783.99, 0.56, 0.14], [1046.5, 0.70, 0.50]]"
        )
    else:
        return

    components.html(
        f"""
        <script>
        (function() {{
            try {{
                const AudioCtx = window.AudioContext || window.webkitAudioContext;
                const ctx = new AudioCtx();
                const notes = {notes_js};
                notes.forEach(([freq, delay, dur]) => {{
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.type = "triangle";
                    osc.frequency.setValueAtTime(freq, ctx.currentTime + delay);
                    gain.gain.setValueAtTime(0.001, ctx.currentTime + delay);
                    gain.gain.exponentialRampToValueAtTime(0.18, ctx.currentTime + delay + 0.02);
                    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + delay + dur);
                    osc.connect(gain);
                    gain.connect(ctx.destination);
                    osc.start(ctx.currentTime + delay);
                    osc.stop(ctx.currentTime + delay + dur + 0.02);
                }});
            }} catch (e) {{}}
        }})();
        </script>
        <!-- {ts} -->
        """,
        height=0,
    )


def reset_game():
    st.session_state.solved = set()
    st.session_state.current_idx = 0
    st.session_state.feedback = None
    st.session_state.celebrated = False
    st.session_state.reset_counter += 1


# -----------------------------------------------------------------------------
# CUSTOM CSS & FESTIVE DECORATIONS
# -----------------------------------------------------------------------------
def inject_styles():
    bulbs_html = "".join(
        f'<span class="bulb b{(i % 5) + 1}"></span>' for i in range(26)
    )
    snowflakes_html = "".join(
        f'<div class="snowflake" style="left:{(i * 5.3) % 100:.1f}%; '
        f'animation-duration:{7 + (i % 7)}s; animation-delay:{(i * 0.6) % 6:.1f}s; '
        f'font-size:{10 + (i % 10)}px;">❄</div>'
        for i in range(20)
    )

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800&family=Inter:wght@400;600;700&family=Noto+Sans+Devanagari:wght@400;600&family=Noto+Sans+Tamil:wght@400;600&display=swap');

        /* Base Dark Forest Green Background */
        .stApp {{
            background: radial-gradient(circle at top center, #113a27 0%, #092116 58%, #05140d 100%);
            color: #f4f7f2;
            font-family: 'Inter', 'Noto Sans Devanagari', 'Noto Sans Tamil', sans-serif;
        }}
        .block-container {{
            padding-top: 1.4rem !important;
            padding-bottom: 2rem !important;
            max-width: 1320px;
        }}
        header[data-testid="stHeader"] {{
            background: transparent;
        }}

        /* Christmas Lights Bar */
        .lights-bar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 4px 12px 10px 12px;
            margin-bottom: 10px;
            border-top: 2px solid #1e4b35;
            position: relative;
        }}
        .bulb {{
            width: 11px;
            height: 15px;
            border-radius: 50% 50% 45% 45%;
            display: inline-block;
            animation: twinkle 2.2s infinite ease-in-out alternate;
        }}
        .b1 {{ background: #ff5252; box-shadow: 0 0 10px #ff5252; animation-delay: 0s; }}
        .b2 {{ background: #ffd740; box-shadow: 0 0 10px #ffd740; animation-delay: 0.4s; }}
        .b3 {{ background: #40c4ff; box-shadow: 0 0 10px #40c4ff; animation-delay: 0.8s; }}
        .b4 {{ background: #69f0ae; box-shadow: 0 0 10px #69f0ae; animation-delay: 1.2s; }}
        .b5 {{ background: #ff80ab; box-shadow: 0 0 10px #ff80ab; animation-delay: 1.6s; }}

        @keyframes twinkle {{
            0% {{ opacity: 0.45; transform: scale(0.92); }}
            100% {{ opacity: 1; transform: scale(1.1); }}
        }}

        /* Subtle Snowfall */
        .snow-container {{
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }}
        .snowflake {{
            position: absolute;
            top: -10%;
            color: rgba(255, 255, 255, 0.22);
            animation-name: snowfall;
            animation-timing-function: linear;
            animation-iteration-count: infinite;
        }}
        @keyframes snowfall {{
            0% {{ transform: translateY(0) rotate(0deg); }}
            100% {{ transform: translateY(112vh) rotate(360deg); }}
        }}

        /* Header Banner */
        .hero-box {{
            background: linear-gradient(135deg, rgba(16, 56, 37, 0.94), rgba(9, 34, 22, 0.96));
            border: 1.5px solid rgba(246, 201, 79, 0.45);
            border-radius: 16px;
            padding: 16px 24px;
            margin-bottom: 16px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
            text-align: center;
        }}
        .hero-title {{
            font-family: 'Cinzel', serif;
            font-size: clamp(1.35rem, 2.6vw, 2.15rem);
            font-weight: 800;
            color: #ffd666;
            letter-spacing: 1.2px;
            margin: 0;
            text-shadow: 0 2px 12px rgba(255, 214, 102, 0.35);
        }}
        .hero-subtitle {{
            color: #b7dcc8;
            font-size: 0.95rem;
            margin-top: 4px;
            letter-spacing: 0.5px;
        }}

        /* Panels */
        .panel-card {{
            background: rgba(11, 39, 26, 0.88);
            border: 1px solid rgba(246, 201, 79, 0.30);
            border-radius: 16px;
            padding: 18px;
            box-shadow: 0 8px 26px rgba(0, 0, 0, 0.32);
        }}
        .grid-caption {{
            text-align: center;
            color: #ffd666;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 1px;
            margin-bottom: 14px;
            text-transform: uppercase;
        }}

        /* Crossword Grid */
        .cw-wrapper {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 5px;
            overflow-x: auto;
            padding: 4px 0 8px 0;
        }}
        .cw-row {{
            display: grid;
            grid-template-columns: repeat({TOTAL_COLS}, minmax(26px, 42px));
            gap: 5px;
            padding: 2px 4px;
            border-radius: 8px;
            transition: background 0.2s ease;
        }}
        .cw-row.active-row {{
            background: rgba(255, 214, 102, 0.14);
            box-shadow: 0 0 0 1.5px rgba(255, 214, 102, 0.65);
        }}
        .cw-gap {{
            height: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: rgba(255, 214, 102, 0.45);
            font-size: 0.65rem;
            letter-spacing: 4px;
        }}
        .tile {{
            aspect-ratio: 1 / 1;
            border-radius: 7px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            font-size: clamp(0.85rem, 1.5vw, 1.15rem);
            position: relative;
            user-select: none;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }}
        .tile-empty {{
            background: transparent;
        }}
        .tile-unsolved {{
            background: linear-gradient(145deg, #164b32, #0f3624);
            border: 1.5px solid #2b7a53;
            color: transparent;
        }}
        .tile-solved {{
            background: linear-gradient(145deg, #248a54, #196b3f);
            border: 1.5px solid #59d18e;
            color: #ffffff;
            box-shadow: 0 3px 10px rgba(36, 138, 84, 0.45);
        }}
        .tile-spine-unsolved {{
            background: linear-gradient(145deg, #9c1f24, #701317);
            border: 2px solid #ffd666;
            color: rgba(255, 214, 102, 0.45);
            box-shadow: 0 0 12px rgba(214, 48, 56, 0.45);
        }}
        .tile-spine-solved {{
            background: linear-gradient(145deg, #d92b32, #a31920);
            border: 2px solid #ffe082;
            color: #ffffff;
            box-shadow: 0 0 14px rgba(255, 82, 82, 0.7);
            text-shadow: 0 1px 4px rgba(0, 0, 0, 0.5);
        }}
        .clue-badge {{
            position: absolute;
            top: 2px;
            left: 3px;
            font-size: 0.58rem;
            font-weight: 700;
            color: #ffd666;
            line-height: 1;
        }}

        /* Multilingual Clue Cards */
        .clue-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 12px;
        }}
        .clue-title {{
            font-family: 'Cinzel', serif;
            font-size: 1.35rem;
            font-weight: 700;
            color: #ffd666;
        }}
        .pill {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.6px;
        }}
        .pill-len {{
            background: rgba(255, 214, 102, 0.16);
            border: 1px solid #ffd666;
            color: #ffd666;
        }}
        .pill-solved {{
            background: rgba(46, 204, 113, 0.2);
            border: 1px solid #4ade80;
            color: #86efac;
        }}
        .lang-card {{
            background: rgba(7, 26, 17, 0.78);
            border-radius: 11px;
            padding: 12px 15px;
            margin-bottom: 10px;
            border: 1px solid rgba(255, 255, 255, 0.08);
        }}
        .lang-en {{ border-left: 5px solid #ffd666; }}
        .lang-hi {{ border-left: 5px solid #ff5c8a; }}
        .lang-ta {{ border-left: 5px solid #4ade80; }}
        .lang-label {{
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 1px;
            text-transform: uppercase;
            margin-bottom: 4px;
        }}
        .label-en {{ color: #ffd666; }}
        .label-hi {{ color: #ff80ab; }}
        .label-ta {{ color: #69f0ae; }}
        .lang-text {{
            font-size: 1.02rem;
            line-height: 1.55;
            color: #f3f8f4;
        }}

        /* Solved Banner inside Clue Panel */
        .solved-box {{
            background: rgba(30, 122, 72, 0.28);
            border: 1px solid #4ade80;
            border-radius: 10px;
            padding: 10px 14px;
            margin: 10px 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }}
        .solved-ans {{
            color: #86efac;
            font-weight: 800;
            font-size: 1rem;
        }}
        .solved-ref {{
            color: #ffd666;
            font-weight: 600;
            font-size: 0.9rem;
        }}

        /* Victory Banner */
        .victory-banner {{
            background: linear-gradient(135deg, #1b4d33 0%, #6b151a 50%, #1b4d33 100%);
            border: 2px solid #ffd666;
            border-radius: 18px;
            padding: 24px 20px;
            text-align: center;
            margin-bottom: 18px;
            box-shadow: 0 0 32px rgba(255, 214, 102, 0.35);
            animation: glowPulse 2.2s infinite alternate;
        }}
        @keyframes glowPulse {{
            from {{ box-shadow: 0 0 18px rgba(255, 214, 102, 0.25); }}
            to {{ box-shadow: 0 0 36px rgba(255, 214, 102, 0.55); }}
        }}
        .victory-heading {{
            font-family: 'Cinzel', serif;
            color: #ffd666;
            font-size: clamp(1.4rem, 2.8vw, 2.2rem);
            font-weight: 800;
            margin: 0 0 6px 0;
        }}
        .victory-sub {{
            color: #ffffff;
            font-size: 1.05rem;
            font-weight: 600;
            margin-bottom: 14px;
        }}
        .victory-phrase {{
            display: inline-flex;
            flex-direction: column;
            gap: 6px;
            align-items: center;
            margin: 8px 0 10px 0;
        }}
        .victory-word {{
            display: flex;
            gap: 6px;
        }}
        .v-tile {{
            width: 36px;
            height: 36px;
            border-radius: 7px;
            background: linear-gradient(145deg, #d92b32, #9e171d);
            border: 2px solid #ffd666;
            color: #ffffff;
            font-weight: 800;
            font-size: 1.1rem;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 0 12px rgba(255, 214, 102, 0.45);
        }}

        /* Status Bar & Inputs */
        .stat-pill {{
            background: rgba(156, 31, 36, 0.85);
            border: 1.5px solid #ffd666;
            color: #ffffff;
            padding: 7px 14px;
            border-radius: 10px;
            font-weight: 700;
            text-align: center;
            font-size: 0.95rem;
        }}
        div[data-testid="stTextInput"] input {{
            background-color: #071b11 !important;
            color: #ffffff !important;
            border: 1.5px solid #2b7a53 !important;
            border-radius: 10px !important;
            font-size: 1.05rem !important;
            font-weight: 600 !important;
            letter-spacing: 1px;
        }}
        div[data-testid="stTextInput"] input:focus {{
            border-color: #ffd666 !important;
            box-shadow: 0 0 0 1px #ffd666 !important;
        }}
        .stButton > button {{
            border-radius: 10px !important;
            font-weight: 700 !important;
            border: 1px solid rgba(255, 214, 102, 0.35) !important;
            background-color: #14432d !important;
            color: #f4f7f2 !important;
            transition: all 0.18s ease !important;
        }}
        .stButton > button:hover {{
            border-color: #ffd666 !important;
            background-color: #1d5c3e !important;
            color: #ffd666 !important;
        }}
        .stButton > button[kind="primary"] {{
            background: linear-gradient(135deg, #d92b32, #a81c22) !important;
            border: 1.5px solid #ffd666 !important;
            color: #ffffff !important;
        }}
        .stButton > button[kind="primary"]:hover {{
            background: linear-gradient(135deg, #e83a41, #c2232a) !important;
            color: #ffffff !important;
        }}
        </style>

        <div class="snow-container">{snowflakes_html}</div>
        <div class="lights-bar">{bulbs_html}</div>
        """,
        unsafe_allow_html=True,
    )


def render_crossword_grid():
    """Renders the interactive BORN TO SAVE crossword grid with red vertical spine."""
    rows_html = []
    for idx, clue in enumerate(CLUES):
        is_solved = idx in st.session_state.solved
        is_active = idx == st.session_state.current_idx
        start_col = SPINE_COL - clue["intersect_idx"]
        answer = clue["answer"]

        cells = []
        for col in range(TOTAL_COLS):
            letter_pos = col - start_col
            if 0 <= letter_pos < len(answer):
                ch = answer[letter_pos]
                is_spine = col == SPINE_COL
                badge = f'<span class="clue-badge">{clue["num"]}</span>' if letter_pos == 0 else ""

                if is_spine:
                    tile_cls = "tile-spine-solved" if is_solved else "tile-spine-unsolved"
                    display_char = ch if is_solved else "★"
                else:
                    tile_cls = "tile-solved" if is_solved else "tile-unsolved"
                    display_char = ch if is_solved else ""

                cells.append(f'<div class="tile {tile_cls}">{badge}{display_char}</div>')
            else:
                cells.append('<div class="tile tile-empty"></div>')

        row_cls = "cw-row active-row" if is_active else "cw-row"
        rows_html.append(f'<div class="{row_cls}">{"".join(cells)}</div>')

        if clue["gap_after"]:
            rows_html.append('<div class="cw-gap">✦ ✦ ✦</div>')

    grid_html = f"""
    <div class="panel-card">
        <div class="grid-caption">★ All Answers Go Horizontally Intersecting the Red Spine ★</div>
        <div class="cw-wrapper">
            {"".join(rows_html)}
        </div>
    </div>
    """
    st.markdown(grid_html, unsafe_allow_html=True)


def render_victory_banner():
    """Displays the festive completion screen when all 10 clues are solved."""
    st.markdown(
        """
        <div class="victory-banner">
            <div class="victory-heading">🎉 CONGRATULATIONS! 🎄</div>
            <div class="victory-sub">YOU HAVE COMPLETED THE BORN TO SAVE CROSSWORD!</div>
            <div class="victory-phrase">
                <div class="victory-word">
                    <span class="v-tile">B</span><span class="v-tile">O</span><span class="v-tile">R</span><span class="v-tile">N</span>
                </div>
                <div class="victory-word">
                    <span class="v-tile">T</span><span class="v-tile">O</span>
                </div>
                <div class="victory-word">
                    <span class="v-tile">S</span><span class="v-tile">A</span><span class="v-tile">V</span><span class="v-tile">E</span>
                </div>
            </div>
            <div style="color:#ffe8a3; font-size:0.95rem; margin-top:8px;">
                ★ "And the Word became flesh and dwelt among us." — John 1:14 ★
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------
# MAIN APPLICATION LAYOUT
# -----------------------------------------------------------------------------
inject_styles()

# Title Banner
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">🎄 BORN TO SAVE – CHRISTMAS BIBLE CROSSWORD ⭐</div>
        <div class="hero-subtitle">Theme: "The Word Became Flesh" (John 1:14) • English • हिंदी • தமிழ்</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Top Controls & Progress Bar
solved_count = len(st.session_state.solved)
top_c1, top_c2, top_c3, top_c4 = st.columns([1.4, 1.0, 1.0, 2.6])

with top_c1:
    st.markdown(f'<div class="stat-pill">⭐ Solved: {solved_count} / 10</div>', unsafe_allow_html=True)

with top_c2:
    sound_label = "🔊 Sound: ON" if st.session_state.sound_on else "🔇 Sound: OFF"
    if st.button(sound_label, use_container_width=True):
        st.session_state.sound_on = not st.session_state.sound_on
        st.rerun()

with top_c3:
    if st.button("🔄 Reset Game", use_container_width=True):
        reset_game()
        st.rerun()

with top_c4:
    st.progress(solved_count / 10)

# Victory Screen when all 10 are solved
if solved_count == len(CLUES):
    if not st.session_state.celebrated:
        st.balloons()
        trigger_sound("victory")
        st.session_state.celebrated = True
    render_victory_banner()

st.write("")

# Two-Column Main Layout: LEFT = Crossword Grid, RIGHT = Clue & Controls
left_col, right_col = st.columns([1.12, 1.0], gap="large")

with left_col:
    render_crossword_grid()

with right_col:
    idx = st.session_state.current_idx
    clue = CLUES[idx]
    is_solved = idx in st.session_state.solved
    ans_len = len(clue["answer"])

    status_pill = (
        '<span class="pill pill-solved">✅ SOLVED</span>'
        if is_solved
        else f'<span class="pill pill-len">{ans_len} LETTERS</span>'
    )

    # Clue Header + Simultaneous English / Hindi / Tamil Cards
    st.markdown(
        f"""
        <div class="panel-card">
            <div class="clue-header">
                <div class="clue-title">Clue {clue['num']} (Across)</div>
                <div>{status_pill}</div>
            </div>
            <div class="lang-card lang-en">
                <div class="lang-label label-en">ENGLISH</div>
                <div class="lang-text">{clue['en']}</div>
            </div>
            <div class="lang-card lang-hi">
                <div class="lang-label label-hi">हिंदी (HINDI)</div>
                <div class="lang-text">{clue['hi']}</div>
            </div>
            <div class="lang-card lang-ta">
                <div class="lang-label label-ta">தமிழ் (TAMIL)</div>
                <div class="lang-text">{clue['ta']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # Answer Input Form
    with st.form(key=f"clue_form_{idx}_{st.session_state.reset_counter}", clear_on_submit=False):
        in_col, btn_col = st.columns([2.2, 1.0])
        with in_col:
            user_input = st.text_input(
                "Enter answer in English",
                value=clue["answer"] if is_solved else "",
                placeholder=f"Type {ans_len}-letter English answer...",
                disabled=is_solved,
                label_visibility="collapsed",
            )
        with btn_col:
            submitted = st.form_submit_button(
                "Check Answer",
                type="primary",
                use_container_width=True,
                disabled=is_solved,
            )

        if submitted and not is_solved:
            cleaned = "".join(user_input.strip().upper().split())
            if cleaned == clue["answer"]:
                st.session_state.solved.add(idx)
                st.session_state.feedback = (
                    "success",
                    f"Correct! '{clue['answer']}' — {clue['reference']}",
                )
                trigger_sound("correct")
                st.rerun()
            else:
                st.session_state.feedback = (
                    "error",
                    "Not quite right — give it another try!",
                )
                trigger_sound("wrong")
                st.rerun()

    # Feedback & Solved Banner
    if is_solved:
        st.markdown(
            f"""
            <div class="solved-box">
                <span class="solved-ans">✅ Answer: {clue['answer']}</span>
                <span class="solved-ref">📖 {clue['reference']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif st.session_state.feedback:
        fb_type, fb_msg = st.session_state.feedback
        if fb_type == "error":
            st.warning(f"❄️ {fb_msg}")
        elif fb_type == "success":
            st.success(f"🎄 {fb_msg}")

    # Expandable "Why People Forget It" Context
    with st.expander("💡 Why People Forget It (Biblical Context)", expanded=is_solved):
        st.write(clue["why"])
        if is_solved:
            st.caption(f"📖 Reference: {clue['reference']}")

    # Navigation & Host Reveal Controls
    nav1, nav2, nav3 = st.columns([1.0, 1.35, 1.0])
    with nav1:
        if st.button("⬅ Previous", use_container_width=True):
            st.session_state.current_idx = (idx - 1) % len(CLUES)
            st.session_state.feedback = None
            st.rerun()
    with nav2:
        if st.button(
            "🎁 Host Reveal / Mark Correct",
            use_container_width=True,
            disabled=is_solved,
        ):
            st.session_state.solved.add(idx)
            st.session_state.feedback = (
                "success",
                f"Revealed by Host: '{clue['answer']}' — {clue['reference']}",
            )
            trigger_sound("correct")
            st.rerun()
    with nav3:
        if st.button("Next Clue ➡", use_container_width=True):
            st.session_state.current_idx = (idx + 1) % len(CLUES)
            st.session_state.feedback = None
            st.rerun()

# Bottom Clue Selector Bar (1 to 10 with Checkmarks)
st.markdown("---")
st.markdown(
    '<div style="color:#ffd666; font-weight:700; font-size:0.88rem; margin-bottom:8px; letter-spacing:0.6px;">'
    "JUMP TO ANY CLUE (1–10):</div>",
    unsafe_allow_html=True,
)
selector_cols = st.columns(10)
for i, c in enumerate(CLUES):
    with selector_cols[i]:
        label = f"✓ {c['num']}" if i in st.session_state.solved else f"{c['num']}"
        btn_type = "primary" if i == st.session_state.current_idx else "secondary"
        if st.button(label, key=f"jump_{i}", type=btn_type, use_container_width=True):
            st.session_state.current_idx = i
            st.session_state.feedback = None
            st.rerun()

# Trigger Web Audio Sound (if queued)
play_sound_component()
