import React from "react";
import { MapContainer, TileLayer, Polyline } from "react-leaflet";

export default function MapView({ route }) {
  return (
    <MapContainer center={[21.03, 105.85]} zoom={12} style={{ height: "600px", width: "100%" }}>
      <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
      {route?.path && <Polyline positions={route.path} color="blue" />}
    </MapContainer>
  );
}
