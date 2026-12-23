import re
import time
from typing import Dict, List, Optional, Tuple

import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="CONNECTING – Christmas Bible Crossword",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# GAME DATA (EXACT 10 CLUES & MULTILINGUAL TRANSLATIONS)
# ---------------------------------------------------------------------------
CONNECTING_WORD = "REDEMPTION"

CLUES_DATA: List[Dict] = [
    {
        "id": 1,
        "answer": "DOVES",
        "grid_answer": "DOVES",
        "length_label": "5 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:24",
        "english": (
            "The poor family's temple offering Mary and Joseph brought for baby "
            "Jesus—proving the Word became flesh in poverty (5)."
        ),
        "hindi": (
            "मरियम और यूसुफ़ बालक यीशु के लिए मंदिर में कौन-सी भेंट लेकर आए थे, "
            "जो गरीब परिवारों के लिए निर्धारित थी और उनकी गरीबी को दर्शाती थी? (5)"
        ),
        "tamil": (
            "குழந்தை இயேசுவுக்காக மரியாளும் யோசேப்பும் ஆலயத்தில் செலுத்திய, "
            "ஏழைக் குடும்பங்களுக்காக அனுமதிக்கப்பட்ட காணிக்கை எது? (5)"
        ),
    },
    {
        "id": 2,
        "answer": "PRAISE",
        "grid_answer": "PRAISE",
        "length_label": "6 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:13",
        "english": (
            "What the heavenly host actually gave God in Luke 2:13—contrary to "
            "every Christmas carol (6)."
        ),
        "hindi": (
            "लूका 2:13 के अनुसार स्वर्गीय सेना ने वास्तव में परमेश्वर को क्या अर्पित किया? (6)"
        ),
        "tamil": (
            "லூக்கா 2:13-ன்படி பரலோக சேனை உண்மையில் தேவனுக்குச் செலுத்தியது என்ன? (6)"
        ),
    },
    {
        "id": 3,
        "answer": "MYRRH",
        "grid_answer": "MYRRH",
        "length_label": "5 LETTERS",
        "difficulty": "EASY",
        "reference": "Matthew 2:11; John 19:39",
        "english": (
            "The Wise Men's gift that was actually a burial spice—foreshadowing "
            "that the Word became flesh to die (5)."
        ),
        "hindi": (
            "ज्योतिषियों द्वारा दिया गया वह उपहार कौन-सा था, जिसका उपयोग शव को "
            "दफनाने से पहले तैयार करने में भी किया जाता था? (5)"
        ),
        "tamil": (
            "சாஸ்திரிகள் கொடுத்த பரிசுகளில், இறந்த உடலை அடக்கம் செய்வதற்கு முன் "
            "தயாரிக்கவும் பயன்படுத்தப்பட்ட வாசனைப்பொருள் எது? (5)"
        ),
    },
    {
        "id": 4,
        "answer": "AUGUSTUS",
        "grid_answer": "AUGUSTUS",
        "length_label": "8 LETTERS",
        "difficulty": "HARD",
        "reference": "Luke 2:1",
        "english": (
            "The Roman emperor whose census unknowingly fulfilled prophecy by "
            "moving Mary and Joseph to Bethlehem (8)."
        ),
        "hindi": (
            "किस रोमी सम्राट की जनगणना के कारण मरियम और यूसुफ़ बेतलेहेम पहुँचे "
            "और इस प्रकार भविष्यवाणी पूरी हुई? (8)"
        ),
        "tamil": (
            "எந்த ரோமப் பேரரசரின் குடிமதிப்பீட்டின் காரணமாக மரியாளும் யோசேப்பும் "
            "பெத்லெகேமுக்குச் சென்றனர், இதனால் தீர்க்கதரிசனம் நிறைவேறியது? (8)"
        ),
    },
    {
        "id": 5,
        "answer": "SIMEON",
        "grid_answer": "SIMEON",
        "length_label": "6 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 2:25–35",
        "english": (
            "The devout man promised by the Holy Spirit that he wouldn't die "
            "before seeing the Lord's Messiah (6)."
        ),
        "hindi": (
            "वह भक्तिमान व्यक्ति कौन था, जिसे पवित्र आत्मा ने वचन दिया था कि वह "
            "प्रभु के मसीह को देखने से पहले मृत्यु को प्राप्त नहीं होगा? (6)"
        ),
        "tamil": (
            "கர்த்தருடைய மேசியாவைக் காண்பதற்கு முன் மரிக்கமாட்டார் என்று பரிசுத்த "
            "ஆவியானவர் வாக்குத்தத்தம் அளித்த பக்தியுள்ள மனிதர் யார்? (6)"
        ),
    },
    {
        "id": 6,
        "answer": "HOUSE",
        "grid_answer": "HOUSE",
        "length_label": "5 LETTERS",
        "difficulty": "EASY",
        "reference": "Matthew 2:11",
        "english": (
            "Where the Wise Men actually found Jesus—not a stable or a barn (5)."
        ),
        "hindi": (
            "ज्योतिषियों ने यीशु को वास्तव में कहाँ पाया था, न कि अस्तबल या पशुओं "
            "के बाड़े में? (5)"
        ),
        "tamil": (
            "சாஸ்திரிகள் இயேசுவை உண்மையில் எங்கே கண்டார்கள்? தொழுவத்திலோ "
            "மாட்டுக் கொட்டகையிலோ அல்ல. (5)"
        ),
    },
    {
        "id": 7,
        "answer": "UNNAMED",
        "grid_answer": "UNNAMED",
        "length_label": "7 LETTERS",
        "difficulty": "HARD",
        "reference": "Matthew 1:20",
        "english": (
            "The name of the angel who appeared to Joseph in a dream (7)."
        ),
        "hindi": (
            "यूसुफ़ को सपने में दिखाई देने वाले स्वर्गदूत का नाम क्या था? (7)"
        ),
        "tamil": (
            "யோசேப்புக்குக் கனவில் தோன்றிய தூதனுடைய பெயர் என்ன? (7)"
        ),
    },
    {
        "id": 8,
        "answer": "BREAD",
        "grid_answer": "BREAD",
        "length_label": "5 LETTERS",
        "difficulty": "EASY",
        "reference": "John 6:35",
        "english": (
            "Bethlehem literally means \"House of ___,\" foreshadowing Jesus "
            "calling himself the ___ of Life (5)."
        ),
        "hindi": (
            "बेतलेहेम का अर्थ \"___ का घर\" है। यीशु ने स्वयं को जीवन की ___ कहा। (5)"
        ),
        "tamil": (
            "பெத்லெகேம் என்பதன் பொருள் \"___ வீடு\" என்பதாகும். இயேசு தம்மை "
            "ஜீவனின் ___ என்று அழைத்தார். (5)"
        ),
    },
    {
        "id": 9,
        "answer": "FEAR NOT",
        "grid_answer": "FEARNOT",
        "length_label": "4, 3 LETTERS",
        "difficulty": "MEDIUM",
        "reference": "Luke 1:13; Luke 1:30; Matthew 1:20; Luke 2:10",
        "english": (
            "The two-word opening line angels gave to Zechariah, Mary, Joseph, "
            "and the shepherds (4, 3)."
        ),
        "hindi": (
            "जकर्याह, मरियम, यूसुफ़ और चरवाहों को स्वर्गदूतों ने सबसे पहले कौन-से "
            "दो शब्द कहे? (4, 3)"
        ),
        "tamil": (
            "சகரியா, மரியாள், யோசேப்பு மற்றும் மேய்ப்பர்களிடம் தூதர்கள் முதலில் "
            "கூறிய இரண்டு வார்த்தைகள் என்ன? (4, 3)"
        ),
    },
    {
        "id": 10,
        "answer": "JOHN",
        "grid_answer": "JOHN",
        "length_label": "4 LETTERS",
        "difficulty": "EASY",
        "reference": "John 1:14",
        "english": (
            "The Gospel that declares \"The Word became flesh\" but skips the "
            "manger, shepherds, and wise men entirely (4)."
        ),
        "hindi": (
            "कौन-सा सुसमाचार घोषित करता है कि \"वचन देहधारी हुआ\", लेकिन चरनी, "
            "चरवाहों और ज्योतिषियों की घटनाओं का वर्णन नहीं करता? (4)"
        ),
        "tamil": (
            "\"வார்த்தை மாம்சமானார்\" என்று அறிவிக்கும், ஆனால் முன்னணை, "
            "மேய்ப்பர்கள் மற்றும் சாஸ்திரிகளைப் பற்றிய நிகழ்வுகளைக் குறிப்பிடாத "
            "சுவிசேஷம் எது? (4)"
        ),
    },
]


