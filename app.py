import streamlit as st
import pandas as pd
import plotly.express as px

from recommender import get_recommendations


# ============================================
# 1. PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Cosmic Atlas",
    page_icon="🌌",
    layout="wide"
)


# ============================================
# 2. LOAD ASTRONOMY DATA
# ============================================

@st.cache_data
def load_objects():
    return pd.read_csv("data/objects.csv")


objects = load_objects()


# ============================================
# 3. COLLECTION DATA
# ============================================

collections = {
    "Galaxies Beyond the Milky Way": {
        "description": (
            "Explore distant galaxies, from nearby spirals "
            "to enormous elliptical galaxies."
        ),
        "objects": [
            "OBJ004", "OBJ005", "OBJ010", "OBJ011",
            "OBJ012", "OBJ013", "OBJ014"
        ]
    },

    "Stellar Nurseries": {
        "description": (
            "Discover nebulae: vast clouds of gas and dust "
            "associated with star formation."
        ),
        "objects": [
            "OBJ006", "OBJ015", "OBJ016", "OBJ019"
        ]
    },

    "The Life of Stars": {
        "description": (
            "Explore stars with different characteristics "
            "and stages of stellar evolution."
        ),
        "objects": [
            "OBJ002", "OBJ003", "OBJ020", "OBJ021",
            "OBJ022", "OBJ023", "OBJ024"
        ]
    },

    "Worlds Beyond Our Solar System": {
        "description": (
            "Discover exoplanets orbiting stars "
            "beyond our Solar System."
        ),
        "objects": [
            "OBJ008", "OBJ009", "OBJ025", "OBJ026",
            "OBJ027", "OBJ028", "OBJ029", "OBJ030"
        ]
    }
}


# ============================================
# 4. VISUAL STYLING
# ============================================

