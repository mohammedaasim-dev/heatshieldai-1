import ee

from app.engines.intelligence.ward_engine import (
    aggregate_all_wards
)


# =========================================================
# INITIALIZE EARTH ENGINE
# =========================================================

ee.Initialize(
    project="heatshieldai"
)


# =========================================================
# RUN ALL WARDS
# =========================================================

print()
print("==============================")
print("HEATSHIELD AI - ALL WARDS")
print("==============================")


print()
print("Starting ward aggregation...")
print("This may take a while.")


result = aggregate_all_wards(
    max_wards=None,
    resume=True
)


# =========================================================
# SUMMARY
# =========================================================

print()
print("==============================")
print("FINAL SUMMARY")
print("==============================")


print(
    "Total wards:",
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
    "Output file:",
    result["output_file"]
)


# =========================================================
# FAILED WARDS
# =========================================================

if result["errors"]:

    print()
    print("FAILED WARDS")
    print("------------------------------")

    for error in result["errors"]:

        print(
            error["ward_id"],
            "|",
            error["ward_name"],
            "|",
            error["error"]
        )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")