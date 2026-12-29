from app.engines.intelligence.mortality import (
    calculate_mortality_risk
)


# =========================================================
# CURRENT HEATSHIELD AI VALUES
# =========================================================

heat_risk_score = 41.18

vulnerability_score = 68.16

elderly_exposure_score = 37.0

outdoor_worker_exposure_score = 44.19


# =========================================================
# HEADER
# =========================================================

print()
print("==============================")
print("HEATSHIELD AI - MORTALITY RISK")
print("==============================")


print()
print("INPUT")
print("------------------------------")

print(
    "Heat risk score:",
    heat_risk_score
)

print(
    "Vulnerability score:",
    vulnerability_score
)

print(
    "Elderly exposure score:",
    elderly_exposure_score
)

print(
    "Outdoor-worker exposure:",
    outdoor_worker_exposure_score
)


# =========================================================
# CALCULATE
# =========================================================

result = calculate_mortality_risk(
    heat_risk_score=heat_risk_score,
    vulnerability_score=vulnerability_score,
    elderly_exposure_score=elderly_exposure_score,
    outdoor_worker_exposure_score=
        outdoor_worker_exposure_score
)


# =========================================================
# RESULT
# =========================================================

print()
print("RESULT")
print("------------------------------")

for key, value in result.items():

    print(
        f"{key}: {value}"
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")
