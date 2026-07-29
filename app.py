import gdown
import os
import pickle
from flask import Flask, render_template, request

# === MODEL AUTO DOWNLOAD ===
MODEL_PATH = "model.pkl"
DRIVE_URL = "https://drive.google.com/uc?id=1t7MOh_MRJX168Q8ioICQSgDbVYcGlF7S"

if not os.path.exists(MODEL_PATH):
    print("Downloading model from Google Drive...")
    gdown.download(DRIVE_URL, MODEL_PATH, quiet=False)

# Load model
model = pickle.load(open(MODEL_PATH, 'rb'))
# === END ===


app = Flask(_name_)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # tumhara purana predict wala code yahan rahega
    # ...
    return render_template('result.html', prediction_text=result)

if _name_ == "_main_":
    app.run(debug=True)
   
