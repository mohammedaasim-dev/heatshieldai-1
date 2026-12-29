from app.engines.forecasting.heatwave import (
    detect_heatwave
)


heat_forecast = [
    {
        "date": "2026-09-10",
        "future_heat_risk_score": 55
    },
    {
        "date": "2026-09-11",
        "future_heat_risk_score": 62
    },
    {
        "date": "2026-09-12",
        "future_heat_risk_score": 78
    },
    {
        "date": "2026-09-13",
        "future_heat_risk_score": 65
    },
    {
        "date": "2026-09-14",
        "future_heat_risk_score": 30
    }
]


result = detect_heatwave(
    heat_forecast
)


print(result)