from flask import Flask, render_template, request, redirect
import csv
from datetime import datetime

app = Flask(__name__)

FILE = 'data.csv'

# Get next ID
def get_next_id():
    try:
        with open(FILE, 'r') as f:
            return sum(1 for _ in f)
    except:
        return 1

# Read data (skip header)
def read_data():
    data = []
    try:
        with open(FILE, 'r') as file:
            reader = csv.reader(file)
            data = list(reader)
            if len(data) > 0:
                return data[1:]  # skip header
    except:
        pass
    return []

@app.route('/')
def home():
    data = read_data()
    return render_template('index.html', data=data)

# CREATE
@app.route('/submit', methods=['POST'])
def submit():
    text = request.form['text']
    label = request.form['label']
    confidence = request.form['confidence']
    review = "Yes" if request.form.get('review') else "No"
    time = datetime.now().strftime("%Y-%m-%d %H:%M")

    id = get_next_id()

    with open(FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([id, text, label, confidence, review, time])

    return redirect('/')

# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    rows = read_data()

    rows = [row for row in rows if row[0] != str(id)]

    with open(FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["ID","Text","Label","Confidence","Review","Time"])
        writer.writerows(rows)

    return redirect('/')

# UPDATE
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    new_label = request.form['label']

    rows = read_data()

    for row in rows:
        if row[0] == str(id):
            row[2] = new_label

    with open(FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["ID","Text","Label","Confidence","Review","Time"])
        writer.writerows(rows)

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)