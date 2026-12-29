import math
from datetime import datetime, timezone
import time


# =========================================================
# LANDSAT
# =========================================================

from app.engines.gee.landsat import (
    get_landsat_features,
    get_land_cover,
)


# =========================================================
# ERA5
# =========================================================

from app.engines.gee.era5 import (
    get_era5_weather_features,
        get_era5_historical_average_temperature,
)


# =========================================================
# LIVE WEATHER
# =========================================================

from app.engines.weather.live_weather import (
    get_live_weather,
)


# =========================================================
# CACHE
# =========================================================

from app.cache import (
    get_cache,
    set_cache,
)


# =========================================================
# PHYSICS
# =========================================================

from app.engines.physics.heat_index import (
    calculate_heat_index,
)

from app.engines.physics.thermal_stress import (
    calculate_thermal_stress,
)

from app.engines.physics.utci import (
    calculate_utci,
    estimate_mean_radiant_temperature,
)


# =========================================================
# INTELLIGENCE
# =========================================================

from app.engines.intelligence.heat_risk import (
    calculate_heat_risk,
)

from app.engines.intelligence.urban_heat_island import (
    calculate_uhii,
)

from app.engines.intelligence.tree_priority import (
    calculate_tree_priority,
)

from app.engines.intelligence.recommendations import (
    generate_recommendations,
)


# =========================================================
# PHASE 2 - POPULATION
# =========================================================

from app.engines.gee.population import (
    get_population_features,
)

from app.engines.gee.demographics import (
    get_demographic_values,
)


# =========================================================
# PHASE 2 - VULNERABILITY
# =========================================================

from app.engines.intelligence.vulnerability import (
    calculate_elderly_exposure,
    calculate_vulnerability_index,
)


# =========================================================
# PHASE 2 - OUTDOOR WORKER
# =========================================================

from app.engines.intelligence.outdoor_worker import (
    calculate_outdoor_worker_exposure,
)


# =========================================================
# PHASE 2 - MORTALITY
# =========================================================

from app.engines.intelligence.mortality import (
    calculate_mortality_risk,
)

# =========================================================
# PHASE 2 - HOSPITALIZATION
# =========================================================

from app.engines.intelligence.hospitalization import (
    calculate_hospitalization_risk,
)

from app.engines.intelligence.intervention_priority import (
    calculate_intervention_priority,
)

from app.engines.intelligence.historical_anomaly import (
    calculate_historical_heat_anomaly,
)

from app.engines.intelligence.population_at_risk import (
    calculate_population_at_risk,
)

from app.engines.intelligence.cooling_intervention import (
    calculate_cooling_intervention_priority,
)

from app.engines.intelligence.explainable_heat_risk import (
    calculate_explainable_heat_risk,
)

from app.engines.intelligence.decision_support import (
    calculate_action_plan,
)

# =========================================================
# CACHE SETTINGS
# =========================================================

LAND_COVER_CACHE_TTL = 7 * 24 * 60 * 60


# =========================================================
# RELATIVE HUMIDITY
# =========================================================

def calculate_relative_humidity(
    air_temperature,
    dew_point
):
    """
    Calculate Relative Humidity (%) using
    the Magnus formula.

    Used for historical ERA5 weather data.
    """

    saturation_vapor_pressure = (
        6.112
        * math.exp(
            (17.67 * air_temperature)
            / (air_temperature + 243.5)
        )
    )

    actual_vapor_pressure = (
        6.112
        * math.exp(
            (17.67 * dew_point)
            / (dew_point + 243.5)
        )
    )

    relative_humidity = (
        actual_vapor_pressure
        / saturation_vapor_pressure
    ) * 100

    return round(
        relative_humidity,
        2
    )


# =========================================================
# LAND COVER CACHE
# =========================================================

def get_cached_land_cover(
    point
):
    """
    Get ESA WorldCover classification.

    WorldCover changes very slowly, so cache it
    for 7 days.
    """

    coordinates = (
        point.coordinates().getInfo()
    )

    longitude = round(
        coordinates[0],
        4
    )

    latitude = round(
        coordinates[1],
        4
    )

    cache_key = (
        f"landcover:"
        f"{latitude}:"
        f"{longitude}"
    )

    # -----------------------------------------------------
    # CACHE HIT
    # -----------------------------------------------------

    cached_value = get_cache(
        cache_key
    )

    if cached_value is not None:

        print(
            f"[LAND COVER CACHE HIT] {cache_key}"
        )

        return cached_value

    # -----------------------------------------------------
    # CACHE MISS
    # -----------------------------------------------------

    print(
        f"[LAND COVER CACHE MISS] {cache_key}"
    )

    land_cover = get_land_cover(
        point
    )

    set_cache(
        cache_key,
        land_cover,
        LAND_COVER_CACHE_TTL
    )

    return land_cover


