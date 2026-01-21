from flask import Flask, render_template, jsonify, request
from algorithms import astar_search
from genetic_solver import run_genetic_optimization

app = Flask(__name__)

# Grid Configuration: Changing these values will update the UI automatically
GRID_CONFIG = {
    'ROWS': 10,
    'COLS': 10
}

@app.route('/')
def index():
    # Pass configuration to HTML template
    return render_template('index.html', config=GRID_CONFIG)

@app.route('/process', methods=['POST'])
def process():
    data = request.json
    grid = data['grid']
    start = data['start']
    goal = data['goal']
    is_hybrid = data['is_hybrid']

    rows, cols = GRID_CONFIG['ROWS'], GRID_CONFIG['COLS']

    if is_hybrid:
        # Run Genetic Algorithm to find the optimal heuristic weight
        best_w = run_genetic_optimization(start, goal, grid, rows, cols)
        path, nodes = astar_search(start, goal, grid, best_w, rows, cols)
        final_w = best_w
    else:
        # Run standard A* with fixed weight of 1.0
        path, nodes = astar_search(start, goal, grid, 1.0, rows, cols)
        final_w = 1.0

    return jsonify({
        'path': path,
        'nodes': nodes,
        'weight': round(final_w, 2)
    })

if __name__ == '__main__':
    # Run the server on debug mode
    app.run(debug=True)