from flask import render_template, request
from utils.graph_builder import load_map
from algorithms.a_star import a_star
from utils.cost_estimator import estimate_cost

def user_page():
    if request.args.get('start') and request.args.get('end'):
        start = request.args.get('start')
        end = request.args.get('end')
        vehicle = request.args.get('vehicle', 'xe_may')

        G = load_map()
        path, total_cost = a_star(G, start, end, vehicle)

        return render_template('result.html',
                               path=path,
                               cost=round(total_cost, 2),
                               vehicle=vehicle)

    return render_template('user.html')
