import html
import re
import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="CONNECTING – Christmas Bible Crossword",
    page_icon="⭐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# GAME DATA (EXACT 10 CLUES & TRILINGUAL TEXTS)
# ---------------------------------------------------------------------------
CONNECTING_WORD = "BORNTOSAVE"
CONNECTING_DISPLAY = "BORN TO SAVE"

CLUES = [
    {
        "id": 1,
        "answer": "DOVES",
        "grid_answer": "DOVES",
        "length_label": "5 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:24",
        "en": "The poor family's temple offering Mary and Joseph brought for baby Jesus—proving the Word became flesh in poverty (5).",
        "hi": "मरियम और यूसुफ़ बालक यीशु के लिए मंदिर में कौन-सी भेंट लेकर आए थे, जो गरीब परिवारों के लिए निर्धारित थी और उनकी गरीबी को दर्शाती थी? (5)",
        "ta": "குழந்தை இயேசுவுக்காக மரியாளும் யோசேப்பும் ஆலயத்தில் செலுத்திய, ஏழைக் குடும்பங்களுக்காக அனுமதிக்கப்பட்ட காணிக்கை எது? (5)",
    },
    {
        "id": 2,
        "answer": "PRAISE",
        "grid_answer": "PRAISE",
        "length_label": "6 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:13",
        "en": "What the heavenly host actually gave God in Luke 2:13—contrary to every Christmas carol (6).",
        "hi": "लूका 2:13 के अनुसार स्वर्गीय सेना ने वास्तव में परमेश्वर को क्या अर्पित किया? (6)",
        "ta": "லூக்கா 2:13-ன்படி பரலோக சேனை உண்மையில் தேவனுக்குச் செலுத்தியது என்ன? (6)",
    },
    {
        "id": 3,
        "answer": "MYRRH",
        "grid_answer": "MYRRH",
        "length_label": "5 LETTERS",
        "difficulty": "EASY",
        "reference": "Matthew 2:11; John 19:39",
        "en": "The Wise Men's gift that was actually a burial spice—foreshadowing that the Word became flesh to die (5).",
        "hi": "ज्योतिषियों द्वारा दिया गया वह उपहार कौन-सा था, जिसका उपयोग शव को दफनाने से पहले तैयार करने में भी किया जाता था? (5)",
        "ta": "சாஸ்திரிகள் கொடுத்த பரிசுகளில், இறந்த உடலை அடக்கம் செய்வதற்கு முன் தயாரிக்கவும் பயன்படுத்தப்பட்ட வாசனைப்பொருள் எது? (5)",
    },
    {
        "id": 4,
        "answer": "AUGUSTUS",
        "grid_answer": "AUGUSTUS",
        "length_label": "8 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:1",
        "en": "The Roman emperor whose census unknowingly fulfilled prophecy by moving Mary and Joseph to Bethlehem (8).",
        "hi": "किस रोमी सम्राट की जनगणना के कारण मरियम और यूसुफ़ बेतलेहेम पहुँचे और इस प्रकार भविष्यवाणी पूरी हुई? (8)",
        "ta": "எந்த ரோமப் பேரரசரின் குடிமதிப்பீட்டின் காரணமாக மரியாளும் யோசேப்பும் பெத்லெகேமுக்குச் சென்றனர், இதனால் தீர்க்கதரிசனம் நிறைவேறியது? (8)",
    },
    {
        "id": 5,
        "answer": "SIMEON",
        "grid_answer": "SIMEON",
        "length_label": "6 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:25–35",
        "en": "The devout man promised by the Holy Spirit that he wouldn't die before seeing the Lord's Messiah (6).",
        "hi": "वह भक्तिमान व्यक्ति कौन था, जिसे पवित्र आत्मा ने वचन दिया था कि वह प्रभु के मसीह को देखने से पहले मृत्यु को प्राप्त नहीं होगा? (6)",
        "ta": "கர்த்தருடைய மேசியாவைக் காண்பதற்கு முன் மரிக்கமாட்டார் என்று பரிசுத்த ஆவியானவர் வாக்குத்தத்தம் அளித்த பக்தியுள்ள மனிதர் யார்? (6)",
    },
    {
        "id": 6,
        "answer": "HOUSE",
        "grid_answer": "HOUSE",
        "length_label": "5 LETTERS",
        "difficulty": "HARD",
        "reference": "Matthew 2:11",
        "en": "Where the Wise Men actually found Jesus—not a stable or a barn (5).",
        "hi": "ज्योतिषियों ने यीशु को वास्तव में कहाँ पाया था, न कि अस्तबल या पशुओं के बाड़े में? (5)",
        "ta": "சாஸ்திரிகள் இயேசுவை உண்மையில் எங்கே கண்டார்கள்? தொழுவத்திலோ மாட்டுக் கொட்டகையிலோ அல்ல. (5)",
    },
    {
        "id": 7,
        "answer": "UNNAMED",
        "grid_answer": "UNNAMED",
        "length_label": "7 LETTERS",
        "difficulty": "HARD",
        "reference": "Matthew 1:20",
        "en": "The name of the angel who appeared to Joseph in a dream (7).",
        "hi": "यूसुफ़ को सपने में दिखाई देने वाले स्वर्गदूत का नाम क्या था? (7)",
        "ta": "யோசேப்புக்குக் கனவில் தோன்றிய தூதனுடைய பெயர் என்ன? (7)",
    },
    {
        "id": 8,
        "answer": "BREAD",
        "grid_answer": "BREAD",
        "length_label": "5 LETTERS",
        "difficulty": "EASY",
        "reference": "John 6:35",
        "en": 'Bethlehem literally means "House of ___," foreshadowing Jesus calling himself the ___ of Life (5).',
        "hi": 'बेतलेहेम का अर्थ "___ का घर" है। यीशु ने स्वयं को जीवन की ___ कहा। (5)',
        "ta": 'பெத்லெகேம் என்பதன் பொருள் "___ வீடு" என்பதாகும். இயேசு தம்மை ஜீவனின் ___ என்று அழைத்தார். (5)',
    },
    {
        "id": 9,
        "answer": "FEAR NOT",
        "grid_answer": "FEARNOT",
        "length_label": "7 LETTERS (4, 3)",
        "difficulty": "EASY",
        "reference": "Luke 1:13; Luke 1:30; Matthew 1:20; Luke 2:10",
        "en": "The two-word opening line angels gave to Zechariah, Mary, Joseph, and the shepherds (4, 3).",
        "hi": "जकर्याह, मरियम, यूसुफ़ और चरवाहों को स्वर्गदूतों ने सबसे पहले कौन-से दो शब्द कहे? (4, 3)",
        "ta": "சகரியா, மரியாள், யோசேப்பு மற்றும் மேய்ப்பர்களிடம் தூதர்கள் முதலில் கூறிய இரண்டு வார்த்தைகள் என்ன? (4, 3)",
    },
    {
        "id": 10,
        "answer": "JOHN",
        "grid_answer": "JOHN",
        "length_label": "4 LETTERS",
        "difficulty": "EASY",
        "reference": "John 1:14",
        "en": 'The Gospel that declares "The Word became flesh" but skips the manger, shepherds, and wise men entirely (4).',
        "hi": 'कौन-सा सुसमाचार घोषित करता है कि "वचन देहधारी हुआ", लेकिन चरनी, चरवाहों और ज्योतिषियों की घटनाओं का वर्णन नहीं करता? (4)',
        "ta": '"வார்த்தை மாம்சமானார்" என்று அறிவிக்கும், ஆனால் முன்னணை, மேய்ப்பர்கள் மற்றும் சாஸ்திரிகளைப் பற்றிய நிகழ்வுகளைக் குறிப்பிடாத சுவிசேஷம் எது? (4)',
    },
]

