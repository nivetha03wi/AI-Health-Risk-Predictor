from flask import Flask, request, jsonify
import pickle
import pandas as pd
from flask_cors import CORS # Idhu dhaan 'Failed to fetch' error-ah fix pannum

app = Flask(__name__)
CORS(app) # Website kooda pesa permission tharum

# Model load pannuvom
model = pickle.load(open("model.pkl", "rb"))

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Data-va model-ku puriyura maari DataFrame-ah mathuroam
        input_df = pd.DataFrame([{
            'bp': data['bp'],
            'sugar': data['sugar'],
            'age': data['age']
        }])

        prediction = model.predict(input_df)

        return jsonify({
            "risk": int(prediction[0])
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)