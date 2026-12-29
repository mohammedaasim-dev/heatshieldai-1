import os
import sys

import ee
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# =========================================================
# PROJECT PATH
# =========================================================

base_dir = os.path.dirname(
    __file__
)

if base_dir not in sys.path:

    sys.path.insert(
        0,
        base_dir
    )


# =========================================================
# API ROUTERS
# =========================================================

from app.api.environment import (
    router as temperature_router
)

from app.api.ward import (
    router as ward_router
)

from app.api.forecast import (
    router as forecast_router
)

from app.api.location import (
    router as location_router
)

from app.api.simulation import (
    router as simulation_router
)

from app.api.alert import (
    router as alert_router
)

from app.api.ward_alerts import (
    router as ward_alerts_router
)

from app.api.dashboard import (
    router as dashboard_router
)


# =========================================================
# FASTAPI APPLICATION
# =========================================================

app = FastAPI(
    title="HeatShield AI",
    description=(
        "AI-powered urban heat risk "
        "assessment and forecasting system."
    ),
    version="1.0.0"
)


# =========================================================
# CORS
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# GOOGLE EARTH ENGINE
# =========================================================

try:

    ee.Initialize(
        project="heatshieldai"
    )

except Exception as error:

    print(
        "Google Earth Engine initialization failed:",
        repr(error)
    )


# =========================================================
# REGISTER API ROUTERS
# =========================================================

app.include_router(
    temperature_router
)

app.include_router(
    ward_router
)

app.include_router(
    forecast_router
)

app.include_router(
    location_router
)

app.include_router(
    simulation_router
)

app.include_router(
    alert_router
)

app.include_router(
    ward_alerts_router
)

app.include_router(
    dashboard_router
)


# =========================================================
# ROOT ENDPOINT
# =========================================================

@app.get("/")
def home():

    return {

        "message":
            "Welcome to HeatShield AI",

        "service":
            "HeatShieldAI backend",

        "status":
            "running"
    }