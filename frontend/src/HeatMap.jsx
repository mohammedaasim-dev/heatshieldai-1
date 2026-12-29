import {
  MapContainer,
  TileLayer,
  Marker,
  Circle,
  Popup,
  useMap,
  useMapEvents
} from "react-leaflet";

import L from "leaflet";

import "leaflet/dist/leaflet.css";


// Fix default Leaflet marker icons
delete L.Icon.Default.prototype._getIconUrl;

L.Icon.Default.mergeOptions({
  iconRetinaUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png",

  iconUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png",

  shadowUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png"
});


// =====================================================
// MAP CENTER UPDATER
// =====================================================

function MapUpdater({ latitude, longitude }) {
  const map = useMap();

  map.setView(
    [latitude, longitude],
    12
  );

  return null;
}


// =====================================================
// MAP CLICK HANDLER
// =====================================================

function MapClickHandler({ onLocationSelect }) {
  useMapEvents({
    click(e) {
      onLocationSelect(
        e.latlng.lat,
        e.latlng.lng
      );
    }
  });

  return null;
}


// =====================================================
// MAP INSTRUCTION
// =====================================================

function MapInstruction() {
  return (
    <div className="map-instruction">
      📍 Click anywhere on the map to analyze that location
    </div>
  );
}


// =====================================================
// HEAT MAP
// =====================================================

function HeatMap({
  latitude,
  longitude,
  heatRisk,
  heatLevel,
  city,
  wardName,
  onLocationSelect
}) {

  const lat = Number(latitude);
  const lon = Number(longitude);
  const risk = Number(heatRisk) || 0;


  // Risk circle radius
  const radius =
    500 + risk * 25;


  return (
    <div className="heat-map-wrapper">

      <MapContainer
        center={[lat, lon]}
        zoom={12}
        scrollWheelZoom={true}
        className="heat-map"
      >

        <TileLayer
          attribution='Tiles &copy; Esri &mdash; Source: Esri, DeLorme, NAVTEQ, USGS, Intermap, iPC, NRCAN, Esri Japan, METI, Esri China (Hong Kong), Esri (Thailand), TomTom'
          url="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}"
        />


        <MapUpdater
          latitude={lat}
          longitude={lon}
        />


        <MapClickHandler
          onLocationSelect={onLocationSelect}
        />


        {/* LOCATION */}

        <Marker
          position={[lat, lon]}
        >

          <Popup>

            <strong>
              {city || "Selected Location"}
            </strong>

            <br />

            Heat Risk:
            {" "}
            {risk.toFixed(2)}

            <br />

            Level:
            {" "}
            {heatLevel || "Unknown"}

            {wardName && (
              <>
                <br />
                Ward:
                {" "}
                {wardName}
              </>
            )}

          </Popup>

        </Marker>


        {/* HEAT RISK AREA */}

        <Circle
          center={[lat, lon]}
          radius={radius}
          pathOptions={{
            color:
              risk >= 70
                ? "#ef4444"
                : risk >= 50
                ? "#f97316"
                : risk >= 30
                ? "#f59e0b"
                : "#22c55e",

            fillColor:
              risk >= 70
                ? "#ef4444"
                : risk >= 50
                ? "#f97316"
                : risk >= 30
                ? "#f59e0b"
                : "#22c55e",

            fillOpacity: 0.25,
            weight: 2
          }}
        />

      </MapContainer>


      {/* MAP INSTRUCTION */}

      <MapInstruction />

      <div className="map-legend">
  <div className="legend-title">HEAT RISK</div>

  <div className="legend-item">
    <span className="legend-dot low"></span>
    <span>Low</span>
  </div>

  <div className="legend-item">
    <span className="legend-dot moderate"></span>
    <span>Moderate</span>
  </div>

  <div className="legend-item">
    <span className="legend-dot high"></span>
    <span>High</span>
  </div>

  <div className="legend-item">
    <span className="legend-dot very-high"></span>
    <span>Very High</span>
  </div>
</div>

    </div>
  );
}


export default HeatMap;