st.markdown("""
    

<style>


    [data-testid="stSidebar"] div[role="radiogroup"] {
        gap: 8px;
    }
    
    [data-testid="stSidebar"] div[role="radiogroup"] label {
        background-color: #2457A6;
        border: 1px solid #4685E5;
        border-radius: 8px;
        padding: 10px 12px;
        color: white;
        font-weight: 600;
        transition: background-color 0.2s ease;
    }
    
    
    [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background-color: #306CC2;
        border-color: #70A5F5;
    }



    div[data-testid="stRadio"] div[role="radiogroup"] label {
        background-color: #2457A6;
        border: 1px solid #4685E5;
        border-radius: 8px;
        padding: 10px 12px;
        color: white;
        transition: background-color 0.2s ease;
    }
    
    
    div[data-testid="stRadio"] div[role="radiogroup"] label:hover {
        background-color: #306CC2;
        border-color: #70A5F5;
    }



    [data-testid="stSidebar"] [data-testid="stHeading"] h1 {
        background-color: #2457A6;
        border: 1px solid #4685E5;
        border-radius: 8px;
        padding: 10px 12px;
        color: white;
        font-weight: 700;
    }
    
    
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        background-color: #2457A6;
        border: 1px solid #4685E5;
        border-radius: 8px;
        padding: 10px 12px;
        color: white;
    }

    .stApp {
        background-color: #0B1024;
        color: #E7EAFB;
    }

    [data-testid="stSidebar"] {
        background-color: #111A35;
    }

    h1, h2, h3 {
        color: #E7EAFB;
    }

    .stButton button {
        background-color: #26365C;
        color: white;
        border: 1px solid #465B89;
        border-radius: 8px;
    }

    .stButton button:hover {
        background-color: #354B78;
        color: white;
        border-color: #718BC1;
    }

    [data-testid="stMetric"] {
        background-color: #141F3D;
        padding: 16px;
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================
# 5. SIDEBAR NAVIGATION
# ============================================

st.sidebar.title("🌌 Cosmic Atlas")
st.sidebar.markdown(
    """
    <div style="
        text-align: center;
        padding: 12px 0 4px 0;
        color: #AAB8D0;
        font-size: 12px;
        border-top: 1px solid #26365C;
        margin-top: 15px;
    ">
        Cosmic Atlas • Version 1.0
    </div>
    """,
    unsafe_allow_html=True
)
st.sidebar.caption("Your personal universe explorer")

navigation = [
    "Home",
    "Explore the Sky",
    "For You",
    "Collections",
    "Learn",
    "Exoplanet Pattern Lab",
    "Sources & Methods"
]


# Initialise session state

if "current_page" not in st.session_state:
    st.session_state.current_page = "Home"

if "sidebar_navigation" not in st.session_state:
    st.session_state.sidebar_navigation = "Home"

if "return_page" not in st.session_state:
    st.session_state.return_page = "Explore the Sky"


# Handle the old singular navigation label

if st.session_state.sidebar_navigation == "Collection":
    st.session_state.sidebar_navigation = "Collections"

if st.session_state.current_page == "Collection":
    st.session_state.current_page = "Collections"


# Protect against invalid navigation values

if st.session_state.sidebar_navigation not in navigation:
    st.session_state.sidebar_navigation = "Home"


# Callback to change pages

def navigate():
    st.session_state.current_page = (
        st.session_state.sidebar_navigation
    )


st.sidebar.radio(
    "NAVIGATION",
    navigation,
    key="sidebar_navigation",
    on_change=navigate
)


page = st.session_state.current_page


# ============================================
# 6. HOME PAGE
# ============================================

if page == "Home":

    st.title("Welcome to Cosmic Atlas")

    st.subheader(
        "Explore the universe, one object at a time."
    )

    st.write(
        "Discover stars, galaxies, nebulae and exoplanets "
        "through an interactive astronomy learning experience."
    )

    st.divider()

    st.header("Your Universe Awaits")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Celestial Objects", len(objects))

    with col2:
        st.metric("Collections", len(collections))

    with col3:
        st.metric("Object Categories", objects["type"].nunique())

    st.info(
        "Explore the sky, discover astronomical objects, "
        "and find something new in the universe."
    )


# ============================================
# 7. EXPLORE THE SKY PAGE
# ============================================

elif page == "Explore the Sky":

    st.title("Explore the Sky")

    st.write(
        "Discover objects across the universe."
    )

    st.divider()

    # SEARCH

    search = st.text_input(
        "Search the catalogue",
        placeholder="Try Sirius, Andromeda, Orion..."
    )

    # CATEGORY FILTER

    categories = (
        ["All"] +
        sorted(objects["type"].unique().tolist())
    )

    selected_category = st.selectbox(
        "Filter by object type",
        categories
    )

    # FILTER DATA

    filtered_objects = objects.copy()

    if selected_category != "All":
        filtered_objects = filtered_objects[
            filtered_objects["type"] == selected_category
        ]

    if search:
        filtered_objects = filtered_objects[
            filtered_objects["name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # INTERACTIVE SKY MAP

    st.header("Interactive Sky Map")

    map_objects = filtered_objects.copy()

    map_objects["ra"] = pd.to_numeric(
        map_objects["ra"],
        errors="coerce"
    )

    map_objects["dec"] = pd.to_numeric(
        map_objects["dec"],
        errors="coerce"
    )

    map_objects = map_objects.dropna(
        subset=["ra", "dec"]
    )

    map_objects = map_objects[
        map_objects["constellation"] != "Not applicable"
    ]

    if map_objects.empty:

        st.info(
            "No objects with usable coordinates found."
        )

    else:

        fig = px.scatter(
            map_objects,
            x="ra",
            y="dec",
            color="type",
            hover_name="name",
            custom_data=["id"],
            hover_data={
                "ra": ":.3f",
                "dec": ":.3f",
                "constellation": True,
                "id": False
            },
            labels={
                "ra": "Right Ascension (hours)",
                "dec": "Declination (degrees)",
                "type": "Object Type"
            },
            template="plotly_dark",
            height=550
        )

        fig.update_xaxes(
            autorange="reversed"
        )

        fig.update_traces(
            marker=dict(
                size=13,
                opacity=0.85
            )
        )

        fig.update_layout(
            paper_bgcolor="#0B1024",
            plot_bgcolor="#111A35",
            font_color="#E7EAFB",
            legend_title_text="Object Category"
        )

        chart_event = st.plotly_chart(
            fig,
            use_container_width=True,
            on_select="rerun",
            selection_mode="points",
            key="sky_map"
        )

        if chart_event.selection.points:

            selected_point = (
                chart_event.selection.points[0]
            )

            selected_id = selected_point["customdata"][0]

            st.session_state.selected_object = selected_id
            st.session_state.return_page = "Explore the Sky"
            st.session_state.current_page = "Object Profile"

            st.rerun()

    st.caption(
        "This is a simplified coordinate map, "
        "not a live view of the sky."
    )

    st.divider()

    # CATALOGUE RESULTS

    st.subheader(
        f"Catalogue Results ({len(filtered_objects)})"
    )

    if filtered_objects.empty:

        st.warning(
            "No matching celestial objects found."
        )

    else:

        for _, obj in filtered_objects.iterrows():

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.subheader(obj["name"])
                    st.caption(obj["type"])
                    st.write(obj["description"])

                with col2:

                    st.write("")

                    if st.button(
                        "Explore",
                        key=f"explore_{obj['id']}"
                    ):

                        st.session_state.selected_object = obj["id"]
                        st.session_state.return_page = "Explore the Sky"
                        st.session_state.current_page = "Object Profile"

                        st.rerun()


# ============================================
# 8. FOR YOU PAGE
# ============================================

elif page == "For You":

    st.title("For You")

    st.write(
        "Discover astronomical objects selected "
        "according to your interests and preferences."
    )

    st.subheader("1. Choose your interests")

    interests = st.multiselect(
        "Which astronomical categories interest you?",
        options=["Star", "Galaxy", "Nebula", "Exoplanet"],
        default=["Galaxy", "Exoplanet"],
        key="user_interests"
    )

    st.divider()

    st.subheader("2. Personalise your recommendations")

    
    col1, col2 = st.columns([2, 1])

    with col1:

        exploration_preference = st.slider(
            "Exploration level",
            min_value=0,
            max_value=100,
            value=50,
            help=(
                "0 favours familiar objects; "
                "100 favours unusual objects."
            )
        )

        distance_preference = st.slider(
            "Distance preference",
            min_value=0,
            max_value=100,
            value=50,
            help=(
                "0 favours nearby objects; "
                "100 favours distant objects."
            )
        )


    st.caption(
        "These preferences influence the recommendation ranking, "
        "not the scientific importance of an object."
    )

    st.divider()

    if interests:

        recommendations = get_recommendations(
            objects,
            interests,
            exploration_preference,
            distance_preference
        )

        st.subheader("3. Your Recommendations")

        st.caption(
            f"{len(recommendations)} objects matched your interests."
        )

        for _, obj in recommendations.iterrows():

            with st.container(border=True):

                st.subheader(obj["name"])
                st.caption(obj["type"])
                st.write(obj["description"])

                st.metric(
                    "Recommendation score",
                    f"{obj['score']}/100"
                )

                st.progress(
                    float(obj["score"]) / 100
                )

                st.info(obj["reason"])

                if st.button(
                    "Explore Object",
                    key=f"recommend_{obj['id']}"
                ):

                    st.session_state.selected_object = obj["id"]
                    st.session_state.return_page = "For You"
                    st.session_state.current_page = "Object Profile"

                    st.rerun()

    else:

        st.info(
            "Select at least one category to receive recommendations."
        )


# ============================================
# 9. COLLECTIONS PAGE
# ============================================

elif page == "Collections":

    st.title("Astronomy Collections")

    st.write(
        "Explore the universe through curated collections "
        "of astronomical objects."
    )

    st.divider()

    for collection_name, collection_info in collections.items():

        collection_objects = objects[
            objects["id"].isin(collection_info["objects"])
        ]

        with st.container(border=True):

            st.subheader(collection_name)

            st.write(collection_info["description"])

            st.caption(
                f"{len(collection_objects)} objects in this collection"
            )

            if st.button(
                "Explore Collection",
                key=f"collection_{collection_name}"
            ):

                st.session_state.selected_collection = collection_name
                st.session_state.current_page = "Collection Details"

                st.rerun()


# ============================================
# 10. COLLECTION DETAILS PAGE
# ============================================

elif page == "Collection Details":

    selected_collection = st.session_state.get(
        "selected_collection"
    )

    if selected_collection not in collections:

        st.warning("No collection has been selected.")

        if st.button("Back to Collections"):
            st.session_state.current_page = "Collections"
            st.rerun()

    else:

        collection_info = collections[selected_collection]

        st.title(selected_collection)

        st.write(collection_info["description"])

        collection_objects = objects[
            objects["id"].isin(collection_info["objects"])
        ]

        st.caption(
            f"{len(collection_objects)} objects in this collection"
        )

        st.divider()

        for _, obj in collection_objects.iterrows():

            with st.container(border=True):

                st.subheader(obj["name"])

                st.caption(obj["type"])

                st.write(obj["description"])

                if st.button(
                    "View Object Profile",
                    key=f"collection_object_{obj['id']}"
                ):

                    st.session_state.selected_object = obj["id"]
                    st.session_state.return_page = "Collection Details"
                    st.session_state.current_page = "Object Profile"

                    st.rerun()

        st.divider()

        if st.button("← Back to Collections"):

            st.session_state.current_page = "Collections"

            st.rerun()


# ============================================
# 11. LEARN PAGE
# ============================================


# ============================================
# LEARN PAGE
# ============================================

elif page == "Learn":

    st.title("Learn Astronomy")

    st.write(
        "Build your understanding of the universe "
        "through beginner-friendly astronomy lessons."
    )

    st.divider()

    # -----------------------------------------
    # SECTION 1: ASTRONOMY FUNDAMENTALS
    # -----------------------------------------

    st.header("1. Astronomy Fundamentals")

    st.write(
        "Start by understanding the different types "
        "of objects that make up our universe."
    )

    with st.expander("⭐ Stars"):

        st.write(
            "Stars are enormous spheres of hot gas, "
            "mainly hydrogen and helium, that produce "
            "energy through nuclear fusion in their cores."
        )

        st.write(
            "**Examples in Cosmic Atlas:** Sun, Sirius, "
            "Vega, Betelgeuse and Polaris."
        )

    with st.expander("🌌 Galaxies"):

        st.write(
            "Galaxies are vast systems containing stars, "
            "gas, dust and dark matter, held together "
            "by gravity."
        )

        st.write(
            "**Examples in Cosmic Atlas:** Andromeda, "
            "Triangulum and the Whirlpool Galaxy."
        )

    with st.expander("☁️ Nebulae"):

        st.write(
            "Nebulae are clouds of gas and dust in space. "
            "Some are regions where new stars form, while "
            "others are created during later stages of "
            "stellar evolution."
        )

        st.write(
            "**Examples in Cosmic Atlas:** Orion Nebula, "
            "Eagle Nebula and Ring Nebula."
        )

    with st.expander("🪐 Exoplanets"):

        st.write(
            "Exoplanets are planets that orbit stars "
            "outside our Solar System. They come in "
            "many different sizes and compositions."
        )

        st.write(
            "**Examples in Cosmic Atlas:** Proxima "
            "Centauri b, TRAPPIST-1 e and Kepler-22b."
        )

    with st.expander("📏 What is a light-year?"):

        st.write(
            "A light-year is a unit of distance, not time. "
            "It represents the distance light travels "
            "through space in one year."
        )

        st.write(
            "One light-year is approximately "
            "9.46 trillion kilometres."
        )

    st.divider()

    # -----------------------------------------
    # SECTION 2: UNDERSTANDING THE SKY
    # -----------------------------------------

    st.header("2. Understanding the Sky")

    st.write(
        "Cosmic Atlas uses astronomical coordinates "
        "to represent the positions of objects on "
        "its simplified sky map."
    )

    with st.expander("Right Ascension (RA)"):

        st.write(
            "Right Ascension describes an object's "
            "position east or west along the celestial "
            "equator. It is measured in hours, from "
            "0 to less than 24."
        )

    with st.expander("Declination (Dec)"):

        st.write(
            "Declination describes how far north or "
            "south an object lies relative to the "
            "celestial equator."
        )

        st.write(
            "It is measured in degrees, from -90° "
            "to +90°."
        )

    with st.expander("How to read the Cosmic Atlas sky map"):

        st.write(
            "The horizontal axis represents Right "
            "Ascension, while the vertical axis "
            "represents Declination."
        )

        st.write(
            "Each plotted point represents an object "
            "in the catalogue. Colours distinguish "
            "different object categories."
        )

        st.info(
            "The map is a simplified coordinate "
            "visualisation, not a live view of the sky."
        )

    st.divider()

    # -----------------------------------------
    # SECTION 3: EXOPLANETS
    # -----------------------------------------

    st.header("3. Exploring Exoplanets")

    st.write(
        "Exoplanets are particularly interesting because "
        "they help scientists investigate the diversity "
        "of planetary systems beyond our own."
    )

    with st.expander("How do scientists discover exoplanets?"):

        st.write(
            "**Transit method:** Scientists observe a "
            "small decrease in a star's brightness when "
            "a planet passes in front of it."
        )

        st.write(
            "**Radial velocity method:** Scientists "
            "measure tiny changes in a star's motion "
            "caused by the gravitational pull of an "
            "orbiting planet."
        )

    with st.expander("What is the habitable zone?"):

        st.write(
            "The habitable zone is the range of distances "
            "from a star where conditions could allow "
            "liquid water to exist on a planet's surface, "
            "given suitable atmospheric conditions."
        )

        st.warning(
            "Being in the habitable zone does not "
            "automatically mean that a planet is habitable "
            "or contains life."
        )

    with st.expander("Why are exoplanets difficult to study?"):

        st.write(
            "Exoplanets are extremely distant and often "
            "difficult to observe directly. Scientists "
            "therefore use indirect measurements and "
            "specialised instruments to investigate "
            "their properties."
        )

    st.divider()

    # -----------------------------------------
    # SECTION 4: KNOWLEDGE CHECK
    # -----------------------------------------

    st.header("4. Test Your Knowledge")

    st.write(
        "Answer these four questions to test "
        "your understanding of astronomy."
    )

    q1 = st.radio(
        "1. What does a light-year measure?",
        [
            "Time",
            "Distance",
            "Brightness",
            "Temperature"
        ],
        key="learn_q1"
    )

    q2 = st.radio(
        "2. Which of the following is a galaxy?",
        [
            "Sirius",
            "Orion Nebula",
            "Andromeda",
            "TRAPPIST-1 e"
        ],
        key="learn_q2"
    )

    q3 = st.radio(
        "3. What does declination measure?",
        [
            "An object's distance from Earth",
            "An object's position north or south of the celestial equator",
            "A star's brightness",
            "A planet's temperature"
        ],
        key="learn_q3"
    )

    q4 = st.radio(
        "4. What happens during an exoplanet transit?",
        [
            "A planet passes in front of its host star",
            "A star explodes",
            "A planet stops orbiting",
            "A galaxy changes shape"
        ],
        key="learn_q4"
    )

    if st.button("Submit Answers", key="learn_quiz_submit"):

        correct_answers = [
            "Distance",
            "Andromeda",
            "An object's position north or south of the celestial equator",
            "A planet passes in front of its host star"
        ]

        user_answers = [q1, q2, q3, q4]

        score = sum(
            user_answer == correct_answer
            for user_answer, correct_answer
            in zip(user_answers, correct_answers)
        )

        st.divider()

        st.subheader("Your Results")

        st.metric(
            "Quiz Score",
            f"{score}/4"
        )

        if score == 4:

            st.success(
                "Excellent! You answered every question correctly."
            )

        elif score >= 2:

            st.info(
                "Good effort! Review the lessons above "
                "to strengthen your understanding."
            )

        else:

            st.warning(
                "Keep learning! Revisit the fundamentals "
                "and try the quiz again."
            )

        st.write("### Answer Review")

        for i, (user_answer, correct_answer) in enumerate(
            zip(user_answers, correct_answers),
            start=1
        ):

            if user_answer == correct_answer:

                st.success(
                    f"Question {i}: Correct!"
                )

            else:

                st.error(
                    f"Question {i}: Correct answer — {correct_answer}"
                )



# ============================================
# 12. EXOPLANET PATTERN LAB
# ============================================

elif page == "Exoplanet Pattern Lab":

    st.title("Exoplanet Pattern Lab")

    st.write(
        "Explore patterns in exoplanet data "
        "and machine learning."
    )


# ============================================
# 13. SOURCES AND METHODS PAGE
# ============================================

elif page == "Sources & Methods":

    st.title("Sources & Methods")

    st.write(
        "Explore the datasets and scientific methods "
        "behind Cosmic Atlas."
    )


# ============================================
# 14. OBJECT PROFILE PAGE
# ============================================

elif page == "Object Profile":

    selected_id = st.session_state.get(
        "selected_object"
    )

    if selected_id is None:

        st.warning(
            "No object has been selected."
        )

    else:

        selected_rows = objects[
            objects["id"] == selected_id
        ]

        if selected_rows.empty:

            st.error(
                "The selected object could not be found."
            )

        else:

            obj = selected_rows.iloc[0]

            # OBJECT TITLE

            st.title(obj["name"])

            st.caption(obj["type"])

            # ANDROMEDA IMAGE

            if obj["id"] == "OBJ004":

                st.image(
                    "assets/andromeda.jpg",
                    caption="Andromeda Galaxy"
                )

            st.divider()

            # OVERVIEW

            st.header("Overview")

            st.write(obj["description"])

            # BASIC PROPERTIES

            st.header("Object Properties")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Distance from Earth",
                    f"{float(obj['distance_ly']):,.2f} ly"
                )

            with col2:

                st.metric(
                    "Object Classification",
                    obj["type"]
                )

            st.divider()

            # CELESTIAL LOCATION

            st.header("Celestial Location")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Constellation",
                    obj["constellation"]
                )

            with col2:

                st.metric(
                    "Right Ascension",
                    str(obj["ra"])
                )

            with col3:

                st.metric(
                    "Declination",
                    str(obj["dec"]) + "°"
                )

            st.caption(
                "RA = Right Ascension; Dec = Declination. "
                "Coordinates are approximate prototype values."
            )

            st.divider()

            # INTERESTING FACT

            st.header("Did You Know?")

            st.info(
                obj["interesting_fact"]
            )

            # SCIENTIFIC SOURCE

            st.header("Further Information")

            st.markdown(
                f"[Explore the scientific source]({obj['source']})"
            )

            st.divider()

            # BACK BUTTON

            if st.button("← Back"):

                destination = st.session_state.get(
                    "return_page",
                    "Explore the Sky"
                )

                st.session_state.current_page = destination

                st.rerun()
