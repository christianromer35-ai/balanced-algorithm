
import streamlit as st

st.set_page_config(
    page_title="Balanced Algorithm",
    page_icon="📱",
    layout="wide"
)

st.title("📱 Balanced Algorithm")
st.subheader("Du bestemmer, hvad der kommer i dit feed.")

st.write(
    "Vælg hvilke kategorier du vil se, og bestem "
    "selv hvor højt algoritmen skal prioritere dem."
)

# -----------------------------
# SIDEBAR: BRUGERENS INDSTILLINGER
# -----------------------------

st.sidebar.title("⚙️ Tilpas din algoritme")
st.sidebar.write("Vælg dine kategorier og prioritér dem:")

categories = [
    "Indhold fra venner",
    "Sport",
    "Nyheder",
    "Beauty",
    "Dyr",
    "Mad",
    "Musik",
    "Gaming",
    "Rejser",
    "Læring"
]

selected_categories = []
weights = {}

for category in categories:

    checked = st.sidebar.checkbox(
        category,
        value=True,
        key=f"check_{category}"
    )

    if checked:

        selected_categories.append(category)

        weights[category] = st.sidebar.slider(
            f"Prioritering af {category}",
            1,
            100,
            50,
            key=f"slider_{category}"
        )

st.sidebar.divider()

repetition = st.sidebar.slider(
    "Undgå gentagelser",
    0,
    100,
    70
)

# -----------------------------
# OPSLAG TIL FEED
# -----------------------------

posts = [
    {
        "title": "En dag med vennerne",
        "description": "Billeder fra en hyggelig dag med vennerne.",
        "category": "Indhold fra venner",
        "repeat": 10
    },
    {
        "title": "De største sportsnyheder",
        "description": "De seneste nyheder fra sportsverdenen.",
        "category": "Sport",
        "repeat": 20
    },
    {
        "title": "Hvad sker der i verden?",
        "description": "En kort opdatering om aktuelle begivenheder.",
        "category": "Nyheder",
        "repeat": 15
    },
    {
        "title": "Beauty inspiration",
        "description": "Tips, trends og inspiration inden for beauty.",
        "category": "Beauty",
        "repeat": 30
    },
    {
        "title": "Søde dyr",
        "description": "Sjove videoer og billeder af forskellige dyr.",
        "category": "Dyr",
        "repeat": 5
    },
    {
        "title": "Mad du skal prøve",
        "description": "En ny opskrift og inspiration til madlavning.",
        "category": "Mad",
        "repeat": 15
    },
    {
        "title": "Ny musik",
        "description": "Oplev nye kunstnere og musikgenrer.",
        "category": "Musik",
        "repeat": 25
    },
    {
        "title": "Gaming highlights",
        "description": "Sjove øjeblikke og spændende gaming-videoer.",
        "category": "Gaming",
        "repeat": 80
    },
    {
        "title": "Rejs ud i verden",
        "description": "Se spændende destinationer og rejseoplevelser.",
        "category": "Rejser",
        "repeat": 10
    },
    {
        "title": "Lær noget nyt",
        "description": "Interessant viden og nye ting at lære.",
        "category": "Læring",
        "repeat": 5
    },
    {
        "title": "Endnu en gaming-video",
        "description": "Mere indhold fra gamingverdenen.",
        "category": "Gaming",
        "repeat": 100
    },
    {
        "title": "En weekend med vennerne",
        "description": "Videoer fra en sjov weekend med vennerne.",
        "category": "Indhold fra venner",
        "repeat": 20
    },
    {
        "title": "Nye rejsemål",
        "description": "Oplev steder, du måske aldrig har besøgt.",
        "category": "Rejser",
        "repeat": 15
    },
    {
        "title": "Sport og træning",
        "description": "Inspiration og tips til sport og træning.",
        "category": "Sport",
        "repeat": 40
    },
    {
        "title": "En spændende dokumentar",
        "description": "Lær mere om verden omkring dig.",
        "category": "Læring",
        "repeat": 10
    },
    {
        "title": "Den perfekte aftensmad",
        "description": "En nem og lækker opskrift.",
        "category": "Mad",
        "repeat": 20
    },
    {
        "title": "Dagens musik",
        "description": "En playliste med nye musikoplevelser.",
        "category": "Musik",
        "repeat": 60
    },
    {
        "title": "De seneste trends",
        "description": "Nye trends og inspiration inden for beauty.",
        "category": "Beauty",
        "repeat": 50
    },
    {
        "title": "Verdens vilde dyr",
        "description": "Spændende videoer fra dyrenes verden.",
        "category": "Dyr",
        "repeat": 10
    },
    {
        "title": "Dagens nyheder",
        "description": "En opdatering på, hvad der sker i verden.",
        "category": "Nyheder",
        "repeat": 30
    }
]

# -----------------------------
# ALGORITMEN
# -----------------------------

def calculate_score(post):

    category_priority = weights[post["category"]]

    repetition_penalty = (
        post["repeat"] * (repetition / 100)
    )

    final_score = category_priority - repetition_penalty

    return final_score


# Filtrer opslag efter valgte kategorier

filtered_posts = [
    post for post in posts
    if post["category"] in selected_categories
]

# Beregn score for hvert opslag

for post in filtered_posts:
    post["score"] = calculate_score(post)

# Sortér opslagene efter score

sorted_posts = sorted(
    filtered_posts,
    key=lambda post: post["score"],
    reverse=True
)

# -----------------------------
# VIS FEED
# -----------------------------

st.divider()

st.header("Dit personlige feed")

st.write(
    "Her kan du se, hvilke opslag algoritmen "
    "prioriterer højest ud fra dine valg."
)

if len(sorted_posts) == 0:

    st.info(
        "Du har ikke valgt nogen kategorier. "
        "Vælg mindst én kategori for at se dit feed."
    )

else:

    for index, post in enumerate(sorted_posts):

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:
                st.subheader(post["title"])
                st.write(post["description"])
                st.caption("Kategori: " + post["category"])

            with col2:
                st.metric(
                    "Algoritme-score",
                    f"{post['score']:.1f}"
                )

st.divider()

# -----------------------------
# FORKLARING AF ALGORITMEN
# -----------------------------

with st.expander("Hvordan fungerer algoritmen?"):

    st.write("""
    Algoritmen fungerer ud fra tre faktorer:

    1. **Valgte kategorier:** Brugeren bestemmer,
    hvilke kategorier der må vises i feedet.

    2. **Prioritering:** Brugeren bestemmer,
    hvor højt hver valgt kategori skal prioriteres.

    3. **Gentagelser:** Algoritmen nedprioriterer
    opslag, der minder om indhold, brugeren allerede har set.

    Opslag fra fravalgte kategorier bliver aldrig vist.

    De resterende opslag får en score ud fra deres
    kategoriers prioritering og gentagelsesniveau.

    Dette er en forenklet model af en alternativ
    anbefalingsalgoritme. Det er ikke en faktisk
    algoritme fra TikTok eller Instagram.
    """)

st.caption(
    "Balanced Algorithm – En prototype til at undersøge "
    "brugerindflydelse og sociale mediers anbefalingssystemer."
)
