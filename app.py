from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Model load karo
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Form se 7 cheezein lo
    year = int(request.form['Year'])
    present_price = float(request.form['Present_Price'])
    kms_driven = int(request.form['Kms_Driven'])
    owner = int(request.form['Owner'])
    fuel_type = int(request.form['Fuel_Type'])
    seller_type = int(request.form['Seller_Type'])
    transmission = int(request.form['Transmission'])
    
    # 7 features ke saath prediction
    features = [[year, present_price, kms_driven, owner, fuel_type, seller_type, transmission]]
    prediction = model.predict(features)
    output = round(prediction[0], 2)
    
    return render_template('index.html', prediction=f'Predicted Car Price: {output} Lakhs')

if __name__ == "__main__":
    app.run(debug=True)