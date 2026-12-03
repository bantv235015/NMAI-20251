from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.map_loader import load_map, find_nearest_node
from utils.time_estimator import estimate_time
from algorithms.astar import astar_search
from algorithms.bfs import bfs_search
from algorithms.dfs import dfs_search
from algorithms.dls import dls_search

app = Flask(__name__)
CORS(app)

# --- Tải bản đồ Hà Nội ---
G = load_map("data/hanoi_map.graphml")

@app.route("/api/search", methods=["POST"])
def search_route():
    data = request.get_json()
    start = data["start"]
    end = data["end"]
    algo = data["algorithm"]
    vehicle = data["vehicle"]

    start_node = find_nearest_node(G, start)
    end_node = find_nearest_node(G, end)

    if algo == "A*":
        path = astar_search(G, start_node, end_node)
    elif algo == "BFS":
        path = bfs_search(G, start_node, end_node)
    elif algo == "DFS":
        path = dfs_search(G, start_node, end_node)
    elif algo == "DLS":
        path = dls_search(G, start_node, end_node, limit=50)
    else:
        return jsonify({"error": "Thuật toán không hợp lệ!"}), 400

    total_time = estimate_time(G, path, vehicle)
    return jsonify({"path": path, "time": total_time})

if __name__ == "__main__":
    app.run(debug=True)
