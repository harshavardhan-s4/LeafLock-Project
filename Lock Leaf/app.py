from flask import Flask, redirect, render_template, request, jsonify
from vault import get_vault, add_entry, delete_entry
from generator import generate_password
from checker import check_strength
from reuse_detector import find_reused

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/vault')
def vault():
    return render_template('vault.html', entries=get_vault())

@app.route('/add_entry', methods=['POST'])
def add():
    data = request.get_json()
    add_entry(data['label'], data['username'], data['password'])
    return jsonify(success=True)

@app.route('/delete_entry', methods=['POST'])
def delete():
    data = request.get_json()
    delete_entry(data['label'])
    return jsonify(success=True)

@app.route('/generate')
def generate():
    return render_template('generate.html')

@app.route('/generate_password', methods=['POST'])
def gen_password():
    data = request.get_json()
    pwd = generate_password(data['length'], data['use_upper'], data['use_digits'], data['use_symbols'])
    return jsonify(password=pwd)

@app.route('/check')
def check():
    return render_template('check.html')

@app.route('/check_password', methods=['POST'])
def check_password():
    data = request.get_json()
    result = check_strength(data['username'], data['password'])
    return jsonify(result)

@app.route('/reuse')
def reuse():
    reused = find_reused()
    return render_template('reuse.html', reused=reused)

if __name__ == '__main__':
    app.run(debug=True)



