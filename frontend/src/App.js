import React, { useState } from "react";
import SearchForm from "./components/SearchForm";
import MapView from "./components/MapView";
import AdminPanel from "./components/AdminPanel";
import "./styles/main.css";

export default function App() {
  const [route, setRoute] = useState([]);
  const [mode, setMode] = useState("user");

  return (
    <div className="container">
      <h1>🧭 Hệ thống tìm đường thông minh NMAI</h1>
      <button onClick={() => setMode(mode === "user" ? "admin" : "user")}>
        Chuyển sang chế độ {mode === "user" ? "Quản trị viên" : "Người dùng"}
      </button>

      {mode === "user" ? (
        <>
          <SearchForm setRoute={setRoute} />
          <MapView route={route} />
        </>
      ) : (
        <AdminPanel />
      )}
    </div>
  );
}
