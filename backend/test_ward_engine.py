import ee

from app.engines.intelligence.ward_engine import (
    aggregate_all_wards
)


ee.Initialize(
    project="heatshieldai"
)


print()
print("==============================")
print("HEATSHIELD AI - WARD ENGINE")
print("==============================")


result = aggregate_all_wards(
    max_wards=3,
    resume=True
)


print()
print("==============================")
print("SUMMARY")
print("==============================")


print(
    "Total:",
    result["total_wards"]
)

print(
    "Successful:",
    result["successful"]
)

print(
    "Failed:",
    result["failed"]
)

print(
    "Output:",
    result["output_file"]
)


print()
print("WARD RESULTS")
print("------------------------------")


for ward in result["wards"]:

    print(
        ward["ward_id"],
        "|",
        ward["ward_name"],
        "|",
        ward["ward_risk_score"],
        "|",
        ward["ward_risk_level"]
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")