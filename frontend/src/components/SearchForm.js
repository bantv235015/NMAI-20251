import React, { useState } from "react";
import axios from "axios";

export default function SearchForm({ setRoute }) {
  const [start, setStart] = useState("");
  const [end, setEnd] = useState("");
  const [vehicle, setVehicle] = useState("xe máy");
  const [algorithm, setAlgorithm] = useState("A*");

  const handleSubmit = async (e) => {
    e.preventDefault();
    const response = await axios.post("http://127.0.0.1:5000/api/search", {
      start: start.split(",").map(Number),
      end: end.split(",").map(Number),
      vehicle,
      algorithm,
    });
    setRoute(response.data);
  };

  return (
    <form onSubmit={handleSubmit}>
      <label>Điểm bắt đầu (lat, lon):</label>
      <input value={start} onChange={(e) => setStart(e.target.value)} placeholder="21.03,105.84" />
      <label>Điểm kết thúc (lat, lon):</label>
      <input value={end} onChange={(e) => setEnd(e.target.value)} placeholder="21.00,105.85" />
      <label>Phương tiện:</label>
      <select value={vehicle} onChange={(e) => setVehicle(e.target.value)}>
        <option>xe máy</option>
        <option>ô tô</option>
        <option>xe đạp</option>
        <option>đi bộ</option>
      </select>
      <label>Thuật toán:</label>
      <select value={algorithm} onChange={(e) => setAlgorithm(e.target.value)}>
        <option>A*</option>
        <option>BFS</option>
        <option>DFS</option>
        <option>DLS</option>
      </select>
      <button type="submit">Tìm đường</button>
    </form>
  );
}
