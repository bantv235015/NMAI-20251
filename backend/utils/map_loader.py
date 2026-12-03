import osmnx as ox

def load_map(filepath):
    """Tải bản đồ Hà Nội (hoặc file graphml có sẵn)."""
    try:
        print("Đang tải bản đồ Hà Nội...")
        G = ox.load_graphml(filepath)
        print("Hoàn tất!")
    except Exception:
        print("Không tìm thấy file, đang tải từ OSM...")
        G = ox.graph_from_place("Hanoi, Vietnam", network_type="drive")
        ox.save_graphml(G, filepath)
    return G

def find_nearest_node(G, point):
    """Tìm nút gần nhất với vị trí (vĩ độ, kinh độ)."""
    lat, lon = point
    return ox.distance.nearest_nodes(G, lon, lat)