# ---------------------------------------------------------------------------
# CROSSWORD PLACEMENT ALGORITHM
# ---------------------------------------------------------------------------
@st.cache_data
def build_crossword_grid(connecting_word: str, clues: List[Dict]) -> Dict:
    """
    Algorithmically assigns each vertical (Down) clue to a unique column of the
    horizontal connecting word using backtracking search, computes balanced
    vertical offsets, and verifies every intersecting letter.
    """
    spine = connecting_word.upper()
    num_cols = len(spine)
    used_clue_ids = set()
    assignment: List[Optional[Tuple[Dict, int]]] = [None] * num_cols

    def backtrack(col: int) -> bool:
        if col == num_cols:
            return True
        target_char = spine[col]
        for clue in clues:
            cid = clue["id"]
            if cid in used_clue_ids:
                continue
            word = clue["grid_answer"].upper()
            # Prefer a match closer to the middle of the word for a balanced silhouette
            match_indices = [i for i, ch in enumerate(word) if ch == target_char]
            match_indices.sort(key=lambda idx: abs(idx - (len(word) - 1) / 2))
            for idx in match_indices:
                used_clue_ids.add(cid)
                assignment[col] = (clue, idx)
                if backtrack(col + 1):
                    return True
                used_clue_ids.remove(cid)
                assignment[col] = None
        return False

    if not backtrack(0):
        raise ValueError(
            f"Could not place all clues to intersect '{connecting_word}'."
        )

    # Calculate grid dimensions around the horizontal spine
    spine_row = max(match_idx for _, match_idx in assignment)  # type: ignore
    max_below = max(
        len(clue["grid_answer"]) - 1 - match_idx
        for clue, match_idx in assignment  # type: ignore
    )
    num_rows = spine_row + max_below + 1

    # Populate grid cells and validate every intersection
    grid: List[List[Optional[Dict]]] = [
        [None for _ in range(num_cols)] for _ in range(num_rows)
    ]
    placements: Dict[int, Dict] = {}

    for col, item in enumerate(assignment):
        clue, match_idx = item  # type: ignore
        word = clue["grid_answer"].upper()
        start_row = spine_row - match_idx

        # Strict intersection verification
        assert word[match_idx] == spine[col], (
            f"Intersection mismatch at col {col}: {word[match_idx]} != {spine[col]}"
        )

        placements[clue["id"]] = {
            "col": col,
            "start_row": start_row,
            "match_idx": match_idx,
            "word": word,
        }

        for offset, ch in enumerate(word):
            r = start_row + offset
            grid[r][col] = {
                "char": ch,
                "clue_id": clue["id"],
                "is_spine": (r == spine_row),
                "is_start": (offset == 0),
            }

    return {
        "grid": grid,
        "num_rows": num_rows,
        "num_cols": num_cols,
        "spine_row": spine_row,
        "placements": placements,
    }


