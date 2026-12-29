import json
import os

from app.engines.gee.wards import get_all_wards

from app.engines.feature_engineering import extract_features

from app.engines.intelligence.ward_aggregation import (
    get_ward_centroid,
    build_ward_result
)


# =========================================================
# CONFIGURATION
# =========================================================

WARD_OUTPUT_DIR = os.path.join(
    os.path.dirname(__file__),
    "../../../data/wards"
)

WARD_OUTPUT_FILE = os.path.join(
    WARD_OUTPUT_DIR,
    "bengaluru_ward_risk.json"
)


# =========================================================
# PROCESS ONE WARD
# =========================================================

def process_ward(feature):
    """
    Process one ward using the complete
    HeatShieldAI feature-engineering pipeline.
    """

    ward = feature.get(
        "properties",
        {}
    )

    geometry = feature.get(
        "geometry"
    )

    if geometry is None:

        raise ValueError(
            "Ward geometry is missing."
        )

    # -----------------------------------------------------
    # Ward centroid
    # -----------------------------------------------------

    centroid = get_ward_centroid(
        geometry
    )

    # -----------------------------------------------------
    # Earth Engine point
    # -----------------------------------------------------

    import ee

    point = ee.Geometry.Point(
        [
            centroid["longitude"],
            centroid["latitude"]
        ]
    )

    # -----------------------------------------------------
    # Real HeatShieldAI feature engineering
    # -----------------------------------------------------

    features = extract_features(
        point
    )

    # -----------------------------------------------------
    # Build final ward result
    # -----------------------------------------------------

    return build_ward_result(
        ward=ward,
        centroid=centroid,
        features=features
    )


# =========================================================
# SAVE RESULTS
# =========================================================

def save_ward_results(
    results,
    errors,
    total_wards
):
    """
    Save processed ward results to JSON.

    Saving after every successful ward allows the
    aggregation process to be resumed if interrupted.
    """

    os.makedirs(
        WARD_OUTPUT_DIR,
        exist_ok=True
    )

    data = {

        "total_wards":
            total_wards,

        "successful":
            len(results),

        "failed":
            len(errors),

        "wards":
            results,

        "errors":
            errors
    }

    # -----------------------------------------------------
    # Write JSON
    # -----------------------------------------------------

    with open(
        WARD_OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=2,
            ensure_ascii=False
        )

    return WARD_OUTPUT_FILE


# =========================================================
# LOAD PREVIOUS RESULTS
# =========================================================

def load_previous_results():
    """
    Load previously saved ward results.

    Returns
    -------
    tuple
        (results, errors)
    """

    if not os.path.exists(
        WARD_OUTPUT_FILE
    ):

        return [], []

    try:

        with open(
            WARD_OUTPUT_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(
                file
            )

        results = data.get(
            "wards",
            []
        )

        errors = data.get(
            "errors",
            []
        )

        return results, errors

    except Exception:

        print(
            "Warning: Existing ward output "
            "could not be loaded."
        )

        return [], []


# =========================================================
# GET PROCESSED WARD IDS
# =========================================================

def get_processed_ward_ids(
    results
):
    """
    Return ward IDs that have already been
    successfully processed.
    """

    processed_ids = set()

    for result in results:

        ward_id = result.get(
            "ward_id"
        )

        if ward_id is not None:

            processed_ids.add(
                str(ward_id)
            )

    return processed_ids


# =========================================================
# PROCESS ALL WARDS
# =========================================================

def aggregate_all_wards(
    max_wards=None,
    resume=True
):
    """
    Process Bengaluru wards.

    Parameters
    ----------
    max_wards : int | None

        None:
            Process all wards.

        Integer:
            Process only the first N wards.

    resume : bool

        True:
            Reuse previously completed wards.

        False:
            Start from scratch.

    Returns
    -------
    dict
        Complete ward aggregation result.
    """

    # =====================================================
    # LOAD WARDS
    # =====================================================

    wards = get_all_wards()

    if max_wards is not None:

        wards = wards[
            :max_wards
        ]

    total = len(
        wards
    )

    # =====================================================
    # LOAD PREVIOUS RESULTS
    # =====================================================

    if resume:

        results, errors = (
            load_previous_results()
        )

    else:

        results = []
        errors = []

    processed_ids = (
        get_processed_ward_ids(
            results
        )
    )

    # =====================================================
    # PROCESS WARDS
    # =====================================================

    for index, feature in enumerate(
        wards,
        start=1
    ):

        ward = feature.get(
            "properties",
            {}
        )

        ward_id = ward.get(
            "ward_id",
            "Unknown"
        )

        ward_name = ward.get(
            "ward_name",
            "Unknown"
        )

        # -------------------------------------------------
        # Skip already processed wards
        # -------------------------------------------------

        if (
            resume
            and str(ward_id)
            in processed_ids
        ):

            print()
            print(
                f"[{index}/{total}] "
                f"SKIPPING {ward_id} - "
                f"{ward_name}"
            )

            continue

        # -------------------------------------------------
        # Process ward
        # -------------------------------------------------

        print()
        print(
            f"[{index}/{total}] "
            f"Processing ward {ward_id} - "
            f"{ward_name}"
        )

        try:

            result = process_ward(
                feature
            )

            results.append(
                result
            )

            processed_ids.add(
                str(ward_id)
            )

            print(
                "SUCCESS:",
                result[
                    "ward_risk_score"
                ],
                result[
                    "ward_risk_level"
                ]
            )

            # ---------------------------------------------
            # SAVE IMMEDIATELY
            # ---------------------------------------------

            save_ward_results(
                results=results,
                errors=errors,
                total_wards=total
            )

            print(
                "Saved progress."
            )

        except Exception as error:

            error_data = {

                "ward_id":
                    ward_id,

                "ward_name":
                    ward_name,

                "error":
                    str(error)
            }

            errors.append(
                error_data
            )

            print(
                "FAILED:",
                str(error)
            )

            # ---------------------------------------------
            # Save even when a ward fails
            # ---------------------------------------------

            save_ward_results(
                results=results,
                errors=errors,
                total_wards=total
            )

    # =====================================================
    # FINAL SAVE
    # =====================================================

    output_file = save_ward_results(
        results=results,
        errors=errors,
        total_wards=total
    )

    # =====================================================
    # FINAL RESULT
    # =====================================================

    return {

        "total_wards":
            total,

        "successful":
            len(results),

        "failed":
            len(errors),

        "wards":
            results,

        "errors":
            errors,

        "output_file":
            output_file
    }