CLUE_BY_ID = {c["id"]: c for c in CLUES}


# ---------------------------------------------------------------------------
# CROSSWORD PLACEMENT ALGORITHM (BACKTRACKING INTERLOCKING SOLVER)
# ---------------------------------------------------------------------------
def build_connecting_crossword(connecting_word: str, clues: list[dict]) -> dict:
    """
    Assigns each vertical (Down) clue to a column of `connecting_word`
    using backtracking so that every column's word contains the exact
    matching letter at the horizontal connecting row.
    """
    n = len(connecting_word)
    assert n == len(clues), "Connecting word length must match clue count."

    # Sort clues by fewest valid target columns first (MRV heuristic)
    # so backtracking finds a balanced placement immediately.
    used_clues = set()
    assignment: list[tuple[dict, int] | None] = [None] * n

    def pick_balanced_index(word: str, target_char: str) -> list[int]:
        indices = [i for i, ch in enumerate(word) if ch == target_char]
        # Prefer indices closest to the middle of the word for a balanced grid
        mid = (len(word) - 1) / 2.0
        indices.sort(key=lambda idx: abs(idx - mid))
        return indices

    def backtrack(col: int) -> bool:
        if col == n:
            return True
        target_char = connecting_word[col]
        for clue in clues:
            if clue["id"] in used_clues:
                continue
            word = clue["grid_answer"]
            if target_char in word:
                for idx in pick_balanced_index(word, target_char):
                    used_clues.add(clue["id"])
                    assignment[col] = (clue, idx)
                    if backtrack(col + 1):
                        return True
                    assignment[col] = None
                    used_clues.remove(clue["id"])
        return False

    if not backtrack(0):
        raise ValueError("Unable to intersect all clues with the connecting word.")

    # Compute grid bounds
    max_above = max(idx for _, idx in assignment)
    max_below = max(len(clue["grid_answer"]) - 1 - idx for clue, idx in assignment)
    total_rows = max_above + 1 + max_below
    connect_row = max_above

    # Build 2D matrix of cell metadata
    grid = [[None for _ in range(n)] for _ in range(total_rows)]
    col_by_clue_id = {}

    for col, (clue, intersect_idx) in enumerate(assignment):
        word = clue["grid_answer"]
        start_row = connect_row - intersect_idx
        col_by_clue_id[clue["id"]] = col

        # Verify intersection integrity
        assert word[intersect_idx] == connecting_word[col], "Intersection mismatch!"

        for offset, ch in enumerate(word):
            r = start_row + offset
            grid[r][col] = {
                "letter": ch,
                "clue_id": clue["id"],
                "is_connecting": (r == connect_row),
                "is_start": (offset == 0),
            }

    return {
        "rows": total_rows,
        "cols": n,
        "connect_row": connect_row,
        "grid": grid,
        "col_by_clue_id": col_by_clue_id,
    }