# =========================================================
# MAIN FEATURE ENGINEERING
# =========================================================

def extract_features(
    point,
    date=None
):
    start_time = time.perf_counter()
    """
    Extract all HeatShieldAI features.

    date=None:
        Live weather + latest valid Landsat.

    date provided:
        Historical ERA5 weather + Landsat near
        the requested date.

    Includes:

    Phase 1
        Weather
        Satellite
        Land cover
        Heat Index
        WBGT
        UTCI
        UHI
        Heat Risk
        Tree Priority

    Phase 2
        Population
        Population Density
        Elderly Exposure
        Vulnerability
        Outdoor Worker Exposure
        Mortality Risk
    """

    # =====================================================
    # COORDINATES
    # =====================================================

    coordinates = (
        point.coordinates().getInfo()
    )

    longitude = coordinates[0]
    latitude = coordinates[1]


    # =====================================================
    # WEATHER
    # =====================================================

    if date is None:

        # -------------------------------------------------
        # LIVE WEATHER
        # -------------------------------------------------

        weather = get_live_weather(
            latitude,
            longitude
        )

        weather_mode = "live"

        air_temperature = weather[
            "air_temperature"
        ]

        relative_humidity = weather[
            "relative_humidity"
        ]

        dew_point = weather[
            "dew_point"
        ]

        wind_speed = weather[
            "wind_speed"
        ]

        wind_direction = weather[
            "wind_direction"
        ]

        total_precipitation = weather[
            "total_precipitation"
        ]

        weather_code = weather[
            "weather_code"
        ]

        weather_time = weather[
            "weather_time"
        ]

        solar_radiation = weather[
            "solar_radiation"
        ]

        satellite_reference_date = (
            datetime.now(
                timezone.utc
            ).strftime(
                "%Y-%m-%d"
            )
        )

    else:

        # -------------------------------------------------
        # HISTORICAL WEATHER
        # -------------------------------------------------

        weather = get_era5_weather_features(
            point,
            date
        )

        weather_mode = "historical"

        air_temperature = weather[
            "air_temperature"
        ]

        dew_point = weather[
            "dew_point"
        ]

        wind_speed = weather[
            "wind_speed"
        ]

        total_precipitation = weather[
            "total_precipitation"
        ]

        wind_direction = None

        weather_code = None

        weather_time = date

        relative_humidity = (
            calculate_relative_humidity(
                air_temperature,
                dew_point
            )
        )

        solar_radiation = weather[
            "solar_radiation"
        ]

        satellite_reference_date = date

    # =====================================================
    # HISTORICAL HEAT ANOMALY
    # =====================================================

    anomaly_date = (
        satellite_reference_date
        if date is None
        else date
    )

    historical_average_temperature = (
        get_era5_historical_average_temperature(
            point,
            anomaly_date,
            years=5
        )
    )

    historical_heat_anomaly = (
        calculate_historical_heat_anomaly(
            current_temperature=air_temperature,
            historical_average_temperature=
                historical_average_temperature
        )
    )


    # =====================================================
    # LANDSAT
    # =====================================================

    satellite_features = (
        get_landsat_features(
            point,
            satellite_reference_date
        )
    )


    # =====================================================
    # LANDSAT FEATURES
    # =====================================================

    surface_temperature = (
        satellite_features[
            "surface_temperature"
        ]
    )

    ndvi = (
        satellite_features[
            "ndvi"
        ]
    )

    vegetation_temperature = (
        satellite_features[
            "vegetation_temperature"
        ]
    )

    actual_satellite_date = (
        satellite_features[
            "satellite_date"
        ]
    )


    # =====================================================
    # LAND COVER
    # =====================================================

    land_cover = get_cached_land_cover(
        point
    )

    print(
        "[PERF] Satellite + land cover:",
        round(time.perf_counter() - start_time, 2),
        "sec"
    )

    phase2_start = time.perf_counter()

    # =====================================================
    # HEAT INDEX
    # =====================================================

    heat_index = calculate_heat_index(
        air_temperature,
        relative_humidity
    )


    # =====================================================
    # UTCI
    # =====================================================

    mean_radiant_temperature = (
        estimate_mean_radiant_temperature(
            air_temperature=air_temperature,
            solar_radiation=solar_radiation
        )
    )

    utci_result = calculate_utci(
        air_temperature=air_temperature,
        mean_radiant_temperature=
            mean_radiant_temperature,
        wind_speed=wind_speed,
        relative_humidity=relative_humidity
    )


    # =====================================================
    # THERMAL STRESS
    # =====================================================

    thermal_stress = calculate_thermal_stress(
        air_temperature=air_temperature,
        relative_humidity=relative_humidity,
        wind_speed=wind_speed,
        solar_radiation=solar_radiation,
        heat_index=heat_index
    )


    # =====================================================
    # URBAN HEAT ISLAND
    # =====================================================

    uhii = calculate_uhii(
        surface_temperature,
        vegetation_temperature
    )


    # =====================================================
    # BASE FEATURES FOR HEAT RISK
    # =====================================================

    features = {

        "surface_temperature":
            surface_temperature,

        "air_temperature":
            air_temperature,

        "heat_index":
            heat_index,

        "ndvi":
            ndvi,

        "wind_speed":
            wind_speed,

        "total_precipitation":
            total_precipitation,

        "land_cover":
            land_cover,

    }


    # =====================================================
    # HEAT RISK
    # =====================================================

    heat_risk = calculate_heat_risk(
        features
    )


    # =====================================================
    # TREE PRIORITY
    # =====================================================

    tree_priority = (
        calculate_tree_priority(
            ndvi=ndvi,
            surface_temperature=surface_temperature,
            uhii=uhii,
            land_cover=land_cover
        )
    )


    # =====================================================
    # PHASE 2 - POPULATION
    # =====================================================

    population_features = get_population_features(
        point
    )

    print(
        "[PERF] Population:",
        round(time.perf_counter() - phase2_start, 2),
        "sec"
    )

    demographic_start = time.perf_counter()

    population = population_features[
        "population"
    ]

    population_density = population_features[
        "population_density"
    ]

    population_year = population_features[
        "population_year"
    ]

    population_source = population_features[
        "population_source"
    ]


    # =====================================================
    # PHASE 2 - DEMOGRAPHICS
    # =====================================================

    demographic_values = get_demographic_values(
        point,
        year=population_year
    )

    print(
        "[PERF] Demographics:",
        round(time.perf_counter() - demographic_start, 2),
        "sec"
    )

    print(
        "[PERF] Total feature extraction so far:",
        round(time.perf_counter() - start_time, 2),
        "sec"
    )

    # =====================================================
    # PHASE 2 - ELDERLY EXPOSURE
    # =====================================================

    elderly_exposure = calculate_elderly_exposure(
        demographic_values=demographic_values,
        total_population=population
    )


    # =====================================================
    # PHASE 2 - HUMAN VULNERABILITY
    # =====================================================

    vulnerability = calculate_vulnerability_index(
        population_density=population_density,
        elderly_exposure_score=
            elderly_exposure[
                "elderly_exposure_score"
            ]
    )


    # =====================================================
    # PHASE 2 - OUTDOOR WORKER EXPOSURE
    # =====================================================

    outdoor_worker_exposure = (
        calculate_outdoor_worker_exposure(
            air_temperature=air_temperature,
            heat_index=heat_index,
            wbgt=thermal_stress[
                "wbgt"
            ],
            solar_radiation=solar_radiation,
            wind_speed=wind_speed
        )
    )


    # =====================================================
    # PHASE 2 - MORTALITY RISK
    # =====================================================

    mortality_risk = calculate_mortality_risk(
        heat_risk_score=heat_risk[
            "heat_risk_score"
        ],

        vulnerability_score=vulnerability[
            "vulnerability_score"
        ],

        elderly_exposure_score=elderly_exposure[
            "elderly_exposure_score"
        ],

        outdoor_worker_exposure_score=
            outdoor_worker_exposure[
                "outdoor_worker_exposure_score"
            ]
    )

    # =====================================================
    # PHASE 2 - HOSPITALIZATION RISK
    # =====================================================

    hospitalization_risk = calculate_hospitalization_risk(
        heat_risk_score=heat_risk[
            "heat_risk_score"
        ],

        vulnerability_score=vulnerability[
            "vulnerability_score"
        ],

        elderly_exposure_score=elderly_exposure[
            "elderly_exposure_score"
        ],

        outdoor_worker_exposure_score=
            outdoor_worker_exposure[
                "outdoor_worker_exposure_score"
            ],

        thermal_stress_score=thermal_stress[
            "thermal_stress_score"
        ]
    )

    # =====================================================
    # PHASE 2 - INTERVENTION PRIORITY
    # =====================================================

    intervention_priority = calculate_intervention_priority(
        heat_risk_score=heat_risk["heat_risk_score"],
        vulnerability_score=vulnerability["vulnerability_score"],
        hospitalization_risk_score=hospitalization_risk["hospitalization_risk_score"],
        elderly_exposure_score=elderly_exposure["elderly_exposure_score"],
        outdoor_worker_exposure_score=outdoor_worker_exposure["outdoor_worker_exposure_score"],
        thermal_stress_score=thermal_stress["thermal_stress_score"]
    )

    # =====================================================
    # PHASE 2 - COOLING / INTERVENTION PRIORITY
    # =====================================================

    # =====================================================
    # PHASE 2 - POPULATION AT RISK
    # =====================================================

    population_at_risk = calculate_population_at_risk(
        population=population,
        heat_risk_score=heat_risk["heat_risk_score"],
        vulnerability_score=vulnerability["vulnerability_score"],
        thermal_stress_score=thermal_stress["thermal_stress_score"]
    )

    cooling_intervention = calculate_cooling_intervention_priority(
        heat_risk_score=heat_risk["heat_risk_score"],
        vulnerability_score=vulnerability["vulnerability_score"],
        population_at_risk_percent=population_at_risk[
            "population_at_risk_percent"
        ],
        hospitalization_risk_score=hospitalization_risk[
            "hospitalization_risk_score"
        ],
        elderly_exposure_score=elderly_exposure[
            "elderly_exposure_score"
        ],
        outdoor_worker_exposure_score=outdoor_worker_exposure[
            "outdoor_worker_exposure_score"
        ],
        thermal_stress_score=thermal_stress[
            "thermal_stress_score"
        ]
    )



    # =====================================================
    # =====================================================
    # EXPLAINABLE HEAT RISK
    # =====================================================

    explainable_heat_risk = calculate_explainable_heat_risk(
        heat_risk_score=heat_risk["heat_risk_score"],
        vulnerability_score=vulnerability["vulnerability_score"],
        thermal_stress_score=thermal_stress["thermal_stress_score"],
        heat_index=heat_index,
        wbgt=thermal_stress["wbgt"],
        utci=utci_result["utci"],
        elderly_exposure_score=elderly_exposure[
            "elderly_exposure_score"
        ],
        outdoor_worker_exposure_score=outdoor_worker_exposure[
            "outdoor_worker_exposure_score"
        ]
    )


    # =====================================================
    # PHASE 2 - DECISION SUPPORT / ACTION PLAN
    # =====================================================

    action_plan = calculate_action_plan(
        heat_risk_score=heat_risk["heat_risk_score"],
        heat_risk_level=heat_risk["heat_risk_level"],
        vulnerability_score=vulnerability["vulnerability_score"],
        elderly_exposure_score=elderly_exposure[
            "elderly_exposure_score"
        ],
        outdoor_worker_exposure_score=outdoor_worker_exposure[
            "outdoor_worker_exposure_score"
        ],
        mortality_risk_score=mortality_risk[
            "mortality_risk_score"
        ],
        hospitalization_risk_score=hospitalization_risk[
            "hospitalization_risk_score"
        ],
        thermal_stress_score=thermal_stress[
            "thermal_stress_score"
        ],
        population_at_risk_percent=population_at_risk[
            "population_at_risk_percent"
        ],
        cooling_intervention_score=cooling_intervention[
            "cooling_priority_score"
        ],
        recommended_intervention=cooling_intervention.get(
            "recommended_intervention"
        )
    )


    # RECOMMENDATIONS
    # =====================================================

    recommendations = (
        generate_recommendations(

            heat_risk_level=heat_risk[
                "heat_risk_level"
            ],

            ndvi=ndvi,

            surface_temperature=
                surface_temperature,

            uhii=uhii,

            tree_priority_level=
                tree_priority[
                    "tree_priority_level"
                ],

            wind_speed=wind_speed,

            total_precipitation=
                total_precipitation
        )
    )


    # =====================================================
    # FINAL RESPONSE
    # =====================================================

    return {

        # -------------------------------------------------
        # MODE
        # -------------------------------------------------

        "mode":
            weather_mode,


        # -------------------------------------------------
        # DATA SOURCES
        # -------------------------------------------------

        "data_sources": {

            "weather": (
                "live_weather_api"
                if weather_mode == "live"
                else "ERA5"
            ),

            "satellite":
                "Landsat 8",

            "land_cover":
                "ESA WorldCover",

            "population":
                population_source,

            "demographics":
                "WorldPop"
        },


        # -------------------------------------------------
        # ACTUAL LANDSAT DATE
        # -------------------------------------------------

        "satellite_date":
            actual_satellite_date,


        # -------------------------------------------------
        # WEATHER
        # -------------------------------------------------

        "air_temperature":
            air_temperature,

        "dew_point":
            dew_point,

        "relative_humidity":
            relative_humidity,

        "wind_speed":
            wind_speed,

        "wind_direction":
            wind_direction,

        "total_precipitation":
            total_precipitation,

        "weather_code":
            weather_code,

        "weather_time":
            weather_time,

        "solar_radiation":
            solar_radiation,


        # -------------------------------------------------
        # SATELLITE
        # -------------------------------------------------

        "surface_temperature":
            surface_temperature,

        "ndvi":
            ndvi,

        "land_cover":
            land_cover,

        "vegetation_temperature":
            vegetation_temperature,


        # -------------------------------------------------
        # PHASE 1 - PHYSICS
        # -------------------------------------------------

        "heat_index":
            heat_index,

        "wbgt":
            thermal_stress[
                "wbgt"
            ],

        "thermal_stress_score":
            thermal_stress[
                "thermal_stress_score"
            ],

        "thermal_stress_level":
            thermal_stress[
                "thermal_stress_level"
            ],

        "mean_radiant_temperature":
            mean_radiant_temperature,

        "utci":
            utci_result[
                "utci"
            ],

        "utci_level":
            utci_result[
                "utci_level"
            ],


        # -------------------------------------------------
        # URBAN HEAT
        # -------------------------------------------------

        "urban_heat_island_intensity":
            uhii,


        # -------------------------------------------------
        # PHASE 1 - HEAT INTELLIGENCE
        # -------------------------------------------------

        **heat_risk,

        **tree_priority,


        # -------------------------------------------------
        # PHASE 2 - POPULATION
        # -------------------------------------------------

        "population":
            population,

        "population_density":
            population_density,

        "population_year":
            population_year,

        "population_source":
            population_source,


        # -------------------------------------------------
        # PHASE 2 - ELDERLY EXPOSURE
        # -------------------------------------------------

        "elderly_population":
            elderly_exposure[
                "elderly_population"
            ],

        "elderly_percentage":
            elderly_exposure[
                "elderly_percentage"
            ],

        "elderly_exposure_score":
            elderly_exposure[
                "elderly_exposure_score"
            ],

        "elderly_exposure_level":
            elderly_exposure[
                "elderly_exposure_level"
            ],


        # -------------------------------------------------
        # PHASE 2 - VULNERABILITY
        # -------------------------------------------------

        **vulnerability,


        # -------------------------------------------------
        # PHASE 2 - OUTDOOR WORKER
        # -------------------------------------------------

        **outdoor_worker_exposure,


        # -------------------------------------------------
        # PHASE 2 - MORTALITY
        # -------------------------------------------------

        **mortality_risk,


        # -------------------------------------------------
        # PHASE 2 - HOSPITALIZATION
        # -------------------------------------------------

        **hospitalization_risk,


        # -------------------------------------------------
        # PHASE 2 - INTERVENTION PRIORITY
        # -------------------------------------------------

        **intervention_priority,


        # -------------------------------------------------
        # PHASE 2 - COOLING / INTERVENTION
        # -------------------------------------------------

        **cooling_intervention,

        
        # -------------------------------------------------
        # PHASE 2 - POPULATION AT RISK
        # -------------------------------------------------

        **population_at_risk,

        
        # -------------------------------------------------
        # RECOMMENDATIONS
        # -------------------------------------------------

        # -------------------------------------------------
        # EXPLAINABLE HEAT RISK
        # -------------------------------------------------

        "explainable_heat_risk":
            explainable_heat_risk,


        # -------------------------------------------------
        # DECISION SUPPORT / ACTION PLAN
        # -------------------------------------------------

        "action_plan":
            action_plan,


        "recommendations":
            recommendations,

        # -------------------------------------------------
        # HISTORICAL HEAT ANOMALY
        # -------------------------------------------------

        **historical_heat_anomaly,
    }