CROSSWORD = build_crossword_grid(CONNECTING_WORD, CLUES_DATA)


# ---------------------------------------------------------------------------
# SESSION STATE INITIALIZATION
# ---------------------------------------------------------------------------
def init_state() -> None:
    defaults = {
        "current_clue_idx": 0,  # 0..9 index into CLUES_DATA
        "solved_ids": set(),  # set of solved clue IDs (1..10)
        "revealed_ids": set(),  # subset solved via Host Reveal
        "score": 0,
        "sound_on": True,
        "feedback": None,  # ("success" | "error" | "info", message)
        "sound_event": None,  # ("correct" | "wrong" | "victory", nonce)
        "celebrated": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_state()


def normalize_answer(text: str) -> str:
    return re.sub(r"[^A-Za-z]", "", text).upper()


def trigger_sound(kind: str) -> None:
    if st.session_state.sound_on:
        st.session_state.sound_event = (kind, time.time())


def reset_game() -> None:
    st.session_state.current_clue_idx = 0
    st.session_state.solved_ids = set()
    st.session_state.revealed_ids = set()
    st.session_state.score = 0
    st.session_state.feedback = None
    st.session_state.sound_event = None
    st.session_state.celebrated = False
    for c in CLUES_DATA:
        key = f"ans_input_{c['id']}"
        if key in st.session_state:
            st.session_state[key] = ""


# ---------------------------------------------------------------------------
# SOUND EFFECT PLAYER (WEB AUDIO API - ZERO EXTERNAL FILES)
# ---------------------------------------------------------------------------
def render_sound_player() -> None:
    event = st.session_state.sound_event
    if not event or not st.session_state.sound_on:
        return
    kind, nonce = event
    js_script = f"""
    <script>
    // nonce: {nonce}
    (function() {{
        try {{
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            const ctx = new AudioCtx();
            const now = ctx.currentTime;

            function playTone(freq, start, dur, type='sine', vol=0.18) {{
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = type;
                osc.frequency.setValueAtTime(freq, now + start);
                gain.gain.setValueAtTime(vol, now + start);
                gain.gain.exponentialRampToValueAtTime(0.001, now + start + dur);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(now + start);
                osc.stop(now + start + dur);
            }}

            if ("{kind}" === "correct") {{
                playTone(523.25, 0.00, 0.16, 'triangle', 0.22); // C5
                playTone(659.25, 0.12, 0.16, 'triangle', 0.22); // E5
                playTone(783.99, 0.24, 0.30, 'triangle', 0.25); // G5
            }} else if ("{kind}" === "wrong") {{
                playTone(220.00, 0.00, 0.18, 'sawtooth', 0.14);
                playTone(185.00, 0.16, 0.26, 'sawtooth', 0.14);
            }} else if ("{kind}" === "victory") {{
                const notes = [523.25, 659.25, 783.99, 1046.50, 783.99, 1046.50];
                const times = [0.0, 0.14, 0.28, 0.42, 0.62, 0.78];
                notes.forEach((n, i) => playTone(n, times[i], 0.35, 'triangle', 0.24));
            }}
        }} catch (e) {{}}
    }})();
    </script>
    """
    components.html(js_script, height=0, width=0)
    # Clear so it doesn't replay on unrelated interactions
    st.session_state.sound_event = None


# ---------------------------------------------------------------------------
# FESTIVE CSS, WORKING CHRISTMAS LIGHTS & HIGHLIGHTED SNOWFALL
# ---------------------------------------------------------------------------
def inject_styles_and_decorations() -> None:
    # Build 26 twinkling Christmas light bulbs across the top
    bulb_colors = ["#ff4d4d", "#ffd166", "#2ecc71", "#38bdf8"]
    bulbs_html = "".join(
        f'<span class="bulb" style="--c:{bulb_colors[i % 4]}; --d:{(i % 4) * 0.35:.2f}s;"></span>'
        for i in range(26)
    )

    # Build 36 highlighted snowflakes with varied sizes, glow, speed & horizontal drift
    snow_chars = ["❄", "❅", "❆", "✦", "•"]
    flakes_html = []
    for i in range(36):
        left = (i * 2.85) % 100
        size = 10 + (i % 5) * 4  # 10px to 26px
        dur = 7 + (i % 7) * 2.2  # 7s to 20.2s
        delay = -(i * 0.9) % 18
        opacity = 0.55 + (i % 4) * 0.14
        char = snow_chars[i % len(snow_chars)]
        flakes_html.append(
            f'<div class="snowflake" style="left:{left:.1f}%; font-size:{size}px; '
            f'animation-duration:{dur:.1f}s; animation-delay:{delay:.1f}s; '
            f'opacity:{opacity:.2f};">{char}</div>'
        )
    snow_overlay = f'<div class="snow-container" aria-hidden="true">{"".join(flakes_html)}</div>'
    lights_bar = f'<div class="lights-strand" aria-hidden="true">{bulbs_html}</div>'

    css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;600;700&family=Noto+Sans+Tamil:wght@400;600;700&display=swap');

:root {
    --bg-dark: #051610;
    --bg-mid: #0a251a;
    --panel-bg: rgba(10, 35, 25, 0.90);
    --panel-border: rgba(244, 196, 78, 0.28);
    --gold: #f4c44e;
    --gold-bright: #ffe082;
    --tile-green: #18794e;
    --tile-green-dark: #0f3a27;
    --tile-red: #d93025;
    --tile-red-dark: #7a1c17;
}

/* Main App Background */
.stApp {
    background: radial-gradient(circle at 50% 0%, #103827 0%, #071e15 55%, #04110c 100%) !important;
    color: #f4f7f5 !important;
    font-family: 'Inter', 'Noto Sans Devanagari', 'Noto Sans Tamil', sans-serif !important;
    overflow-x: hidden;
}

/* Hide Streamlit default chrome */
header[data-testid="stHeader"] { background: transparent !important; }
#MainMenu, footer { visibility: hidden; }
.block-container {
    padding-top: 2.6rem !important;
    padding-bottom: 2rem !important;
    max-width: 1320px !important;
    position: relative;
    z-index: 2;
}

/* Working Festive Christmas String Lights */
.lights-strand {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 36px;
    display: flex;
    justify-content: space-around;
    align-items: flex-start;
    z-index: 9999;
    pointer-events: none;
    border-top: 3px solid #163325;
    background: linear-gradient(180deg, rgba(4,17,12,0.85) 0%, rgba(4,17,12,0) 100%);
}
.bulb {
    position: relative;
    width: 12px;
    height: 18px;
    margin-top: 4px;
    border-radius: 50% 50% 50% 50% / 38% 38% 62% 62%;
    background: var(--c);
    box-shadow: 0 0 10px var(--c), 0 0 22px var(--c);
    animation: twinkle 1.8s infinite ease-in-out var(--d);
}
.bulb::before {
    content: "";
    position: absolute;
    top: -5px;
    left: 3px;
    width: 6px;
    height: 6px;
    background: #243b30;
    border-radius: 2px;
}
@keyframes twinkle {
    0%, 100% { opacity: 1; transform: scale(1.06); filter: brightness(1.25); }
    50% { opacity: 0.42; transform: scale(0.92); filter: brightness(0.75); }
}

/* Highlighted Snowfall Overlay */
.snow-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 9998;
    overflow: hidden;
}
.snowflake {
    position: absolute;
    top: -10vh;
    color: #ffffff;
    text-shadow: 0 0 8px rgba(255, 255, 255, 0.95), 0 0 16px rgba(173, 216, 255, 0.85);
    user-select: none;
    animation-name: snowfall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}
@keyframes snowfall {
    0% { transform: translateY(0vh) translateX(0px) rotate(0deg); }
    25% { transform: translateY(28vh) translateX(18px) rotate(90deg); }
    50% { transform: translateY(56vh) translateX(-14px) rotate(180deg); }
    75% { transform: translateY(84vh) translateX(16px) rotate(270deg); }
    100% { transform: translateY(112vh) translateX(-8px) rotate(360deg); }
}

/* Header Card */
.hero-header {
    background: linear-gradient(135deg, rgba(14, 46, 33, 0.95), rgba(8, 28, 20, 0.95));
    border: 1px solid var(--panel-border);
    border-radius: 16px;
    padding: 16px 24px 12px 24px;
    margin-bottom: 14px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
}
.hero-title {
    font-family: 'Cinzel', serif !important;
    font-size: clamp(1.35rem, 2.6vw, 2.15rem);
    font-weight: 800;
    color: var(--gold);
    letter-spacing: 1.5px;
    text-shadow: 0 2px 12px rgba(244, 196, 78, 0.35);
    margin: 0;
}
.hero-subtitle {
    color: #b7d3c4;
    font-size: 0.92rem;
    margin-top: 4px;
}

/* Status Pills */
.status-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
    margin-top: 8px;
}
.pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 700;
    border: 1px solid rgba(255,255,255,0.16);
}
.pill-solved {
    background: linear-gradient(90deg, #9b2226, #c92a2a);
    color: #fff;
    border-color: rgba(255, 190, 118, 0.45);
}
.pill-score {
    background: rgba(244, 196, 78, 0.16);
    color: var(--gold-bright);
    border-color: rgba(244, 196, 78, 0.45);
}

/* Panels */
.panel-box {
    background: var(--panel-bg);
    border: 1px solid var(--panel-border);
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.42);
}

