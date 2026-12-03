def estimate_time(G, path, vehicle):
    """Ước lượng thời gian di chuyển theo phương tiện."""
    if not path or len(path) < 2:
        return 0
    total_dist = 0
    for u, v in zip(path[:-1], path[1:]):
        data = min(G.get_edge_data(u, v).values(), key=lambda x: x['length'])
        total_dist += data.get('length', 0)

    # tốc độ trung bình (m/s)
    speed = {
        "xe máy": 10,
        "ô tô": 15,
        "xe đạp": 5,
        "đi bộ": 1.4
    }.get(vehicle, 10)

    time_sec = total_dist / speed
    return round(time_sec / 60, 1)  # phút
