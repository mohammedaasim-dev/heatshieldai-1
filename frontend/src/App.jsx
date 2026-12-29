import { useState } from "react";
import "./App.css";

import HeatMap from "./HeatMap";

const API_BASE = "http://127.0.0.1:8000";

function App() {
  const [placeName, setPlaceName] = useState("Bengaluru");
  const [latitude, setLatitude] = useState("12.97194");
  const [longitude, setLongitude] = useState("77.59369");
  const [analysisDate, setAnalysisDate] = useState("");

  const [environment, setEnvironment] = useState(null);
  const [liveBaseline, setLiveBaseline] = useState(null);
  const [ward, setWard] = useState(null);
  const [forecast, setForecast] = useState(null);
  const [location, setLocation] = useState(null);
  const [dashboard, setDashboard] = useState(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function resolvePlaceName(query, updatePrimary = true) {
    const trimmedQuery = query.trim();

    if (!trimmedQuery) {
      throw new Error("Please enter a city, town or village.");
    }

    const params = new URLSearchParams({
      q: trimmedQuery,
      format: "jsonv2",
      limit: "1",
      addressdetails: "1"
    });

    const response = await fetch(
      `https://nominatim.openstreetmap.org/search?${params.toString()}`,
      {
        headers: {
          "Accept-Language": "en"
        }
      }
    );

    if (!response.ok) {
      throw new Error("Unable to find that place.");
    }

    const results = await response.json();

    if (!results.length) {
      throw new Error("No matching city, town or village was found.");
    }

    const result = results[0];
    const resolvedLatitude = Number(result.lat);
    const resolvedLongitude = Number(result.lon);

    if (!Number.isFinite(resolvedLatitude) || !Number.isFinite(resolvedLongitude)) {
      throw new Error("The selected place has invalid coordinates.");
    }

    if (updatePrimary) {
      setLatitude(resolvedLatitude.toFixed(6));
      setLongitude(resolvedLongitude.toFixed(6));
      setPlaceName(result.display_name || trimmedQuery);
    }

    return {
      latitude: resolvedLatitude,
      longitude: resolvedLongitude
    };
  }

  // =====================================================
  // MITIGATION SIMULATOR
  // =====================================================

  const [simulationLoading, setSimulationLoading] =
  useState(false);

const [simulationResult, setSimulationResult] =
  useState(null);

const [simulationError, setSimulationError] =
  useState("");

const [ndviChange, setNdviChange] =
  useState(0.15);

const [surfaceTemperatureChange, setSurfaceTemperatureChange] =
  useState(2.0);

const [windSpeedChange, setWindSpeedChange] =
  useState(0.8);

  // =====================================================
  // LOCATION COMPARISON
  // =====================================================

  const [comparePlaceName, setComparePlaceName] =
    useState("Hyderabad");

  const [compareLoading, setCompareLoading] =
    useState(false);

  const [compareResult, setCompareResult] =
    useState(null);

  const [compareError, setCompareError] =
    useState("");

  // =====================================================
  // LOAD DASHBOARD
  // =====================================================

async function loadDashboard(
  selectedLat = null,
  selectedLon = null,
    selectedDate = analysisDate
) {
  setLoading(true);
  setError("");
  setCompareResult(null);
  setCompareError("");
  try {
    let resolvedLat = selectedLat;
    let resolvedLon = selectedLon;

    if (resolvedLat === null && resolvedLon === null) {
      const generatedLocationLabel = /^(Live|Selected) location \(/i.test(
        placeName.trim()
      );

      if (generatedLocationLabel) {
        resolvedLat = Number(latitude);
        resolvedLon = Number(longitude);
      } else {
        const resolvedPlace = await resolvePlaceName(placeName);
        resolvedLat = resolvedPlace.latitude;
        resolvedLon = resolvedPlace.longitude;
      }
    }

    const lat = Number(resolvedLat);
    const lon = Number(resolvedLon);

    if (
      Number.isNaN(lat) ||
      Number.isNaN(lon)
    ) {
      throw new Error(
        "Please enter valid coordinates."
      );
    }

    try {
      const dashboardParams = new URLSearchParams({
        lat: String(lat),
        lon: String(lon),
        days: "5",
        top_n: "5"
      });

      const dashboardResponse = await fetch(
        `${API_BASE}/dashboard?${dashboardParams.toString()}`
      );

      if (!dashboardResponse.ok) {
        throw new Error("Unable to load dashboard intelligence.");
      }

      setDashboard(await dashboardResponse.json());
    } catch (err) {
      console.error("Dashboard error:", err);
      setDashboard(null);
    }

    // =================================================
    // LOCATION
    // =================================================

try {
  const locationResponse = await fetch(
    `${API_BASE}/location?lat=${lat}&lon=${lon}`
  );

  if (!locationResponse.ok) {
    throw new Error(
      "Unable to determine location."
    );
  }

  const locationData =
    await locationResponse.json();

  setLocation(locationData);

} catch (err) {
  console.error(
    "Location error:",
    err
  );

  setLocation(null);
}



    // =================================================
    // ENVIRONMENT
    // =================================================

    try {
        const environmentParams = new URLSearchParams({
          lat: String(lat),
          lon: String(lon)
        });

        if (selectedDate) {
          environmentParams.set("date", selectedDate);
        }

        const environmentUrl =
          `${API_BASE}/environment?${environmentParams.toString()}`;

      const environmentResponse = await fetch(
        environmentUrl
      );

      if (!environmentResponse.ok) {
        throw new Error(
          "Unable to load environment data."
        );
      }

      const environmentData =
  await environmentResponse.json();

setEnvironment(environmentData);

if (!selectedDate) {
  setLiveBaseline(environmentData);
}

    } catch (err) {
      console.error(
        "Environment error:",
        err
      );

      setEnvironment(null);

      setError(
        "Unable to load environment data."
      );
    }


    // =================================================
    // WARD
    // =================================================

    try {
      const wardResponse = await fetch(
        `${API_BASE}/ward?lat=${lat}&lon=${lon}`
      );

      if (!wardResponse.ok) {
        // Ward may not exist outside Bengaluru
        if (wardResponse.status === 404) {
          setWard(null);
        } else {
          throw new Error(
            "Unable to load ward data."
          );
        }
      } else {
        const wardData =
          await wardResponse.json();

        setWard(wardData);
      }

    } catch (err) {
      console.error(
        "Ward error:",
        err
      );

      setWard(null);
    }


    // =================================================
    // FORECAST
    // =================================================

    try {
      const forecastResponse = await fetch(
        `${API_BASE}/forecast?lat=${lat}&lon=${lon}&days=5`
      );

      if (!forecastResponse.ok) {
        let message = "Unable to load forecast data.";

        try {
          const errorData = await forecastResponse.json();
          if (errorData?.detail) {
            message = errorData.detail;
          }
        } catch {
          // Keep the default message when the server response is not JSON.
        }

        throw new Error(message);
      }

      const forecastData =
        await forecastResponse.json();

      setForecast(forecastData);

    } catch (err) {
      console.error(
        "Forecast error:",
        err
      );

      setForecast(null);

      setError(
        err.message ||
        "Unable to load forecast data."
      );
    }

  } catch (err) {
    console.error(err);

    setError(
      err.message ||
      "Unable to connect to HeatShieldAI backend."
    );

  } finally {
    setLoading(false);
  }
}

// =====================================================
// WHAT-IF MITIGATION SIMULATOR
// =====================================================

async function runSimulation() {

  if (!features || !environment) {
    setSimulationError(
      "Analyze a location before running a simulation."
    );

    return;
  }

  setSimulationLoading(true);
  setSimulationError("");
  setSimulationResult(null);

  try {

    const requestBody = {

      surface_temperature:
        Number(
          features.surface_temperature
        ),

      air_temperature:
        Number(
          features.air_temperature
        ),

      heat_index:
        Number(
          features.heat_index
        ),

      ndvi:
        Number(
          features.ndvi
        ),

      wind_speed:
        Number(
          features.wind_speed
        ),

      total_precipitation:
        Number(
          features.total_precipitation
        ),

      land_cover:
        features.land_cover || "Unknown",

      ndvi_change:
        Number(ndviChange),

      surface_temperature_change:
        Number(surfaceTemperatureChange),

      wind_speed_change:
        Number(windSpeedChange)
    };


    const response = await fetch(
      `${API_BASE}/simulate`,
      {
        method: "POST",

        headers: {
          "Content-Type":
            "application/json"
        },

        body:
          JSON.stringify(requestBody)
      }
    );


    if (!response.ok) {

      let message =
        "Unable to run mitigation simulation.";

      try {

        const errorData =
          await response.json();

        if (errorData?.detail) {
          message =
            errorData.detail;
        }

      } catch {
        // Ignore invalid error JSON
      }

      throw new Error(message);
    }


    const data =
      await response.json();

    setSimulationResult(data);

  } catch (err) {

    console.error(
      "Simulation error:",
      err
    );

    setSimulationError(
      err.message ||
      "Unable to run mitigation simulation."
    );

  } finally {

    setSimulationLoading(false);
  }
}

// =====================================================
// LOCATION COMPARISON
// =====================================================

async function runComparison() {

  if (!environment) {
    setCompareError(
      "Analyze the primary location first."
    );

    return;
  }

  let lat;
  let lon;

  try {
    const resolvedPlace = await resolvePlaceName(
      comparePlaceName,
      false
    );

    lat = resolvedPlace.latitude;
    lon = resolvedPlace.longitude;

  } catch (err) {
    setCompareError(err.message);
    return;
  }

  if (
    Number.isNaN(lat) ||
    Number.isNaN(lon)
  ) {
    setCompareError(
      "Please enter valid comparison coordinates."
    );

    return;
  }

  setCompareLoading(true);
  setCompareError("");
  setCompareResult(null);

  try {
    const locationResponse = await fetch(
      `${API_BASE}/location?lat=${lat}&lon=${lon}`
    );

    let comparisonLocation = null;

    if (locationResponse.ok) {
      comparisonLocation =
        await locationResponse.json();
    }

    const params = new URLSearchParams({
      lat: String(lat),
      lon: String(lon)
    });

    if (analysisDate) {
      params.set("date", analysisDate);
    }

    const environmentResponse = await fetch(
      `${API_BASE}/environment?${params.toString()}`
    );

    if (!environmentResponse.ok) {
      throw new Error(
        "Unable to load comparison location."
      );
    }

    const comparisonEnvironment =
      await environmentResponse.json();

    setCompareResult({
      location: comparisonLocation,
      environment: comparisonEnvironment
    });

  } catch (err) {
    console.error(
      "Comparison error:",
      err
    );

    setCompareError(
      err.message ||
      "Unable to compare locations."
    );

  } finally {
    setCompareLoading(false);
  }
}

  // =====================================================
  // DATA
  // =====================================================

  const features =
    environment?.features || {};
  
    const liveFeatures =
  liveBaseline?.features || {};

const showComparison =
  Boolean(
    analysisDate &&
    liveBaseline &&
    environment &&
    features.mode === "historical"
  );

  const wardInfo =
    ward?.ward || {};

  const forecastDays =
    forecast?.forecast || [];

  const heatwave =
    forecast?.heatwave || {};

  const dashboardRisk = dashboard?.current_risk || {};
  const dashboardHealth = dashboard?.health_impact || {};
  const dashboardIntervention = dashboard?.intervention || {};
  const dashboardExplainability = dashboard?.explainable_heat_risk || {};
  const dashboardActionPlan = dashboard?.action_plan || {};
  const dashboardForecast = dashboard?.forecast || {};
  const dashboardAlert = dashboard?.alert || {};
  const dashboardAlertEscalation = dashboard?.alert_escalation || {};
  const dashboardWardAlerts = dashboard?.top_ward_alerts || {};
  const dashboardAnomaly = dashboard?.historical_heat_anomaly || {};
  
  const alertState = getAlertState(
    features.heat_risk_level,
    features.vulnerability_level,
    features.mortality_risk_level,
    heatwave.heatwave_detected
  );

  // =====================================================
  // RISK COLOR CLASS
  // =====================================================

  function getRiskClass(level) {
    if (!level) return "neutral";

    const value =
      level.toLowerCase();

    if (value.includes("high")) {
      return "high";
    }

    if (value.includes("moderate")) {
      return "moderate";
    }

    if (
      value.includes("low") ||
      value.includes("none")
    ) {
      return "low";
    }

    return "neutral";
  }

  function getAlertState(
  heatRiskLevel,
  vulnerabilityLevel,
  mortalityRiskLevel,
  heatwaveDetected
) {
  const heatRisk =
    String(heatRiskLevel || "").toLowerCase();

  const vulnerability =
    String(vulnerabilityLevel || "").toLowerCase();

  const mortality =
    String(mortalityRiskLevel || "").toLowerCase();

  if (heatwaveDetected) {
    return {
      type: "danger",
      icon: "🔥",
      title: "Heatwave Alert",
      message:
        "Forecast conditions indicate a heatwave event."
    };
  }

  if (
    heatRisk.includes("high") ||
    mortality.includes("high")
  ) {
    return {
      type: "danger",
      icon: "🚨",
      title: "High Heat Alert",
      message:
        "High heat-risk conditions require priority attention."
    };
  }

  if (
    heatRisk.includes("moderate") ||
    vulnerability.includes("moderate")
  ) {
    return {
      type: "warning",
      icon: "⚠️",
      title: "Heat Watch",
      message:
        "Moderate heat-stress conditions detected. Continue monitoring."
    };
  }

  return {
    type: "safe",
    icon: "✓",
    title: "Heat Conditions Stable",
    message:
      "No immediate high-risk heat condition detected."
  };
}

  function getScoreClass(score) {
  const value = Number(score);

  if (Number.isNaN(value)) {
    return "neutral";
  }

  if (value >= 75) {
    return "high";
  }

  if (value >= 50) {
    return "moderate";
  }

  return "low";
}

function formatScore(score) {
  const value = Number(score);

  if (Number.isNaN(value)) {
    return "--";
  }

  return value.toFixed(1);
}

  // =====================================================
  // FORMAT NUMBER
  // =====================================================

  function formatValue(value) {
  if (
    value === null ||
    value === undefined ||
    Number.isNaN(Number(value))
  ) {
    return "--";
  }

  const numericValue = Number(value);

  if (!Number.isFinite(numericValue)) {
    return "--";
  }

  return Number.isInteger(numericValue)
    ? numericValue
    : numericValue.toFixed(2);
}

  function formatDate(date) {
    if (!date) return "--";

    const parsed = new Date(`${date}T00:00:00`);

    if (Number.isNaN(parsed.getTime())) {
      return date;
    }

    return parsed.toLocaleDateString("en-IN", {
      day: "2-digit",
      month: "short"
    });
  }

  // =====================================================
  // RENDER
  // =====================================================

  return (
    <div className="app">

      {/* =================================================
          HEADER
          ================================================= */}

      <header className="header">

        <div className="brand">

          <div className="brand-icon">
            <img
              src="/favicon.svg"
              alt="HeatShield AI"
            />
          </div>

          <div>
            <h1>
              HeatShield AI
            </h1>

            <p>
              Urban Heat Risk Intelligence
            </p>
          </div>

        </div>

        <div className="header-right">

          <div className="location-badge">
            📍 {location?.city || "Location Analysis"}
          </div>

          <div className="status">

            <span className="status-dot"></span>

            System Online

          </div>

        </div>

      </header>


      {/* =================================================
          MAIN
          ================================================= */}

      <main className="dashboard">

        {/* =================================================
            HERO
            ================================================= */}

        <section className="hero-section">

          <div>

            <p className="eyebrow">
              {location?.city
              ? `${location.city.toUpperCase()} • HEAT INTELLIGENCE`
              : "LOCATION • HEAT INTELLIGENCE"}
            </p>

            <h2>
              Understand heat.
              <br />
              <span>Protect people.</span>
            </h2>

            <p className="hero-description">
              HeatShield AI combines live weather,
              satellite observations, environmental
              indicators and demographic data to
              assess urban heat risk and vulnerability.
            </p>

          </div>

          <div className="live-pill">

            <span className="pulse"></span>

            {analysisDate
              ? "HISTORICAL ANALYSIS"
              : "LIVE ANALYSIS"}

          </div>

        </section>

        <section className="main-grid">

          {/* LOCATION */}

          <div className="panel location-panel">

            <div className="panel-header">

              <div>
                <p className="panel-kicker">
                  ANALYSIS
                </p>

                <h3>
                  Location Intelligence
                </h3>
              </div>

              <span className="panel-symbol">
                📍
              </span>

            </div>


            <p className="panel-description">
              Enter a city, town or village and optionally select a date
              to analyze live or historical urban heat conditions.
            </p>


            <div className="coordinate-grid">

              <div className="input-group">

                <label>City, town or village</label>

                <input
                  type="text"
                  value={placeName}
                  placeholder="e.g. Bengaluru"
                  onChange={(e) =>
                    setPlaceName(e.target.value)
                  }
                />

              </div>


              <div className="input-group">

                <label>Analysis Date</label>

                <input
                  type="date"
                  value={analysisDate}
                  onChange={(e) =>
                    setAnalysisDate(e.target.value)
                  }
                />

                <small className="input-hint">
                  Leave empty for live analysis
                </small>

              </div>

            </div>


            <button
              className="analyze-button"
              onClick={() => loadDashboard()}
              disabled={loading}
            >

              {loading ? (
  <>
    <span className="loading-spinner"></span>
    Analyzing...
  </>
) : (
  "Analyze Location →"
)}

            </button>


            <div className="coordinate-display">

              <span>
                LAT {latitude}
              </span>

              <span>
                LON {longitude}
              </span>

              {location?.city && (
  <div className="coordinate-display">
    <span>
      📍 {location.city}
    </span>

    {location.state && (
      <span>
        {location.state}
      </span>
    )}
  </div>
)}

            </div>

          </div>


          {/* WARD */}

          <div className="panel ward-panel">

            <div className="panel-header">

              <div>
                <p className="panel-kicker">
                  SPATIAL INTELLIGENCE
                </p>

                <h3>
                  Current Ward
                </h3>
              </div>

              <span className="panel-symbol">
                🏙️
              </span>

            </div>


            {wardInfo.ward_name ? (

              <>

                <div className="ward-name">
                  {wardInfo.ward_name}
                </div>

                <div className="ward-meta">

                  <div>
                    <span>
                      WARD ID
                    </span>

                    <strong>
                      {wardInfo.ward_id}
                    </strong>
                  </div>

                  <div>
                    <span>
                      CORPORATION
                    </span>

                    <strong>
                      {wardInfo.corporation}
                    </strong>
                  </div>

                  <div>
                    <span>
                      ZONE
                    </span>

                    <strong>
                      {wardInfo.zone}
                    </strong>
                  </div>

                </div>


                <div className="ward-risk-grid">

  {/* WARD RISK */}

  <div className="ward-risk-item">

    <span>
      WARD RISK
    </span>

    <strong>
      {wardInfo.ward_risk_score ?? "--"}
    </strong>

    <small
      className={`ward-risk-level ${getRiskClass(
        wardInfo.ward_risk_level
      )}`}
    >
      {wardInfo.ward_risk_level || "Unknown"}
    </small>

  </div>


  {/* HEAT RISK */}

  <div className="ward-risk-item">

    <span>
      HEAT RISK
    </span>

    <strong>
      {wardInfo.heat_risk_score ?? "--"}
    </strong>

    <small>
      {wardInfo.heat_risk_level || "Unknown"}
    </small>

  </div>


  {/* VULNERABILITY */}

  <div className="ward-risk-item">

    <span>
      VULNERABILITY
    </span>

    <strong>
      {wardInfo.vulnerability_score ?? "--"}
    </strong>

    <small>
      {wardInfo.vulnerability_level || "Unknown"}
    </small>

  </div>


  {/* MORTALITY */}

  <div className="ward-risk-item">

    <span>
      MORTALITY RISK
    </span>

    <strong>
      {wardInfo.mortality_risk_score ?? "--"}
    </strong>

    <small>
      {wardInfo.mortality_risk_level || "Unknown"}
    </small>

  </div>

</div>

              </>

            ) : (

              <div className="empty-state">
                {loading
                  ? "Analyzing ward..."
                  : "Ward data unavailable for this location."}
              </div>

            )}

          </div>

        </section>

        



        {/* =================================================
            TOP WARD ALERTS
            ================================================= */}

        {dashboardWardAlerts?.top_wards?.length > 0 && (
          <section className="panel ward-alerts-panel">
            <div className="panel-header">
              <div>
                <p className="panel-kicker">CITY-WIDE INTELLIGENCE</p>
                <h3>Top Risk Wards</h3>
              </div>
              <span className="panel-symbol">🏙️</span>
            </div>
            <p className="panel-description">Highest-priority wards from the latest processed ward-risk analysis.</p>
            <div className="ward-alert-list">
              {dashboardWardAlerts.top_wards.slice(0, 5).map((item, index) => (
                <div className="ward-alert-row" key={item.ward_id || index}>
                  <span className="ward-rank">{String(index + 1).padStart(2, "0")}</span>
                  <div className="ward-alert-name"><strong>{item.ward_name || "Unknown Ward"}</strong><small>{item.alert_level || item.ward_risk_level || "--"}</small></div>
                  <strong className="ward-alert-score">{formatValue(item.ward_risk_score)}</strong>
                </div>
              ))}
            </div>
          </section>
        )}

        {/* =================================================
            ERROR
            ================================================= */}

        {error && (
  <div className="error-box">
    <div>
      <strong>Analysis Error</strong>
      <p>{error}</p>
    </div>

    <button
      type="button"
      onClick={() =>
        loadDashboard(latitude, longitude, analysisDate)
      }
    >
      Retry
    </button>
  </div>
)}


{/* =================================================
    HEAT RISK MAP
    ================================================= */}

<section className="panel map-panel">

  <div className="panel-header">

    <div>

      <p className="panel-kicker">
        GEOSPATIAL INTELLIGENCE
      </p>

      <h3>
        Heat Risk Map
      </h3>

    </div>

    <span className="panel-symbol">
      🗺️
    </span>

  </div>


  <p className="panel-description">

    Interactive visualization of the
  analyzed location and heat risk.

  </p>


  {latitude && longitude ? (

    <HeatMap
      latitude={latitude}
      longitude={longitude}
      heatRisk={features.heat_risk_score}
      heatLevel={features.heat_risk_level}
      city={location?.city}
      wardName={wardInfo.ward_name}
      onLocationSelect={(lat, lon) => {
        const newLatitude = lat.toFixed(6);
        const newLongitude = lon.toFixed(6);

        setLatitude(newLatitude);
        setLongitude(newLongitude);
        setPlaceName(
          `Selected location (${newLatitude}, ${newLongitude})`
        );

        loadDashboard(newLatitude,
  newLongitude,
  analysisDate);
      }}
          />

  ) : (

    <div className="empty-state">
      Map data unavailable.
    </div>

  )}

</section>


        {/* =================================================
            TOP RISK CARDS
            ================================================= */}

        {environment ? (
          <>
        <section className="risk-grid">

          {/* =================================================
    KEY RISK DRIVERS
    ================================================= */}


          

          {/* HEAT */}

          <div className="risk-card">

            <div className="card-top">

              <span className="card-label">
                CURRENT HEAT RISK
              </span>

              <span className="card-icon">
                🌡️
              </span>

            </div>

            <div className="risk-value">

              {loading
                ? "..."
                : formatValue(features.heat_risk_score)}

              <span className="risk-max">/100</span>

            </div>

            <div className="risk-progress">
              <div
                className={`risk-progress-fill ${getRiskClass(
                  features.heat_risk_level
                )}`}
                style={{
                  width: `${Math.min(
                    Number(features.heat_risk_score) || 0,
                    100
                  )}%`,
                }}
              ></div>
            </div>

            <div className="risk-bottom">

              <span
                className={`risk-badge ${getRiskClass(
                  features.heat_risk_level
                )}`}
              >
                {loading
                  ? "Analyzing"
                  : features.heat_risk_level || "Waiting"}
              </span>

            </div>

          <div className="risk-score-label">
            <span>Risk Score</span>
            <span>
              {loading ? "..." : formatValue(features.heat_risk_score)}
            </span>
          </div>

          </div>


          {/* VULNERABILITY */}

          <div className="risk-card">

            <div className="card-top">

              <span className="card-label">
                VULNERABILITY
              </span>

              <span className="card-icon">
                👥
              </span>

            </div>

            <div className="risk-value">

              {loading
                ? "..."
                : formatValue(features.vulnerability_score)}

              <span className="risk-max">/100</span>

            </div>

              <div className="risk-progress">
                <div
                  className={`risk-progress-fill ${getRiskClass(
                    features.vulnerability_level
                  )}`}
                  style={{
                    width: `${Math.min(
                      Number(features.vulnerability_score) || 0,
                      100
                    )}%`
                  }}
                ></div>
              </div>

            <div className="risk-bottom">

              <span
                className={`risk-badge ${getRiskClass(
                  features.vulnerability_level
                )}`}
              >
                {loading
                  ? "Analyzing"
                  : features.vulnerability_level || "Waiting"}
              </span>

            </div>

              <div className="risk-score-label">
                <span>Risk Score</span>
                <span>
                  {loading ? "..." : formatValue(features.vulnerability_score)}
                </span>
              </div>
          </div>


          {/* MORTALITY */}

          <div className="risk-card">

            <div className="card-top">

              <span className="card-label">
                MORTALITY RISK
              </span>

              <span className="card-icon">
                ❤️
              </span>

            </div>

            <div className="risk-value">

              {loading
                ? "..."
                : formatValue(features.mortality_risk_score)}

              <span className="risk-max">/100</span>

            </div>

            <div className="risk-progress">
              <div
                className={`risk-progress-fill ${getRiskClass(
                  features.mortality_risk_level
                )}`}
                style={{
                  width: `${Math.min(
                    Number(features.mortality_risk_score) || 0,
                    100
                  )}%`
                }}
              ></div>
            </div>

            <div className="risk-bottom">

              <span
                className={`risk-badge ${getRiskClass(
                  features.mortality_risk_level
                )}`}
              >
                {loading
                  ? "Analyzing"
                  : features.mortality_risk_level || "Waiting"}
              </span>

            </div>

              <div className="risk-score-label">
              <span>Risk Score</span>
              <span>
                {loading ? "..." : formatValue(features.mortality_risk_score)}
              </span>
            </div>
          </div>


          {/* THERMAL */}

          <div className="risk-card">

            <div className="card-top">

              <span className="card-label">
                THERMAL STRESS
              </span>

              <span className="card-icon">
                ☀️
              </span>

            </div>

            <div className="risk-value">

              {loading
                ? "..."
                : formatValue(features.thermal_stress_score)}

              <span className="risk-max">/100</span>

            </div>

            <div className="risk-progress">
              <div
                className={`risk-progress-fill ${getRiskClass(
                  features.thermal_stress_level
                )}`}
                style={{
                  width: `${Math.min(
                    Number(features.thermal_stress_score) || 0,
                    100
                  )}%`
                }}
              ></div>
            </div>

            <div className="risk-bottom">

              <span
                className={`risk-badge ${getRiskClass(
                  features.thermal_stress_level
                )}`}
              >
                {loading
                  ? "Analyzing"
                  : features.thermal_stress_level || "Waiting"}
              </span>

            </div>

            <div className="risk-score-label">
              <span>Stress Score</span>
              <span>
                {loading ? "..." : formatValue(features.thermal_stress_score)}
              </span>
            </div>

          </div>

        </section>

        {/* =================================================
    HEAT ALERT + ACTION CENTER
    ================================================= */}

{environment && (
  <section
    className={`panel alert-panel alert-${alertState.type}`}
  >

    <div className="alert-header">

      <div className="alert-title-group">

        <div className="alert-icon">
          {alertState.icon}
        </div>

        <div>

          <p className="panel-kicker">
            OPERATIONAL ALERT
          </p>

          <h3>
            {alertState.title}
          </h3>

        </div>

      </div>

      <span className="alert-status">
        {features.mode === "historical"
          ? "HISTORICAL"
          : "LIVE"}
      </span>

    </div>


    <p className="alert-message">
      {alertState.message}
    </p>

    {/* =================================================
        RISK SNAPSHOT
        ================================================= */}

    <div className="alert-metrics">

      <div>

        <span>
          HEAT RISK
        </span>

        <strong>
          {formatValue(
            features.heat_risk_score
          )}
        </strong>

        <small
          className={getRiskClass(
            features.heat_risk_level
          )}
        >
          {features.heat_risk_level || "--"}
        </small>

      </div>


      <div>

        <span>
          VULNERABILITY
        </span>

        <strong>
          {formatValue(
            features.vulnerability_score
          )}
        </strong>

        <small
          className={getRiskClass(
            features.vulnerability_level
          )}
        >
          {features.vulnerability_level || "--"}
        </small>

      </div>


      <div>

        <span>
          MORTALITY RISK
        </span>

        <strong>
          {formatValue(
            features.mortality_risk_score
          )}
        </strong>

        <small
          className={getRiskClass(
            features.mortality_risk_level
          )}
        >
          {features.mortality_risk_level || "--"}
        </small>

      </div>

    </div>


    {/* =================================================
        HEATWAVE STATUS
        ================================================= */}

    {heatwave.heatwave_detected && (

      <div className="alert-heatwave">

        <span>
          🔥
        </span>

        <div>

          <strong>
            Heatwave detected
          </strong>

          <p>
            {heatwave.heatwave_days ?? 0}
            {" "}
            consecutive day(s) identified
            in the forecast.
          </p>

        </div>

      </div>

    )}


    {/* =================================================
        PRIORITY ACTIONS
        ================================================= */}

    <div className="alert-actions">

      <div className="alert-actions-title">
        PRIORITY ACTIONS
      </div>

      {features.recommendations?.length ? (

        <div className="alert-action-list">

          {features.recommendations
            .slice(0, 3)
            .map((item, index) => (

              <div
                className="alert-action"
                key={index}
              >

                <span>
                  {String(
                    index + 1
                  ).padStart(2, "0")}
                </span>

                <p>
                  {item}
                </p>

              </div>

            ))}

        </div>

      ) : (

        <div className="alert-no-actions">
          No priority actions available.
        </div>

      )}

    </div>

  </section>
)}

          </>
        ) : !loading && !error ? (
          <div className="empty-state">
            <div className="empty-state-icon">🌡️</div>
            <strong>No analysis yet</strong>
            <p>
              Enter a location or click on the map to analyze heat risk.
            </p>
          </div>
        ) : null}

                {/* =================================================
            UNIFIED BACKEND INTELLIGENCE
            ================================================= */}

        {dashboard && (
          <section className="panel backend-intelligence-panel">
            <div className="panel-header">
              <div>
                <p className="panel-kicker">UNIFIED INTELLIGENCE</p>
                <h3>Heat Health Decision Center</h3>
              </div>
              <span className="panel-symbol">🧠</span>
            </div>

            <p className="panel-description">
              Combined environmental risk, health impact, population exposure and recommended action.
            </p>

            <div className="intelligence-grid">
              <div className="intelligence-card">
                <span>HOSPITALIZATION RISK</span>
                <strong>{formatValue(dashboardHealth.hospitalization_risk?.score)}</strong>
                <small className={getRiskClass(dashboardHealth.hospitalization_risk?.level)}>
                  {dashboardHealth.hospitalization_risk?.level || "--"}
                </small>
              </div>
              <div className="intelligence-card">
                <span>THERMAL STRESS</span>
                <strong>{formatValue(dashboardRisk.thermal_stress_score)}</strong>
                <small className={getRiskClass(dashboardRisk.thermal_stress_level)}>
                  {dashboardRisk.thermal_stress_level || "--"}
                </small>
              </div>
              <div className="intelligence-card">
                <span>POPULATION AT RISK</span>
                <strong>{formatValue(dashboardHealth.population_at_risk_percent)}%</strong>
                <small>{formatValue(dashboardHealth.population_at_risk)} people</small>
              </div>
              <div className="intelligence-card">
                <span>ACTION PRIORITY</span>
                <strong>{formatValue(dashboardActionPlan.action_priority_score)}</strong>
                <small className={getRiskClass(dashboardActionPlan.action_priority_level)}>
                  {dashboardActionPlan.action_priority_level || "--"}
                </small>
              </div>
            </div>

            <div className="decision-grid">
              <div className="decision-block alert-block">
                <div className="decision-title">🚨 ALERT STATUS</div>
                <div className="decision-value">{dashboardAlert.alert_level || "--"}</div>
                <p>{dashboardAlert.alert_message || "No alert message available."}</p>
                <small>{dashboardAlertEscalation.escalation_status || "--"}</small>
              </div>
              <div className="decision-block intervention-block">
                <div className="decision-title">📍 RECOMMENDED INTERVENTION</div>
                <div className="decision-value">{dashboardIntervention.cooling_intervention?.recommended_intervention || "--"}</div>
                <p>{dashboardIntervention.cooling_intervention?.level || "No intervention reason available."}</p>
              </div>
              <div className="decision-block action-block">
                <div className="decision-title">🎯 PRIORITY ACTIONS</div>
                <div className="decision-list">
                  {(dashboardActionPlan.priority_actions || []).slice(0, 3).map((item, index) => (
                    <div key={index}><span>{String(index + 1).padStart(2, "0")}</span><p>{item}</p></div>
                  ))}
                </div>
              </div>
            </div>

            <div className="forecast-intelligence">
              <div><span>FORECAST TREND</span><strong>{dashboardForecast.risk_trend?.trend || dashboardForecast.risk_trend || "--"}</strong></div>
              <div><span>RISK CHANGE</span><strong>{formatValue(dashboardForecast.risk_trend?.change)}</strong></div>
              <div><span>PEAK RISK</span><strong>{formatValue(dashboardForecast.peak_risk?.future_heat_risk_score ?? dashboardForecast.peak_risk)}</strong></div>
              <div><span>HEATWAVE</span><strong>{dashboardForecast.heatwave_detected ? "DETECTED" : "NONE"}</strong></div>
            </div>

            {dashboardExplainability.primary_reason && (
              <div className="primary-reason">
                <span>WHY THIS RISK?</span>
                <strong>{dashboardExplainability.primary_reason}</strong>
              </div>
            )}

            {dashboardAnomaly && dashboardAnomaly.temperature_anomaly !== undefined && (
              <div className="anomaly-strip">
                <span>HISTORICAL ANOMALY</span>
                <strong>{formatValue(dashboardAnomaly.temperature_anomaly)}°C</strong>
                <small>{dashboardAnomaly.anomaly_level || "--"}</small>
              </div>
            )}
          </section>
        )}


        {/* =================================================
            RISK DRIVER EXPLAINABILITY
            ================================================= */}

        <section className="panel explainability-panel">

          <div className="panel-header">

            <div>
              <p className="panel-kicker">
                EXPLAINABILITY
              </p>

              <h3>
                Why is this risk high?
              </h3>
            </div>

            <span className="panel-symbol">
              🔎
            </span>

          </div>


          <p className="panel-description">
            Key environmental and population signals
            influencing the current heat-risk assessment.
          </p>


          {/* ENVIRONMENTAL */}

          <div className="driver-section">

            <div className="driver-section-title">
              Environmental Drivers
            </div>


            <div className="driver-list">

              <div className="driver-row">

                <div className="driver-info">

                  <span>
                    🌡️ Temperature
                  </span>

                  <strong>
                    {loading
                      ? "..."
                      : formatScore(
                          features.temperature_score
                        )}
                  </strong>

                </div>

                <div className="driver-bar">

                  <div
                    className={`driver-fill ${getScoreClass(
                      features.temperature_score
                    )}`}
                    style={{
                      width: `${Math.min(
                        Number(
                          features.temperature_score
                        ) || 0,
                        100
                      )}%`
                    }}
                  ></div>

                </div>

              </div>


              <div className="driver-row">

                <div className="driver-info">

                  <span>
                    🔥 Heat Index
                  </span>

                  <strong>
                    {loading
                      ? "..."
                      : formatScore(
                          features.heat_index_score
                        )}
                  </strong>

                </div>

                <div className="driver-bar">

                  <div
                    className={`driver-fill ${getScoreClass(
                      features.heat_index_score
                    )}`}
                    style={{
                      width: `${Math.min(
                        Number(
                          features.heat_index_score
                        ) || 0,
                        100
                      )}%`
                    }}
                  ></div>

                </div>

              </div>


              <div className="driver-row">

                <div className="driver-info">

                  <span>
                    ☀️ WBGT
                  </span>

                  <strong>
                    {loading
                      ? "..."
                      : formatScore(
                          features.wbgt_score
                        )}
                  </strong>

                </div>

                <div className="driver-bar">

                  <div
                    className={`driver-fill ${getScoreClass(
                      features.wbgt_score
                    )}`}
                    style={{
                      width: `${Math.min(
                        Number(
                          features.wbgt_score
                        ) || 0,
                        100
                      )}%`
                    }}
                  ></div>

                </div>

              </div>


              <div className="driver-row">

                <div className="driver-info">

                  <span>
                    ☀️ Solar Radiation
                  </span>

                  <strong>
                    {loading
                      ? "..."
                      : formatScore(
                          features.radiation_score
                        )}
                  </strong>

                </div>

                <div className="driver-bar">

                  <div
                    className={`driver-fill ${getScoreClass(
                      features.radiation_score
                    )}`}
                    style={{
                      width: `${Math.min(
                        Number(
                          features.radiation_score
                        ) || 0,
                        100
                      )}%`
                    }}
                  ></div>

                </div>

              </div>

            </div>

          </div>


          {/* HUMAN EXPOSURE */}

          <div className="driver-section">

            <div className="driver-section-title">
              Human Exposure
            </div>


            <div className="driver-list">

              <div className="driver-row">

                <div className="driver-info">

                  <span>
                    👥 Population Density
                  </span>

                  <strong>
                    {loading
                      ? "..."
                      : formatScore(
                          features.population_density_score
                        )}
                  </strong>

                </div>

                <div className="driver-bar">

                  <div
                    className={`driver-fill ${getScoreClass(
                      features.population_density_score
                    )}`}
                    style={{
                      width: `${Math.min(
                        Number(
                          features.population_density_score
                        ) || 0,
                        100
                      )}%`
                    }}
                  ></div>

                </div>

              </div>


              <div className="driver-row">

                <div className="driver-info">

                  <span>
                    🧑‍🔧 Outdoor Worker Exposure
                  </span>

                  <strong>
                    {loading
                      ? "..."
                      : formatScore(
                          features.outdoor_worker_exposure_score
                        )}
                  </strong>

                </div>

                <div className="driver-bar">

                  <div
                    className={`driver-fill ${getScoreClass(
                      features.outdoor_worker_exposure_score
                    )}`}
                    style={{
                      width: `${Math.min(
                        Number(
                          features.outdoor_worker_exposure_score
                        ) || 0,
                        100
                      )}%`
                    }}
                  ></div>

                </div>

              </div>

            </div>

          </div>


          <div className="explainability-note">

            <span>
              ℹ️
            </span>

            <p>
              Higher values indicate stronger
              heat-stress or exposure signals.
              These values are component indicators,
              not percentage contributions to the
              final risk score.
            </p>

          </div>

        </section>

        {/* =================================================
            LOCATION + WARD
            ================================================= */}

{/* =================================================
    WHAT-IF MITIGATION SIMULATOR
    ================================================= */}

{environment && (
  <section className="panel simulation-panel">

    <div className="panel-header">

      <div>

        <p className="panel-kicker">
          SCENARIO INTELLIGENCE
        </p>

        <h3>
          What-If Mitigation Simulator
        </h3>

      </div>

      <span className="panel-symbol">
        🌳
      </span>

    </div>


    <p className="panel-description">

      Explore how selected environmental
      improvements could change the
      modeled heat-risk score.

    </p>


    {/* =================================================
        CONTROLS
        ================================================= */}

    <div className="simulation-controls">


      {/* VEGETATION */}

      <div className="simulation-control">

        <div className="simulation-control-header">

          <div>

            <span className="simulation-label">
              🌳 Vegetation Improvement
            </span>

            <small>
              Increase NDVI
            </small>

          </div>

          <strong>
            +{Number(ndviChange).toFixed(2)}
          </strong>

        </div>


        <input
          type="range"
          min="0"
          max="0.30"
          step="0.01"
          value={ndviChange}
          onChange={(e) =>
            setNdviChange(
              Number(e.target.value)
            )
          }
        />


        <div className="simulation-range-labels">

          <span>
            No change
          </span>

          <span>
            +0.30 NDVI
          </span>

        </div>

      </div>


      {/* SURFACE COOLING */}

      <div className="simulation-control">

        <div className="simulation-control-header">

          <div>

            <span className="simulation-label">
              🏠 Surface Cooling
            </span>

            <small>
              Reduce surface temperature
            </small>

          </div>

          <strong>
            −{Number(
              surfaceTemperatureChange
            ).toFixed(1)}°C
          </strong>

        </div>


        <input
          type="range"
          min="0"
          max="5"
          step="0.5"
          value={surfaceTemperatureChange}
          onChange={(e) =>
            setSurfaceTemperatureChange(
              Number(e.target.value)
            )
          }
        />


        <div className="simulation-range-labels">

          <span>
            No change
          </span>

          <span>
            −5°C
          </span>

        </div>

      </div>


      {/* VENTILATION */}

      <div className="simulation-control">

        <div className="simulation-control-header">

          <div>

            <span className="simulation-label">
              🌬️ Ventilation
            </span>

            <small>
              Increase wind / cooling potential
            </small>

          </div>

          <strong>
            +{Number(
              windSpeedChange
            ).toFixed(1)} m/s
          </strong>

        </div>


        <input
          type="range"
          min="0"
          max="3"
          step="0.1"
          value={windSpeedChange}
          onChange={(e) =>
            setWindSpeedChange(
              Number(e.target.value)
            )
          }
        />


        <div className="simulation-range-labels">

          <span>
            No change
          </span>

          <span>
            +3.0 m/s
          </span>

        </div>

      </div>

    </div>


    {/* =================================================
        SIMULATE BUTTON
        ================================================= */}

    <button
      className="simulation-button"
      onClick={runSimulation}
      disabled={
        simulationLoading ||
        loading ||
        !environment
      }
    >

      {simulationLoading ? (
        <>
          <span className="loading-spinner"></span>
          Simulating...
        </>
      ) : (
        <>
          Run Scenario →
        </>
      )}

    </button>


    {/* =================================================
        ERROR
        ================================================= */}

    {simulationError && (

      <div className="simulation-error">

        ⚠️ {simulationError}

      </div>

    )}


    {/* =================================================
        RESULT
        ================================================= */}

    {simulationResult && (

      <div className="simulation-result">


        <div className="simulation-result-header">

          <div>

            <span>
              SCENARIO RESULT
            </span>

            <strong>
              Modeled Heat-Risk Change
            </strong>

          </div>

          <span className="scenario-badge">
            EXPLORATORY
          </span>

        </div>


        <div className="simulation-score-grid">


          {/* CURRENT */}

          <div className="simulation-score-card">

            <span>
              CURRENT
            </span>

            <strong>
              {Number(
                simulationResult.current
                  ?.heat_risk_score
              ).toFixed(1)}
            </strong>

            <small
              className={`simulation-level ${getRiskClass(
                simulationResult.current
                  ?.heat_risk_level
              )}`}
            >
              {
                simulationResult.current
                  ?.heat_risk_level
              }
            </small>

          </div>


          <div className="simulation-arrow">
            →
          </div>


          {/* SCENARIO */}

          <div className="simulation-score-card scenario">

            <span>
              SCENARIO
            </span>

            <strong>
              {Number(
                simulationResult.scenario
                  ?.heat_risk_score
              ).toFixed(1)}
            </strong>

            <small
              className={`simulation-level ${getRiskClass(
                simulationResult.scenario
                  ?.heat_risk_level
              )}`}
            >
              {
                simulationResult.scenario
                  ?.heat_risk_level
              }
            </small>

          </div>

        </div>


        {/* CHANGE */}

        <div
          className={`simulation-change ${
            simulationResult.change
              ?.direction === "reduced"
              ? "simulation-change-positive"
              : simulationResult.change
                  ?.direction === "increased"
              ? "simulation-change-negative"
              : ""
          }`}
        >

          <div>

            <span>
              RISK CHANGE
            </span>

            <strong>

              {simulationResult.change
                ?.direction === "reduced"
                ? "↓ "
                : simulationResult.change
                    ?.direction === "increased"
                ? "↑ "
                : "→ "}

              {Math.abs(
                Number(
                  simulationResult.change
                    ?.absolute || 0
                )
              ).toFixed(2)}

              {" "}points

            </strong>

          </div>


          <div>

            <span>
              PERCENTAGE
            </span>

            <strong>

              {simulationResult.change
                ?.direction === "reduced"
                ? "−"
                : simulationResult.change
                    ?.direction === "increased"
                ? "+"
                : ""}

              {Math.abs(
                Number(
                  simulationResult.change
                    ?.percentage || 0
                )
              ).toFixed(2)}%

            </strong>

          </div>

        </div>


        {/* SCENARIO INPUTS */}

        <div className="scenario-summary">

          <div>

            <span>
              NDVI
            </span>

            <strong>
              {Number(
                features.ndvi
              ).toFixed(2)}
              {" → "}
              {Number(
                simulationResult.scenario
                  ?.ndvi
              ).toFixed(2)}
            </strong>

          </div>


          <div>

            <span>
              SURFACE TEMP
            </span>

            <strong>
              {Number(
                features.surface_temperature
              ).toFixed(1)}°C
              {" → "}
              {Number(
                simulationResult.scenario
                  ?.surface_temperature
              ).toFixed(1)}°C
            </strong>

          </div>


          <div>

            <span>
              WIND
            </span>

            <strong>
              {Number(
                features.wind_speed
              ).toFixed(1)}
              {" → "}
              {Number(
                simulationResult.scenario
                  ?.wind_speed
              ).toFixed(1)}
              {" m/s"}
            </strong>

          </div>

        </div>


        <div className="simulation-note">

          ℹ️{" "}

          <span>
            This is an exploratory scenario produced
            by recomputing the existing heat-risk engine
            with adjusted environmental inputs. It is
            not a guaranteed real-world intervention outcome.
          </span>

        </div>

      </div>

    )}

  </section>
)}
         
       

        {/* =================================================
            LOCATION COMPARISON
            ================================================= */}

        {environment && (
          <section className="panel comparison-locations-panel">

            <div className="panel-header">

              <div>

                <p className="panel-kicker">
                  COMPARATIVE INTELLIGENCE
                </p>

                <h3>
                  Location Comparison
                </h3>

              </div>

              <span className="panel-symbol">
                ⚖️
              </span>

            </div>


            <p className="panel-description">

              Compare the analyzed location with another
              location using the same HeatShield AI metrics.

            </p>


            <div className="comparison-input-grid">

              <div className="input-group">

                <label>
                  City, town or village
                </label>

                <input
                  type="text"
                  value={comparePlaceName}
                  placeholder="e.g. Hyderabad"
                  onChange={(e) =>
                    setComparePlaceName(e.target.value)
                  }
                />

              </div>


            </div>


            <button
              type="button"
              className="comparison-button"
              onClick={runComparison}
              disabled={
                compareLoading ||
                loading
              }
            >

              {compareLoading ? (
                <>
                  <span className="loading-spinner"></span>
                  Comparing...
                </>
              ) : (
                "Compare Locations →"
              )}

            </button>


            {compareError && (

              <div className="comparison-error">
                ⚠️ {compareError}
              </div>

            )}


            {compareResult && (

              <div className="comparison-result">

                <div className="comparison-location-header">

                  <div>

                    <span>
                      PRIMARY LOCATION
                    </span>

                    <strong>
                      {location?.city ||
                        "Selected Location"}
                    </strong>

                  </div>


                  <div className="comparison-vs">
                    VS
                  </div>


                  <div>

                    <span>
                      COMPARISON LOCATION
                    </span>

                    <strong>
                      {compareResult.location?.city ||
                        "Selected Location"}
                    </strong>

                  </div>

                </div>


                <div className="comparison-metrics">

                  <div className="comparison-metric-row">

                    <span>
                      Heat Risk
                    </span>

                    <strong>
                      {formatValue(features.heat_risk_score)}
                    </strong>

                    <strong>
                      {formatValue(
                        compareResult.environment
                          ?.features
                          ?.heat_risk_score
                      )}
                    </strong>

                  </div>


                  <div className="comparison-metric-row">

                    <span>
                      Vulnerability
                    </span>

                    <strong>
                      {formatValue(features.vulnerability_score)}
                    </strong>

                    <strong>
                      {formatValue(
                        compareResult.environment
                          ?.features
                          ?.vulnerability_score
                      )}
                    </strong>

                  </div>


                  <div className="comparison-metric-row">

                    <span>
                      Mortality Risk
                    </span>

                    <strong>
                      {formatValue(features.mortality_risk_score)}
                    </strong>

                    <strong>
                      {formatValue(
                        compareResult.environment
                          ?.features
                          ?.mortality_risk_score
                      )}
                    </strong>

                  </div>


                  <div className="comparison-metric-row">

                    <span>
                      Thermal Stress
                    </span>

                    <strong>
                      {formatValue(features.thermal_stress_score)}
                    </strong>

                    <strong>
                      {formatValue(
                        compareResult.environment
                          ?.features
                          ?.thermal_stress_score
                      )}
                    </strong>

                  </div>


                  <div className="comparison-metric-row">

                    <span>
                      NDVI
                    </span>

                    <strong>
                      {formatValue(features.ndvi)}
                    </strong>

                    <strong>
                      {formatValue(
                        compareResult.environment
                          ?.features
                          ?.ndvi
                      )}
                    </strong>

                  </div>


                  <div className="comparison-metric-row">

                    <span>
                      Surface Temperature
                    </span>

                    <strong>
                      {formatValue(features.surface_temperature)}°C
                    </strong>

                    <strong>
                      {formatValue(
                        compareResult.environment
                          ?.features
                          ?.surface_temperature
                      )}°C
                    </strong>

                  </div>

                </div>


                {(() => {

                  const primaryRisk =
                    Number(features.heat_risk_score);

                  const comparisonRisk =
                    Number(
                      compareResult.environment
                        ?.features
                        ?.heat_risk_score
                    );

                  let priority =
                    "SIMILAR RISK";

                  if (
                    Number.isFinite(primaryRisk) &&
                    Number.isFinite(comparisonRisk)
                  ) {

                    if (
                      primaryRisk >
                      comparisonRisk + 2
                    ) {

                      priority =
                        location?.city ||
                        "Primary location";

                    } else if (
                      comparisonRisk >
                      primaryRisk + 2
                    ) {

                      priority =
                        compareResult.location?.city ||
                        "Comparison location";

                    }

                  }

                  return (

                    <div className="comparison-priority">

                      <span>
                        HIGHER HEAT-RISK PRIORITY
                      </span>

                      <strong>
                        {priority}
                      </strong>

                    </div>

                  );

                })()}


                <div className="comparison-note">

                  Same HeatShield AI analysis framework
                  applied to both locations.

                </div>

              </div>

            )}

          </section>
        )}


        {/* =================================================
            ENVIRONMENT SNAPSHOT
            ================================================= */}

        {environment && (
          <>
        <section className="panel environment-panel">

          <div className="panel-header">

            <div>

              <p className="panel-kicker">
                ENVIRONMENT DATA
              </p>

              <h3>
                Environmental Snapshot
              </h3>

            </div>

            <span className="data-source">
  {loading
    ? "ANALYZING..."
    : features.mode === "historical"
    ? "HISTORICAL"
    : "LIVE"}
</span>

          </div>

          {environment && (
  <div className="analysis-date-info">

    <div>
      <span>ANALYSIS MODE</span>

      <strong>
        {features.mode === "historical"
          ? "Historical"
          : "Live"}
      </strong>
    </div>

    <div>
      <span>REQUESTED DATE</span>

      <strong>
        {analysisDate || "Current"}
      </strong>
    </div>

    <div>
      <span>LANDSAT OBSERVATION</span>

      <strong>
        {features.satellite_date || "--"}
      </strong>
    </div>

  </div>
)}


          <div className="environment-grid">

            <div className="environment-item">
              <span>Air Temperature</span>
              <strong>
                {loading ? "--" : formatValue(features.air_temperature)}°C
              </strong>
            </div>

            <div className="environment-item">
              <span>Heat Index</span>
              <strong>
                {loading ? "--" : formatValue(features.heat_index)}°C
              </strong>
            </div>

            <div className="environment-item">
              <span>WBGT</span>
              <strong>
                {loading ? "--" : formatValue(features.wbgt)}°C
              </strong>
            </div>

            <div className="environment-item">
              <span>Humidity</span>
              <strong>
                {loading ? "--" : formatValue(features.relative_humidity)}%
              </strong>
            </div>

            <div className="environment-item">
              <span>Wind Speed</span>
              <strong>
                {loading ? "--" : formatValue(features.wind_speed)} m/s
              </strong>
            </div>

            <div className="environment-item">
              <span>Surface Temperature</span>
              <strong>
                {loading ? "--" : formatValue(features.surface_temperature)}°C
              </strong>
            </div>

            <div className="environment-item">
              <span>NDVI</span>
              <strong>
                {loading ? "--" : formatValue(features.ndvi)}
              </strong>
            </div>

            <div className="environment-item">
              <span>Land Cover</span>
              <strong>
                {loading ? "--" : features.land_cover ?? "--"}
              </strong>
            </div>

          </div>

          {(analysisDate || features.satellite_date) && (
            <div className="data-date-info">
              <span>
                {analysisDate
                  ? `Requested date: ${analysisDate}`
                  : "Requested date: Live"}
              </span>

              {features.satellite_date && (
                <span>
                  Satellite observation: {features.satellite_date}
                </span>
              )}
            </div>
          )}

          {/* =================================================
              FORECAST TREND
              ================================================= */}

          {forecastDays.length > 1 && (
            <div className="forecast-trend">
              <div className="forecast-trend-header">
                <span>RISK TREND</span>
                <strong>5-Day Outlook</strong>
              </div>

              <div className="trend-chart">
                {forecastDays.map((day, index) => {
                  const score = Math.min(
                    Number(day.future_heat_risk_score) || 0,
                    100
                  );

                  return (
                    <div className="trend-point" key={day.date}>
                      <div className="trend-score">{score.toFixed(1)}</div>

                      <div className="trend-bar-wrapper">
                        <div
                          className={`trend-bar ${getRiskClass(
                            day.future_heat_risk_level
                          )}`}
                          style={{ height: `${Math.max(score, 4)}%` }}
                        />
                      </div>

                      <small>{index === 0 ? "Today" : day.date.slice(5)}</small>
                    </div>
                  );
                })}
              </div>
            </div>
          )}

        </section>


        {/* =================================================
            FORECAST
            ================================================= */}

        <section className="panel forecast-panel">

          <div className="panel-header">

            <div>

              <p className="panel-kicker">
                PREDICTIVE INTELLIGENCE
              </p>

              <h3>
                5-Day Heat Risk Forecast
              </h3>

            </div>

            <span className="data-source">
              5 DAYS
            </span>

          </div>


          {forecastDays.length > 0 ? (

            <div className="forecast-grid">

              {forecastDays.map(
                (day, index) => (

                  <div
                    className="forecast-day"
                    key={day.date}
                  >

                    <div className="forecast-date">
                      {index === 0
                        ? "TODAY"
                        : formatDate(day.date)}
                    </div>

                  <div className="forecast-temp">
{formatValue(day.air_temperature)}°C
</div>

<div className="forecast-label">
  HEAT RISK
</div>

<div className="forecast-score">
  {formatValue(day.future_heat_risk_score)}
  <span>/100</span>
</div>

                    <div className="forecast-bar">

                      <div
                        className={`forecast-fill ${getRiskClass(
                          day.future_heat_risk_level
                        )}`}
                        style={{
                          width: `${Math.min(
                            Number(
                              day.future_heat_risk_score
                            ) || 0,
                            100
                          )}%`
                        }}
                      ></div>

                    </div>

                    <span
                      className={`forecast-risk ${getRiskClass(
                        day.future_heat_risk_level
                      )}`}
                    >
                      {day.future_heat_risk_level}
                    </span>

                    <small>
                      HI {formatValue(day.heat_index)}°C
                    </small>

                    <small>
  💧 RH {day.relative_humidity ?? "--"}%
</small>

                  </div>

                )
              )}

            </div>

          ) : (

            <div className="empty-state">
              {loading
                ? "Generating 5-day forecast..."
                : "Forecast unavailable."}
            </div>

          )}

        </section>


        {/* =================================================
            HEATWAVE + RECOMMENDATIONS
            ================================================= */}

        <section className="bottom-grid">

          {/* HEATWAVE */}

          <div className="panel">

            <div className="panel-header">

              <div>

                <p className="panel-kicker">
                  EARLY WARNING
                </p>

                <h3>
                  Heatwave Detection
                </h3>

              </div>

              <span className="panel-symbol">
                🔥
              </span>

            </div>


            <div
              className={`heatwave-box ${
                heatwave.heatwave_detected
                  ? "heatwave-danger"
                  : "heatwave-safe"
              }`}
            >

              <div className="heatwave-icon">

                {heatwave.heatwave_detected
                  ? "🔥"
                  : "✓"}

              </div>

              <div>

  {loading ? (
  <>
    <span className="loading-spinner"></span>
    Analyzing Heatwave Risk...
  </>
) : (
  heatwave.heatwave_detected
    ? "Heatwave Detected"
    : "No Heatwave Detected"
)}

                <p>
  {loading
    ? "Evaluating forecast conditions..."
    : heatwave.heatwave_detected
    ? `${heatwave.heatwave_days} consecutive day(s) detected.`
    : "Current forecast does not indicate a heatwave event."}
</p>

              </div>

            </div>


            <div className="heatwave-meta">

              <div>
                <span>
                  SEVERITY
                </span>

                <strong>
  {loading
    ? "..."
    : heatwave.heatwave_severity || "None"}
</strong>
              </div>

              <div>
                <span>
                  DAYS
                </span>

                <strong>
                  {loading ? "..." : heatwave.heatwave_days ?? 0}
                </strong>
              </div>

            </div>

          </div>


          {/* RECOMMENDATIONS */}

          <div className="panel">

            <div className="panel-header">

              <div>

                <p className="panel-kicker">
                  DECISION SUPPORT
                </p>

                <h3>
                  AI Recommendations
                </h3>

              </div>

              <span className="panel-symbol">
                🧠
              </span>

            </div>


            {features.recommendations?.length ? (

              <div className="recommendation-list">

                {features.recommendations.map(
                  (item, index) => (

                    <div
                      className="recommendation"
                      key={index}
                    >

                      <span>
                        {String(index + 1).padStart(
                          2,
                          "0"
                        )}
                      </span>

                      <p>
                        {item}
                      </p>

                    </div>

                  )
                )}

              </div>

            ) : (
              loading ? (
                <div className="loading-state">
                  <span className="loading-spinner"></span>
                  Generating recommendations...
                </div>
              ) : (
                <div className="empty-state">
                  Recommendations unavailable.
                </div>
              )
            )}

          </div>

        </section>

        {/* =================================================
              LIVE VS HISTORICAL COMPARISON
              ================================================= */}

          {showComparison && (
            <section className="panel comparison-panel">
              <div className="panel-header">
                <div>
                  <p className="panel-kicker">TEMPORAL INTELLIGENCE</p>
                  <h3>Live vs Historical</h3>
                </div>

                <span className="panel-symbol">📊</span>
              </div>

              <p className="panel-description">
                Compare the current live conditions with the selected historical
                analysis.
              </p>

              <div className="comparison-table">
                <div className="comparison-row comparison-header">
                  <span>METRIC</span>
                  <span>LIVE</span>
                  <span>HISTORICAL</span>
                </div>

                <div className="comparison-row">
                  <span>Air Temperature</span>
                  <strong>{liveFeatures.air_temperature ?? "--"}°C</strong>
                  <strong>{features.air_temperature ?? "--"}°C</strong>
                </div>

                <div className="comparison-row">
                  <span>Heat Index</span>
                  <strong>{liveFeatures.heat_index ?? "--"}°C</strong>
                  <strong>{features.heat_index ?? "--"}°C</strong>
                </div>

                <div className="comparison-row">
                  <span>Surface Temperature</span>
                  <strong>{liveFeatures.surface_temperature ?? "--"}°C</strong>
                  <strong>{features.surface_temperature ?? "--"}°C</strong>
                </div>

                <div className="comparison-row">
                  <span>WBGT</span>
                  <strong>{liveFeatures.wbgt ?? "--"}°C</strong>
                  <strong>{features.wbgt ?? "--"}°C</strong>
                </div>

                <div className="comparison-row">
                  <span>NDVI</span>
                  <strong>{liveFeatures.ndvi ?? "--"}</strong>
                  <strong>{features.ndvi ?? "--"}</strong>
                </div>

                <div className="comparison-row comparison-highlight">
                  <span>Heat Risk</span>
                  <strong>{liveFeatures.heat_risk_score ?? "--"}</strong>
                  <strong>{features.heat_risk_score ?? "--"}</strong>
                </div>
              </div>

              <div className="comparison-dates">
                <span>Live: Current</span>
                <span>Historical: {analysisDate}</span>
              </div>
            </section>
          )}


        {/* =================================================
            DATA SOURCES
            ================================================= */}

        <section className="sources-section">

          <div>

            <p className="panel-kicker">
              DATA FOUNDATION
            </p>

            <h3>
              Multi-source intelligence
            </h3>

          </div>

<div className="source-list">

  <span>
    🌦{" "}
    {features.data_sources?.weather === "ERA5"
      ? "ERA5 Historical Weather"
      : "Live Weather API"}
  </span>

  <span>
    🛰{" "}
    {features.data_sources?.satellite ||
      "Landsat 8"}
  </span>

  <span>
    🌳{" "}
    {features.data_sources?.land_cover ||
      "ESA WorldCover"}
  </span>

  <span>
    👥{" "}
    {features.data_sources?.population ||
      "WorldPop"}
  </span>

  <span>
    📐 Google Earth Engine
  </span>

</div>

<div className="source-description">

  {features.mode === "historical"
    ? "Historical analysis combines ERA5 weather data with the nearest valid Landsat observation around the selected date."
    : "Live analysis combines current weather observations with the latest valid satellite and population data."}

</div>

        </section>

          </>
        )}

      </main>


      {/* =================================================
          FOOTER
          ================================================= */}

      <footer className="footer">

        <div>
          <strong>
            HeatShield AI
          </strong>

          <span>
            Urban Heat Risk Intelligence
          </span>
        </div>

        <span>
          {location?.city || "Selected Location"} • AI-powered heat resilience
        </span>

      </footer>

    </div>
  );
}

export default App;