CROSSWORD = build_connecting_crossword(CONNECTING_WORD, CLUES)


# ---------------------------------------------------------------------------
# SESSION STATE INITIALIZATION
# ---------------------------------------------------------------------------
def init_state():
    defaults = {
        "current_clue_id": 1,
        "solved_ids": set(),
        "host_revealed_ids": set(),
        "score": 0,
        "sound_on": True,
        "feedback": None,  # ("success" | "error" | "host", message)
        "sound_trigger": None,  # ("correct" | "wrong" | "victory", nonce)
        "sound_nonce": 0,
        "victory_celebrated": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def reset_game():
    st.session_state.current_clue_id = 1
    st.session_state.solved_ids = set()
    st.session_state.host_revealed_ids = set()
    st.session_state.score = 0
    st.session_state.feedback = None
    st.session_state.sound_trigger = None
    st.session_state.victory_celebrated = False
    for c in CLUES:
        key = f"ans_input_{c['id']}"
        if key in st.session_state:
            st.session_state[key] = ""


def normalize_answer(text: str) -> str:
    return re.sub(r"[^A-Za-z]", "", text or "").upper()


def trigger_sound(kind: str):
    st.session_state.sound_nonce += 1
    st.session_state.sound_trigger = (kind, st.session_state.sound_nonce)


def select_clue(clue_id: int):
    st.session_state.current_clue_id = clue_id
    st.session_state.feedback = None


def handle_check_answer(clue: dict, user_input: str):
    if clue["id"] in st.session_state.solved_ids:
        return
    cleaned = normalize_answer(user_input)
    expected = normalize_answer(clue["grid_answer"])
    if not cleaned:
        st.session_state.feedback = ("error", "Please type your English answer first.")
        return

    if cleaned == expected:
        st.session_state.solved_ids.add(clue["id"])
        pts = {"EASY": 100, "MEDIUM": 150, "HARD": 200}.get(clue["difficulty"], 100)
        st.session_state.score += pts
        st.session_state.feedback = (
            "success",
            f"Correct! +{pts} pts — {clue['answer']} ({clue['reference']})",
        )
        if len(st.session_state.solved_ids) == len(CLUES):
            trigger_sound("victory")
        else:
            trigger_sound("correct")
    else:
        st.session_state.feedback = (
            "error",
            "Not quite! Check the letter count and try again.",
        )
        trigger_sound("wrong")


def handle_host_reveal(clue: dict):
    if clue["id"] not in st.session_state.solved_ids:
        st.session_state.solved_ids.add(clue["id"])
        st.session_state.host_revealed_ids.add(clue["id"])
        st.session_state.feedback = (
            "host",
            f"Host revealed: {clue['answer']} ({clue['reference']})",
        )
        if len(st.session_state.solved_ids) == len(CLUES):
            trigger_sound("victory")
        else:
            trigger_sound("correct")


init_state()


# ---------------------------------------------------------------------------
# WEB AUDIO SOUND EFFECTS (SELF-CONTAINED, NO EXTERNAL AUDIO FILES)
# ---------------------------------------------------------------------------
def play_sound_component():
    if not st.session_state.sound_on or not st.session_state.sound_trigger:
        return
    kind, nonce = st.session_state.sound_trigger
    st.session_state.sound_trigger = None

    js = f"""
    <script>
    (function() {{
        // Nonce: {nonce}
        try {{
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            const ctx = new AudioCtx();
            const now = ctx.currentTime;

            function tone(freq, start, dur, type='sine', vol=0.14) {{
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = type;
                osc.frequency.setValueAtTime(freq, start);
                gain.gain.setValueAtTime(vol, start);
                gain.gain.exponentialRampToValueAtTime(0.001, start + dur);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(start);
                osc.stop(start + dur);
            }}

            if ("{kind}" === "correct") {{
                tone(523.25, now, 0.14, 'triangle', 0.16);
                tone(659.25, now + 0.10, 0.16, 'triangle', 0.16);
                tone(783.99, now + 0.20, 0.28, 'triangle', 0.18);
            }} else if ("{kind}" === "wrong") {{
                tone(220.0, now, 0.16, 'sawtooth', 0.10);
                tone(185.0, now + 0.14, 0.22, 'sawtooth', 0.10);
            }} else if ("{kind}" === "victory") {{
                const notes = [523.25, 659.25, 783.99, 1046.50, 783.99, 1046.50];
                const times = [0, 0.12, 0.24, 0.38, 0.56, 0.68];
                const durs  = [0.12, 0.12, 0.14, 0.18, 0.12, 0.45];
                notes.forEach((f, i) => tone(f, now + times[i], durs[i], 'triangle', 0.18));
            }}
        }} catch (e) {{}}
    }})();
    </script>
    """
    components.html(js, height=0, width=0)


# ---------------------------------------------------------------------------
# GLOBAL FESTIVE CSS STYLING
# ---------------------------------------------------------------------------
def inject_css():
    css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800&family=Inter:wght@400;600;700&family=Noto+Sans+Devanagari:wght@400;600;700&family=Noto+Sans+Tamil:wght@400;600;700&display=swap');

:root {
    --bg-deep: #071912;
    --bg-card: #0c261b;
    --bg-panel: #102f22;
    --border-gold: rgba(245, 197, 66, 0.35);
    --gold: #f5c542;
    --gold-soft: #fde68a;
    --tile-green: #1b6b3a;
    --tile-green-hidden: #124026;
    --tile-red: #c82829;
    --tile-red-hidden: #8b1e1f;
    --text-main: #f3f7f4;
    --text-muted: #a7c4b5;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
    height: 0px;
}

.stApp {
    background: radial-gradient(circle at 20% 10%, #113826 0%, #071912 65%, #04100b 100%);
    color: var(--text-main);
    font-family: 'Inter', 'Noto Sans Devanagari', 'Noto Sans Tamil', sans-serif;
}

.block-container {
    padding-top: 0.6rem !important;
    padding-bottom: 2rem !important;
    max-width: 1320px !important;
}

/* Twinkling Christmas Lights String */
.lights-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 14px 10px 14px;
    margin-bottom: 8px;
    border-top: 2px solid rgba(255,255,255,0.14);
    overflow: hidden;
}
.bulb {
    width: 11px;
    height: 14px;
    border-radius: 50% 50% 55% 55%;
    display: inline-block;
    animation: twinkle 2.2s infinite ease-in-out alternate;
}
.bulb.r { background: #ef4444; box-shadow: 0 0 10px #ef4444; animation-delay: 0.1s; }
.bulb.y { background: #facc15; box-shadow: 0 0 10px #facc15; animation-delay: 0.5s; }
.bulb.g { background: #22c55e; box-shadow: 0 0 10px #22c55e; animation-delay: 0.9s; }
.bulb.b { background: #38bdf8; box-shadow: 0 0 10px #38bdf8; animation-delay: 1.3s; }
.bulb.o { background: #fb923c; box-shadow: 0 0 10px #fb923c; animation-delay: 1.7s; }

@keyframes twinkle {
    0% { opacity: 0.45; transform: scale(0.92); }
    100% { opacity: 1; transform: scale(1.08); }
}

/* Subtle Falling Snowflakes */
.snow-wrap {
    position: fixed;
    top: 0; left: 0; width: 100%; height: 100%;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}
.flake {
    position: absolute;
    top: -10px;
    color: rgba(255, 255, 255, 0.35);
    font-size: 12px;
    animation: snowfall linear infinite;
}
@keyframes snowfall {
    0% { transform: translateY(-10px) translateX(0px); opacity: 0; }
    15% { opacity: 0.55; }
    85% { opacity: 0.45; }
    100% { transform: translateY(100vh) translateX(25px); opacity: 0; }
}

/* Title Header Card */
.title-card {
    background: linear-gradient(135deg, rgba(16, 47, 34, 0.95), rgba(10, 32, 23, 0.95));
    border: 1.5px solid var(--border-gold);
    border-radius: 14px;
    padding: 16px 22px;
    margin-bottom: 14px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.45);
}
.game-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(1.35rem, 2.6vw, 2.15rem);
    font-weight: 800;
    color: var(--gold);
    letter-spacing: 1px;
    margin: 0;
    text-shadow: 0 2px 12px rgba(245, 197, 66, 0.35);
}
.game-subtitle {
    color: var(--text-muted);
    font-size: 0.9rem;
    margin-top: 4px;
}

/* Status Pills */
.pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
    margin-top: 10px;
}
.pill-solved {
    background: linear-gradient(135deg, #991b1b, #7f1d1d);
    border: 1px solid #f87171;
    color: #fff;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 5px 14px;
    border-radius: 999px;
}
.pill-score {
    background: linear-gradient(135deg, #854d0e, #713f12);
    border: 1px solid #facc15;
    color: #fef9c3;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 5px 14px;
    border-radius: 999px;
}

/* Panel Containers */
.panel-box {
    background: rgba(12, 38, 27, 0.92);
    border: 1.5px solid var(--border-gold);
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.4);
}
.grid-caption {
    text-align: center;
    color: var(--gold);
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.8px;
    margin-bottom: 14px;
    text-transform: uppercase;
}

/* Crossword Grid */
.cw-scroll {
    overflow-x: auto;
    padding-bottom: 6px;
}
.cw-grid {
    display: grid;
    grid-template-columns: repeat(10, minmax(30px, 44px));
    gap: 5px;
    justify-content: center;
    margin: 0 auto;
}
.cw-empty {
    width: 100%;
    aspect-ratio: 1 / 1;
}
.cw-cell {
    position: relative;
    width: 100%;
    aspect-ratio: 1 / 1;
    border-radius: 7px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: clamp(0.85rem, 1.5vw, 1.15rem);
    color: #ffffff;
    user-select: none;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.cw-cell.normal-hidden {
    background: var(--tile-green-hidden);
    border: 1.5px solid rgba(52, 211, 153, 0.35);
}
.cw-cell.normal-solved {
    background: linear-gradient(145deg, #228b4a, #155c30);
    border: 1.5px solid #4ade80;
    box-shadow: 0 3px 10px rgba(34, 197, 94, 0.28);
}
.cw-cell.connect-hidden {
    background: linear-gradient(145deg, #991b1b, #7f1d1d);
    border: 1.5px solid #f87171;
    box-shadow: 0 0 10px rgba(239, 68, 68, 0.35);
}
.cw-cell.connect-solved {
    background: linear-gradient(145deg, #dc2626, #991b1b);
    border: 2px solid #fde047;
    box-shadow: 0 0 14px rgba(239, 68, 68, 0.6);
}
.cw-cell.active-col {
    outline: 2px solid #f5c542;
    outline-offset: 1px;
    transform: scale(1.03);
    z-index: 2;
}
.cw-num {
    position: absolute;
    top: 2px;
    left: 4px;
    font-size: 0.62rem;
    font-weight: 700;
    color: #fde68a;
    line-height: 1;
}

/* Clue Panel Header */
.clue-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
}
.clue-title {
    font-family: 'Cinzel', serif;
    font-size: 1.35rem;
    font-weight: 800;
    color: var(--gold);
    margin: 0;
}
.badges {
    display: flex;
    gap: 8px;
    align-items: center;
}
.badge {
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}
.badge-easy { background: rgba(34,197,94,0.18); color: #86efac; border: 1px solid #22c55e; }
.badge-medium { background: rgba(245,158,11,0.18); color: #fcd34d; border: 1px solid #f59e0b; }
.badge-hard { background: rgba(239,68,68,0.18); color: #fca5a5; border: 1px solid #ef4444; }
.badge-len { background: rgba(255,255,255,0.08); color: #e2e8f0; border: 1px solid rgba(255,255,255,0.22); }

/* Trilingual Clue Boxes */
.lang-card {
    background: rgba(6, 22, 16, 0.85);
    border-radius: 10px;
    padding: 12px 14px;
    margin-bottom: 10px;
    border: 1px solid rgba(255,255,255,0.08);
}
.lang-en { border-left: 4px solid #f5c542; }
.lang-hi { border-left: 4px solid #f43f5e; }
.lang-ta { border-left: 4px solid #22c55e; }

.lang-label {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.7px;
    margin-bottom: 5px;
    text-transform: uppercase;
}
.lang-en .lang-label { color: #f5c542; }
.lang-hi .lang-label { color: #fb7185; }
.lang-ta .lang-label { color: #4ade80; }

.lang-text {
    font-size: 0.98rem;
    line-height: 1.55;
    color: #f8fafc;
}
.lang-hi .lang-text { font-family: 'Noto Sans Devanagari', sans-serif; font-size: 1.02rem; }
.lang-ta .lang-text { font-family: 'Noto Sans Tamil', sans-serif; font-size: 0.98rem; }

/* Answer Result Banner */
.solved-banner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    background: rgba(21, 128, 61, 0.25);
    border: 1.5px solid #4ade80;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 10px 0 14px 0;
    color: #dcfce7;
    font-weight: 700;
}
.error-banner {
    background: rgba(185, 28, 28, 0.25);
    border: 1.5px solid #f87171;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 10px 0 14px 0;
    color: #fee2e2;
    font-weight: 600;
}

/* Victory Celebration Card */
.victory-card {
    background: linear-gradient(135deg, rgba(153, 27, 27, 0.92), rgba(16, 47, 34, 0.96));
    border: 2px solid #f5c542;
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 18px;
    text-align: center;
    box-shadow: 0 0 36px rgba(245, 197, 66, 0.35);
}
.victory-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(1.4rem, 3vw, 2.2rem);
    color: #fde047;
    margin: 0 0 8px 0;
}
.victory-phrase {
    display: inline-block;
    background: #b91c1c;
    border: 2px solid #fde047;
    color: #fff;
    font-weight: 800;
    letter-spacing: 3px;
    padding: 8px 20px;
    border-radius: 999px;
    font-size: 1.15rem;
    margin: 8px 0 12px 0;
}

/* Streamlit Widget Polish */
div[data-testid="stTextInput"] input {
    background-color: #071a12 !important;
    color: #ffffff !important;
    border: 1.5px solid rgba(245, 197, 66, 0.45) !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    letter-spacing: 1px !important;
}
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
    border-radius: 8px !important;
    font-weight: 700 !important;
    transition: all 0.15s ease !important;
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# DECORATIVE LIGHTS & SNOWFALL
# ---------------------------------------------------------------------------
def render_decorations():
    colors = ["r", "y", "g", "b", "o"]
    bulbs = "".join(f'<span class="bulb {colors[i % 5]}"></span>' for i in range(28))
    st.markdown(f'<div class="lights-bar">{bulbs}</div>', unsafe_allow_html=True)

    flakes = []
    positions = [4, 11, 18, 26, 35, 44, 53, 62, 71, 80, 88, 95]
    durations = [9, 13, 11, 15, 10, 14, 12, 16, 9.5, 13.5, 11.5, 14.5]
    for i, left in enumerate(positions):
        dur = durations[i]
        delay = (i * 1.1) % 7
        flakes.append(
            f'<span class="flake" style="left:{left}%; animation-duration:{dur}s; animation-delay:{delay}s;">❄</span>'
        )
    st.markdown(f'<div class="snow-wrap">{"".join(flakes)}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# CROSSWORD GRID HTML RENDERER
# ---------------------------------------------------------------------------
def render_crossword_grid():
    solved = st.session_state.solved_ids
    active_col = CROSSWORD["col_by_clue_id"][st.session_state.current_clue_id]
    all_solved = len(solved) == len(CLUES)

    cells_html = []
    for r in range(CROSSWORD["rows"]):
        for c in range(CROSSWORD["cols"]):
            cell = CROSSWORD["grid"][r][c]
            if cell is None:
                cells_html.append('<div class="cw-empty"></div>')
                continue

            is_solved = cell["clue_id"] in solved
            is_conn = cell["is_connecting"]
            is_active = (c == active_col) and (not all_solved)

            if is_conn:
                cls = "connect-solved" if is_solved else "connect-hidden"
            else:
                cls = "normal-solved" if is_solved else "normal-hidden"

            if is_active:
                cls += " active-col"

            num_html = f'<span class="cw-num">{cell["clue_id"]}</span>' if cell["is_start"] else ""
            letter_html = html.escape(cell["letter"]) if is_solved else ""

            cells_html.append(
                f'<div class="cw-cell {cls}" title="Clue #{cell["clue_id"]} (Down)">{num_html}{letter_html}</div>'
            )

    grid_html = (
        '<div class="panel-box">'
        f'<div class="grid-caption">★ ALL ANSWERS GO VERTICALLY (DOWN) INTERSECTING "{CONNECTING_DISPLAY}" ★</div>'
        '<div class="cw-scroll">'
        f'<div class="cw-grid">{"".join(cells_html)}</div>'
        '</div>'
        '</div>'
    )
    st.markdown(grid_html, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# MAIN APP LAYOUT
# ---------------------------------------------------------------------------
inject_css()
render_decorations()

solved_count = len(st.session_state.solved_ids)
total_clues = len(CLUES)
all_solved = solved_count == total_clues

# Trigger balloons & snow once upon completing all 10 clues
if all_solved and not st.session_state.victory_celebrated:
    st.balloons()
    st.snow()
    st.session_state.victory_celebrated = True

# Top Header Bar
head_left, head_right = st.columns([3.2, 1.3])
with head_left:
    st.markdown(
        f'<div class="title-card">'
        f'<h1 class="game-title">🎄 CONNECTING – CHRISTMAS BIBLE CROSSWORD ⭐</h1>'
        f'<div class="game-subtitle">Theme: <em>"The Word Became Flesh"</em> (John 1:14) &nbsp;|&nbsp; Hidden Connecting Phrase: <strong>{CONNECTING_DISPLAY if all_solved else "• • • •  • •  • • • •"}</strong></div>'
        f'<div class="pill-row">'
        f'<span class="pill-solved">Solved: {solved_count} / {total_clues}</span>'
        f'<span class="pill-score">⭐ Score: {st.session_state.score}</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

with head_right:
    st.write("")
    c_snd, c_rst = st.columns(2)
    with c_snd:
        snd_label = "🔊 Sound: ON" if st.session_state.sound_on else "🔇 Sound: OFF"
        if st.button(snd_label, use_container_width=True):
            st.session_state.sound_on = not st.session_state.sound_on
            st.rerun()
    with c_rst:
        if st.button("↻ Reset Game", use_container_width=True):
            reset_game()
            st.rerun()

# Victory Banner (Shown when all 10 clues are solved)
if all_solved:
    st.markdown(
        f'<div class="victory-card">'
        f'<h2 class="victory-title">🌟 MERRY CHRISTMAS! PUZZLE COMPLETED! 🌟</h2>'
        f'<div class="victory-phrase">{CONNECTING_DISPLAY}</div>'
        f'<p style="color:#f1f5f9; font-size:1rem; margin:0 0 8px 0;">'
        f'All 10 clues solved! Final Score: <strong>{st.session_state.score} pts</strong> &nbsp;•&nbsp; '
        f'<em>"And the Word became flesh and dwelt among us." — John 1:14</em>'
        f'</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

# Two-Column Main Game Area
left_col, right_col = st.columns([1.15, 1.05], gap="large")

# LEFT COLUMN: CROSSWORD GRID
with left_col:
    render_crossword_grid()

# RIGHT COLUMN: SELECTED CLUE & CONTROLS
with right_col:
    clue = CLUE_BY_ID[st.session_state.current_clue_id]
    is_solved = clue["id"] in st.session_state.solved_ids
    diff_cls = f"badge-{clue['difficulty'].lower()}"

    # Clue Header + Simultaneous Trilingual Display
    clue_html = (
        '<div class="panel-box">'
        '<div class="clue-header">'
        f'<h2 class="clue-title">Clue {clue["id"]} (Down)</h2>'
        '<div class="badges">'
        f'<span class="badge {diff_cls}">{clue["difficulty"]}</span>'
        f'<span class="badge badge-len">{clue["length_label"]}</span>'
        '</div>'
        '</div>'
        '<div class="lang-card lang-en">'
        f'<div class="lang-label">CLUE #{clue["id"]} &nbsp;•&nbsp; ENGLISH</div>'
        f'<div class="lang-text">{html.escape(clue["en"])}</div>'
        '</div>'
        '<div class="lang-card lang-hi">'
        f'<div class="lang-label">क्लू #{clue["id"]} &nbsp;•&nbsp; हिंदी (HINDI)</div>'
        f'<div class="lang-text">{html.escape(clue["hi"])}</div>'
        '</div>'
        '<div class="lang-card lang-ta">'
        f'<div class="lang-label">குறிப்பு #{clue["id"]} &nbsp;•&nbsp; தமிழ் (TAMIL)</div>'
        f'<div class="lang-text">{html.escape(clue["ta"])}</div>'
        '</div>'
        '</div>'
    )
    st.markdown(clue_html, unsafe_allow_html=True)

    st.write("")

    # Answer Submission Form
    with st.form(key=f"form_clue_{clue['id']}", clear_on_submit=False):
        inp_col, btn_col = st.columns([3, 1.3])
        with inp_col:
            user_ans = st.text_input(
                "Type your answer in English:",
                value=clue["answer"] if is_solved else "",
                key=f"ans_input_{clue['id']}",
                placeholder="Type English answer here...",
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
            handle_check_answer(clue, user_ans)
            st.rerun()

    # Feedback & Biblical Reference (Shown ONLY after solved/revealed)
    if is_solved:
        tag = "Host Revealed" if clue["id"] in st.session_state.host_revealed_ids else "Answer"
        st.markdown(
            f'<div class="solved-banner">'
            f'<span>✅ {tag}: {html.escape(clue["answer"])}</span>'
            f'<span>📖 {html.escape(clue["reference"])}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
    elif st.session_state.feedback and st.session_state.feedback[0] == "error":
        st.markdown(
            f'<div class="error-banner">❌ {html.escape(st.session_state.feedback[1])}</div>',
            unsafe_allow_html=True,
        )

    # Navigation & Host Controls Row
    nav1, nav2, nav3 = st.columns([1, 1.55, 1])
    with nav1:
        if st.button("← Previous", use_container_width=True):
            prev_id = 10 if clue["id"] == 1 else clue["id"] - 1
            select_clue(prev_id)
            st.rerun()
    with nav2:
        if st.button(
            "🔓 Host Reveal / Mark Correct",
            use_container_width=True,
            disabled=is_solved,
        ):
            handle_host_reveal(clue)
            st.rerun()
    with nav3:
        if st.button("Next Clue →", use_container_width=True):
            next_id = 1 if clue["id"] == 10 else clue["id"] + 1
            select_clue(next_id)
            st.rerun()

    # Numbered Clue Navigation (1 to 10)
    st.markdown(
        '<div style="color:#a7c4b5; font-size:0.78rem; font-weight:700; margin:12px 0 6px 0; letter-spacing:0.6px;">JUMP TO CLUE</div>',
        unsafe_allow_html=True,
    )
    row1_cols = st.columns(5)
    for i in range(5):
        cid = i + 1
        solved_flag = cid in st.session_state.solved_ids
        is_curr = cid == st.session_state.current_clue_id
        label = f"✓ {cid}" if solved_flag else f"{cid}"
        with row1_cols[i]:
            if st.button(
                label,
                key=f"nav_btn_{cid}",
                type="primary" if is_curr else "secondary",
                use_container_width=True,
            ):
                select_clue(cid)
                st.rerun()

    row2_cols = st.columns(5)
    for i in range(5, 10):
        cid = i + 1
        solved_flag = cid in st.session_state.solved_ids
        is_curr = cid == st.session_state.current_clue_id
        label = f"✓ {cid}" if solved_flag else f"{cid}"
        with row2_cols[i - 5]:
            if st.button(
                label,
                key=f"nav_btn_{cid}",
                type="primary" if is_curr else "secondary",
                use_container_width=True,
            ):
                select_clue(cid)
                st.rerun()

# Play Sound Effect if triggered
play_sound_component()
