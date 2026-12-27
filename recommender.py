
import pandas as pd
import numpy as np


# Curated app metadata:
# 0 = familiar, 100 = unusual.
# These values are subjective recommendation settings,
# not scientific measurements.

EXPLORATION_SCORES = {
    "OBJ001": 10,  # Sun
    "OBJ002": 20,  # Sirius
    "OBJ003": 30,  # Vega
    "OBJ004": 55,  # Andromeda Galaxy
    "OBJ005": 70,  # Triangulum Galaxy
    "OBJ006": 45,  # Orion Nebula
    "OBJ007": 80,  # Crab Nebula
    "OBJ008": 90,  # Proxima Centauri b
    "OBJ009": 95,  # TRAPPIST-1 e
    "OBJ010": 45,  # Bode's Galaxy
    "OBJ011": 75,  # Cigar Galaxy
    "OBJ012": 85,  # M87
    "OBJ013": 65,  # Whirlpool Galaxy
    "OBJ014": 70,  # Sombrero Galaxy
    "OBJ015": 65,  # Eagle Nebula
    "OBJ016": 50,  # Lagoon Nebula
    "OBJ017": 75,  # Ring Nebula
    "OBJ018": 85,  # Helix Nebula
    "OBJ019": 80,  # Carina Nebula
    "OBJ020": 75,  # Betelgeuse
    "OBJ021": 65,  # Rigel
    "OBJ022": 45,  # Polaris
    "OBJ023": 30,  # Arcturus
    "OBJ024": 80,   # Antares
    "OBJ025": 75,  # Kepler-22b
    "OBJ026": 85,  # Kepler-186f
    "OBJ027": 70,  # 51 Pegasi b
    "OBJ028": 80,  # HD 209458 b
    "OBJ029": 90,  # WASP-12b
    "OBJ030": 95   # K2-18b
}


# Correct plural forms for category explanations

CATEGORY_NAMES = {
    "Galaxy": "galaxies",
    "Nebula": "nebulae",
    "Star": "stars",
    "Exoplanet": "exoplanets"
}


def get_recommendations(
    objects,
    interests,
    exploration_preference=50,
    distance_preference=50
):
    """
    Recommend objects using category, exploration
    and distance preferences.
    """

    if not interests:
        return pd.DataFrame()

    # Work with a copy so the original catalogue is unchanged
    recommendations = objects.copy()

    # Convert distances into numbers
    recommendations["distance_ly"] = pd.to_numeric(
        recommendations["distance_ly"],
        errors="coerce"
    )

    # Calculate logarithmic distance positions across
    # the entire catalogue
    log_distance = np.log10(
        recommendations["distance_ly"].where(
            recommendations["distance_ly"] > 0
        )
    )

    min_distance = log_distance.min()
    max_distance = log_distance.max()

    if pd.isna(min_distance) or pd.isna(max_distance):
        recommendations["distance_position"] = 50

    elif max_distance == min_distance:
        recommendations["distance_position"] = 50

    else:
        recommendations["distance_position"] = (
            (log_distance - min_distance)
            / (max_distance - min_distance)
            * 100
        )

    # Assign exploration scores
    recommendations["exploration_position"] = (
        recommendations["id"]
        .map(EXPLORATION_SCORES)
        .fillna(50)
    )

    # Keep only objects matching the user's interests
    recommendations = recommendations[
        recommendations["type"].isin(interests)
    ].copy()

    if recommendations.empty:
        return recommendations

    # Calculate exploration preference fit
    recommendations["exploration_fit"] = (
        100 - abs(
            recommendations["exploration_position"]
            - exploration_preference
        )
    )

    # Calculate distance preference fit
    recommendations["distance_fit"] = (
        100 - abs(
            recommendations["distance_position"]
            - distance_preference
        )
    )

    # Calculate final score out of 100
    recommendations["score"] = (
        50
        + recommendations["exploration_fit"] * 0.25
        + recommendations["distance_fit"] * 0.25
    ).round(1)

    # Generate explanations
    recommendations["reason"] = recommendations.apply(
        lambda obj: (
            f"Matches your interest in "
            f"{CATEGORY_NAMES.get(obj['type'], obj['type'].lower())}. "
            f"Exploration fit: "
            f"{obj['exploration_fit']:.0f}/100. "
            f"Distance fit: "
            f"{obj['distance_fit']:.0f}/100."
        ),
        axis=1
    )

    # Sort highest-scoring objects first
    recommendations = recommendations.sort_values(
        by="score",
        ascending=False
    )

    return recommendations