/* Crossword Grid */
.grid-banner {
    text-align: center;
    color: var(--gold);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1.1px;
    margin-bottom: 14px;
    text-transform: uppercase;
}
.cw-wrapper {
    width: 100%;
    overflow-x: auto;
    display: flex;
    justify-content: center;
    padding: 6px 0 10px 0;
}
.cw-table {
    border-collapse: separate;
    border-spacing: 5px;
    margin: 0 auto;
}
.cw-empty {
    width: 42px;
    height: 42px;
    background: transparent;
    border: none;
}
.cw-cell {
    width: 42px;
    height: 42px;
    border-radius: 7px;
    text-align: center;
    vertical-align: middle;
    position: relative;
    font-weight: 800;
    font-size: 1.12rem;
    color: #ffffff;
    transition: all 0.25s ease;
    box-sizing: border-box;
}
.cw-cell-hidden {
    background: var(--tile-green-dark);
    border: 1.5px solid rgba(56, 176, 110, 0.42);
    color: transparent;
}
.cw-cell-solved {
    background: linear-gradient(145deg, #219653, #156d3d);
    border: 1.5px solid #4ade80;
    box-shadow: 0 3px 10px rgba(33, 150, 83, 0.42);
}
.cw-cell-spine-hidden {
    background: linear-gradient(145deg, #991b1b, #7f1d1d);
    border: 2px solid #f87171;
    box-shadow: 0 0 12px rgba(239, 68, 68, 0.45);
    color: rgba(255, 255, 255, 0.25);
}
.cw-cell-spine-solved {
    background: linear-gradient(145deg, #ef4444, #b91c1c);
    border: 2px solid #fca5a5;
    box-shadow: 0 0 16px rgba(239, 68, 68, 0.75);
    color: #ffffff;
}
.cw-cell-active {
    outline: 2.5px solid var(--gold) !important;
    outline-offset: 1px;
    box-shadow: 0 0 14px rgba(244, 196, 78, 0.6) !important;
}
.cw-num {
    position: absolute;
    top: 2px;
    left: 4px;
    font-size: 0.62rem;
    font-weight: 700;
    color: var(--gold-bright);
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
.clue-heading {
    font-family: 'Cinzel', serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--gold);
    margin: 0;
}
.badge-group {
    display: flex;
    gap: 8px;
    align-items: center;
}
.meta-badge {
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.6px;
}
.diff-easy { background: rgba(46, 204, 113, 0.18); color: #4ade80; border: 1px solid #4ade80; }
.diff-medium { background: rgba(244, 196, 78, 0.18); color: #fcd34d; border: 1px solid #fcd34d; }
.diff-hard { background: rgba(248, 113, 113, 0.18); color: #fca5a5; border: 1px solid #f87171; }
.len-badge { background: rgba(255, 255, 255, 0.08); color: #d8ece1; border: 1px solid rgba(255, 255, 255, 0.2); }

/* Multilingual Clue Cards */
.lang-card {
    background: rgba(5, 22, 16, 0.72);
    border-radius: 10px;
    padding: 12px 15px;
    margin-bottom: 11px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    line-height: 1.55;
}
.lang-en { border-left: 4px solid #f4c44e; }
.lang-hi { border-left: 4px solid #ff6b81; font-family: 'Noto Sans Devanagari', sans-serif; }
.lang-ta { border-left: 4px solid #2ecc71; font-family: 'Noto Sans Tamil', sans-serif; }

.lang-label {
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.9px;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.label-en { color: #f4c44e; }
.label-hi { color: #ff6b81; }
.label-ta { color: #4ade80; }
.lang-text {
    font-size: 0.98rem;
    color: #f3f8f5;
    margin: 0;
}

/* Solved Answer Banner */
.solved-banner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    background: rgba(24, 121, 78, 0.28);
    border: 1px solid #4ade80;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 10px 0 14px 0;
    color: #dcfce7;
    font-weight: 700;
}
.ref-chip {
    background: rgba(5, 22, 16, 0.85);
    color: var(--gold-bright);
    border: 1px solid rgba(244, 196, 78, 0.5);
    padding: 3px 10px;
    border-radius: 8px;
    font-size: 0.82rem;
}

/* Victory Celebration Card */
.victory-card {
    background: linear-gradient(135deg, rgba(185, 28, 28, 0.92), rgba(21, 109, 61, 0.92));
    border: 2px solid var(--gold);
    border-radius: 18px;
    padding: 24px;
    text-align: center;
    margin-bottom: 18px;
    box-shadow: 0 0 35px rgba(244, 196, 78, 0.4);
}
.victory-card h2 {
    font-family: 'Cinzel', serif;
    color: var(--gold-bright);
    margin: 0 0 8px 0;
}

/* Streamlit Input & Button Styling */
div[data-testid="stTextInput"] input {
    background-color: #061b13 !important;
    color: #ffffff !important;
    border: 1.5px solid rgba(244, 196, 78, 0.45) !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
}
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
    border-radius: 9px !important;
    font-weight: 700 !important;
    transition: transform 0.15s ease, filter 0.15s ease !important;
}
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
    transform: translateY(-1px);
    filter: brightness(1.1);
}

/* Responsive Mobile Tweaks */
@media (max-width: 768px) {
    .cw-cell, .cw-empty { width: 30px; height: 30px; font-size: 0.88rem; }
    .cw-table { border-spacing: 3px; }
    .cw-num { font-size: 0.52rem; }
    .hero-header { padding: 12px 14px; }
}
</style>
"""
    st.markdown(css + lights_bar + snow_overlay, unsafe_allow_html=True)


inject_styles_and_decorations()


# ---------------------------------------------------------------------------
# GRID HTML RENDERER
# ---------------------------------------------------------------------------
def render_crossword_html(active_clue_id: int) -> str:
    grid = CROSSWORD["grid"]
    solved = st.session_state.solved_ids

    rows_html = []
    for row in grid:
        cells_html = []
        for cell in row:
            if cell is None:
                cells_html.append('<td class="cw-empty"></td>')
                continue

            cid = cell["clue_id"]
            is_solved = cid in solved
            is_spine = cell["is_spine"]
            is_active = cid == active_clue_id

            if is_spine:
                cls = "cw-cell cw-cell-spine-solved" if is_solved else "cw-cell cw-cell-spine-hidden"
            else:
                cls = "cw-cell cw-cell-solved" if is_solved else "cw-cell cw-cell-hidden"

            if is_active:
                cls += " cw-cell-active"

            num_html = f'<span class="cw-num">{cid}</span>' if cell["is_start"] else ""
            letter = cell["char"] if is_solved else ("•" if is_spine else "")
            cells_html.append(f'<td class="{cls}">{num_html}{letter}</td>')

        rows_html.append(f"<tr>{''.join(cells_html)}</tr>")

    return (
        '<div class="panel-box">'
        f'<div class="grid-banner">★ ALL ANSWERS GO VERTICALLY (DOWN) INTERSECTING {CONNECTING_WORD} ★</div>'
        f'<div class="cw-wrapper"><table class="cw-table">{"".join(rows_html)}</table></div>'
        "</div>"
    )


# ---------------------------------------------------------------------------
# HEADER & TOP CONTROLS
# ---------------------------------------------------------------------------
solved_count = len(st.session_state.solved_ids)
total_clues = len(CLUES_DATA)

st.markdown(
    f"""
<div class="hero-header">
  <div class="hero-title">🎄 CONNECTING – CHRISTMAS BIBLE CROSSWORD ⭐</div>
  <div class="hero-subtitle">Theme: <em>"The Word Became Flesh" (John 1:14)</em> &nbsp;|&nbsp; Hidden Connecting Word: <strong>{CONNECTING_WORD if solved_count == total_clues else "• " * len(CONNECTING_WORD)}</strong></div>
  <div class="status-row">
    <span class="pill-badge pill-solved">✅ Solved: {solved_count} / {total_clues}</span>
    <span class="pill-badge pill-score">⭐ Score: {st.session_state.score} pts</span>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

ctrl1, ctrl2, ctrl3 = st.columns([1.4, 1.4, 6])
with ctrl1:
    sound_label = "🔊 Sound: ON" if st.session_state.sound_on else "🔇 Sound: OFF"
    if st.button(sound_label, use_container_width=True):
        st.session_state.sound_on = not st.session_state.sound_on
        st.rerun()
with ctrl2:
    if st.button("↻ Reset Game", use_container_width=True):
        reset_game()
        st.rerun()

# ---------------------------------------------------------------------------
# FINAL VICTORY CELEBRATION SCREEN (10/10 SOLVED)
# ---------------------------------------------------------------------------
if solved_count == total_clues:
    if not st.session_state.celebrated:
        st.balloons()
        st.snow()
        trigger_sound("victory")
        st.session_state.celebrated = True

    st.markdown(
        f"""
<div class="victory-card">
  <h2>🌟 MERRY CHRISTMAS! CROSSWORD COMPLETED! 🌟</h2>
  <p style="font-size:1.08rem; margin:6px 0;">
    You uncovered all 10 biblical clues and revealed the connecting word:
    <strong style="color:#ffe082; letter-spacing:2px; font-size:1.25rem;"> {CONNECTING_WORD} </strong>
  </p>
  <p style="font-size:0.95rem; opacity:0.95; margin:4px 0;">
    Final Score: <strong>{st.session_state.score} pts</strong> &nbsp;•&nbsp;
    <em>"And the Word became flesh and dwelt among us." — John 1:14</em>
  </p>
</div>
""",
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# TWO-COLUMN MAIN INTERFACE
# ---------------------------------------------------------------------------
current_clue = CLUES_DATA[st.session_state.current_clue_idx]
clue_id = current_clue["id"]
is_current_solved = clue_id in st.session_state.solved_ids

left_col, right_col = st.columns([1.18, 1.0], gap="large")

# LEFT COLUMN: INTERACTIVE CROSSWORD GRID
with left_col:
    st.markdown(render_crossword_html(clue_id), unsafe_allow_html=True)

# RIGHT COLUMN: MULTILINGUAL CLUE & ANSWER PANEL
with right_col:
    diff_cls = f"diff-{current_clue['difficulty'].lower()}"

    st.markdown(
        f"""
<div class="panel-box">
  <div class="clue-header">
    <h3 class="clue-heading">Clue {clue_id} (Down)</h3>
    <div class="badge-group">
      <span class="meta-badge {diff_cls}">{current_clue['difficulty']}</span>
      <span class="meta-badge len-badge">{current_clue['length_label']}</span>
    </div>
  </div>

  <div class="lang-card lang-en">
    <div class="lang-label label-en">ENGLISH &nbsp;•&nbsp; CLUE #{clue_id}</div>
    <p class="lang-text">{current_clue['english']}</p>
  </div>

  <div class="lang-card lang-hi">
    <div class="lang-label label-hi">हिंदी (HINDI) &nbsp;•&nbsp; संकेत #{clue_id}</div>
    <p class="lang-text">{current_clue['hindi']}</p>
  </div>

  <div class="lang-card lang-ta">
    <div class="lang-label label-ta">தமிழ் (TAMIL) &nbsp;•&nbsp; குறிப்பு #{clue_id}</div>
    <p class="lang-text">{current_clue['tamil']}</p>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.write("")  # subtle vertical spacing

    # ANSWER INPUT FORM
    with st.form(key=f"answer_form_{clue_id}", clear_on_submit=False):
        inp_col, btn_col = st.columns([2.4, 1.1])
        with inp_col:
            user_input = st.text_input(
                "Type English Answer",
                value=current_clue["answer"] if is_current_solved else "",
                placeholder="Enter English answer...",
                disabled=is_current_solved,
                label_visibility="collapsed",
                key=f"ans_input_{clue_id}",
            )
        with btn_col:
            submitted = st.form_submit_button(
                "Check Answer",
                type="primary",
                disabled=is_current_solved,
                use_container_width=True,
            )

    if submitted and not is_current_solved:
        cleaned_user = normalize_answer(user_input)
        cleaned_target = normalize_answer(current_clue["grid_answer"])
        if cleaned_user == cleaned_target:
            st.session_state.solved_ids.add(clue_id)
            st.session_state.score += 100
            st.session_state.feedback = (
                "success",
                f"Correct! '{current_clue['answer']}' revealed on the grid (+100 pts).",
            )
            trigger_sound("correct")
            st.rerun()
        else:
            st.session_state.feedback = (
                "error",
                "Not quite! Check the letter count and try again.",
            )
            trigger_sound("wrong")
            st.rerun()

    # FEEDBACK & BIBLICAL REFERENCE (ONLY WHEN SOLVED / REVEALED)
    if is_current_solved:
        tag = "Host Revealed" if clue_id in st.session_state.revealed_ids else "Solved"
        st.markdown(
            f"""
<div class="solved-banner">
  <span>✅ Answer: {current_clue['answer']} ({tag})</span>
  <span class="ref-chip">📖 {current_clue['reference']}</span>
</div>
""",
            unsafe_allow_html=True,
        )
    elif st.session_state.feedback:
        ftype, fmsg = st.session_state.feedback
        if ftype == "error":
            st.error(f"❄️ {fmsg}")
        elif ftype == "success":
            st.success(f"⭐ {fmsg}")

    # NAVIGATION & HOST CONTROLS
    nav1, nav2, nav3 = st.columns([1, 1.55, 1])
    with nav1:
        if st.button("← Previous", use_container_width=True):
            st.session_state.current_clue_idx = (
                st.session_state.current_clue_idx - 1
            ) % total_clues
            st.session_state.feedback = None
            st.rerun()
    with nav2:
        if st.button(
            "💡 Host Reveal / Mark Correct",
            disabled=is_current_solved,
            use_container_width=True,
        ):
            st.session_state.solved_ids.add(clue_id)
            st.session_state.revealed_ids.add(clue_id)
            st.session_state.score += 50
            st.session_state.feedback = None
            trigger_sound("correct")
            st.rerun()
    with nav3:
        if st.button("Next Clue →", use_container_width=True):
            st.session_state.current_clue_idx = (
                st.session_state.current_clue_idx + 1
            ) % total_clues
            st.session_state.feedback = None
            st.rerun()

    # NUMBERED CLUE NAVIGATION BAR (1 TO 10)
    st.markdown(
        "<div style='margin-top:12px; margin-bottom:6px; font-size:0.78rem; color:#9fc7b3; font-weight:700;'>JUMP TO CLUE:</div>",
        unsafe_allow_html=True,
    )
    num_cols = st.columns(10)
    for idx, c in enumerate(CLUES_DATA):
        cid = c["id"]
        done = cid in st.session_state.solved_ids
        is_sel = idx == st.session_state.current_clue_idx
        label = f"✓{cid}" if done else str(cid)
        btn_type = "primary" if is_sel else "secondary"
        with num_cols[idx]:
            if st.button(label, key=f"jump_{cid}", type=btn_type, use_container_width=True):
                st.session_state.current_clue_idx = idx
                st.session_state.feedback = None
                st.rerun()

# Render sound effect iframe if triggered
render_sound_player()
