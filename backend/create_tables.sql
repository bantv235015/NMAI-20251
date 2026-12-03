-- 1. Tạo database
CREATE DATABASE nmai_mapdb;
\c nmai_mapdb;

-- 2. Kích hoạt PostGIS (dùng cho dữ liệu không gian)
CREATE EXTENSION IF NOT EXISTS postgis;

-- 3. Bảng lưu thông tin các nút (điểm) trên bản đồ
CREATE TABLE nodes (
    id SERIAL PRIMARY KEY,
    osm_id BIGINT UNIQUE,
    name VARCHAR(255),
    geom GEOGRAPHY(Point, 4326) NOT NULL
);

-- 4. Bảng lưu thông tin các tuyến đường (cạnh nối giữa các điểm)
CREATE TABLE edges (
    id SERIAL PRIMARY KEY,
    osm_id BIGINT,
    source BIGINT REFERENCES nodes(osm_id),
    target BIGINT REFERENCES nodes(osm_id),
    distance DOUBLE PRECISION,
    road_type VARCHAR(50),
    speed_limit DOUBLE PRECISION,
    geom GEOGRAPHY(LineString, 4326)
);

-- 5. Bảng lưu thông tin tình trạng giao thông (tắc đường, ngập, cấm đường)
CREATE TABLE traffic_conditions (
    id SERIAL PRIMARY KEY,
    edge_id INT REFERENCES edges(id),
    congestion_level INT CHECK (congestion_level BETWEEN 0 AND 5),
    flood_level INT CHECK (flood_level BETWEEN 0 AND 5),
    restricted BOOLEAN DEFAULT FALSE,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 6. Bảng lưu thông tin phương tiện
CREATE TABLE vehicles (
    id SERIAL PRIMARY KEY,
    type VARCHAR(50),  -- ví dụ: 'xe máy', 'xe đạp', 'ô tô', 'đi bộ'
    avg_speed DOUBLE PRECISION, -- km/h
    restricted_roads VARCHAR(255)  -- ví dụ: 'cao tốc', 'hầm', 'đường cấm xe máy'
);

-- 7. Bảng lưu lịch sử tìm kiếm của người dùng
CREATE TABLE search_history (
    id SERIAL PRIMARY KEY,
    start_point BIGINT REFERENCES nodes(osm_id),
    end_point BIGINT REFERENCES nodes(osm_id),
    vehicle_id INT REFERENCES vehicles(id),
    selected_route JSONB,
    travel_time DOUBLE PRECISION,
    searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 8. Thêm dữ liệu phương tiện mặc định
INSERT INTO vehicles (type, avg_speed, restricted_roads)
VALUES
('xe máy', 35, 'cao tốc'),
('ô tô', 45, NULL),
('xe đạp', 15, NULL),
('đi bộ', 5, 'cao tốc, hầm');

-- 9. Gợi ý index để tối ưu truy vấn
CREATE INDEX idx_nodes_geom ON nodes USING GIST (geom);
CREATE INDEX idx_edges_geom ON edges USING GIST (geom);
CREATE INDEX idx_traffic_conditions_edge_id ON traffic_conditions(edge_id);
