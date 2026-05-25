from flask import Flask, render_template, request, redirect
import requests, os

app = Flask(__name__)
API_URL = os.getenv("API_URL", "http://api:8080")

@app.route('/')
def index():
    try:
        res = requests.get(f"{API_URL}/barang", timeout=5)
        barang = res.json()
    except:
        barang = []
    return render_template('index.html', barang=barang)

@app.route('/tambah', methods=['POST'])
def tambah():
    try:
        nama = request.form.get('nama')
        harga = request.form.get('harga')
        if nama and harga:
            requests.post(f"{API_URL}/barang", json={"nama": nama, "harga": int(harga)}, timeout=5)
    except Exception as e:
        print(f"Error: {e}")
    return redirect('/')

@app.route('/hapus')
def hapus():
    id = request.args.get('id')
    requests.delete(f"{API_URL}/barang?id={id}", timeout=5)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
