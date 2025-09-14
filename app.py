from flask import Flask, request, render_template, flash

import pickle

import os
from waitress import serve

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'supersecret')

scaler = pickle.load(open('scaler.pkl', 'rb'))
model = pickle.load(open('svm_model.pkl', 'rb'))

@app.route('/', methods=['GET', 'POST'])
def home():
# ... existing code ...
        
    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    if debug_mode:
        app.run(debug=True)
    else:
        serve(app, host='0.0.0.0', port=5000)