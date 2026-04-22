from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route('/')
def home():
    moisture = random.randint(200, 600)
    status = "Dry" if moisture < 300 else "Good"
    return render_template('index.html', moisture=moisture, status=status)

if __name__ == '__main__':
    app.run(debug=True)