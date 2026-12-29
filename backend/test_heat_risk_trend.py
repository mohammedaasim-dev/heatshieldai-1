from app.engines.intelligence.heat_risk_trend import (
    calculate_heat_risk_trend
)


test_forecast = [
    {
        "date": "2026-09-09",
        "future_heat_risk_score": 30
    },
    {
        "date": "2026-09-10",
        "future_heat_risk_score": 35
    },
    {
        "date": "2026-09-11",
        "future_heat_risk_score": 42
    },
    {
        "date": "2026-09-12",
        "future_heat_risk_score": 50
    },
    {
        "date": "2026-09-13",
        "future_heat_risk_score": 47
    }
]


result = calculate_heat_risk_trend(
    test_forecast
)

print(result)