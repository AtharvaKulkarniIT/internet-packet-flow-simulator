from flask import Flask, request, jsonify
import subprocess
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
app = Flask(
    __name__,
    static_folder=str(ROOT_DIR / 'frontend' / 'dist'),
    static_url_path=''
)

@app.route('/run-algo', methods=['POST'])
def run_algo():
    data = request.get_json()
    algo = data.get('algo', 'dinic')
    input_text = data.get('input', '')

    exe_name = 'flow_solver.exe' if os.name == 'nt' else 'flow_solver'
    exe_path = ROOT_DIR / 'backend' / exe_name
    if not exe_path.is_file():
        return jsonify({'error': f'Solver executable not found: {exe_path}'}), 500

    try:
        result = subprocess.run(
            [str(exe_path), algo],
            input=input_text,
            capture_output=True,
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as error:
        return jsonify({'error': error.stderr.strip() or 'Solver failed.'}), 500

    return jsonify({'output': result.stdout})

@app.route('/')
def index():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(
        host=os.environ.get('HOST', '127.0.0.1'),
        port=int(os.environ.get('PORT', '5000'))
    )