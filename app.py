# Import required libraries
from flask import Flask, request, jsonify   
# Flask for API, request for input, jsonify for output
import pickle                               
# To load saved model

# Create Flask app
app = Flask(__name__)

# Load the trained model from model.pkl file
model = pickle.load(open('model.pkl', 'rb'))

# Home route (just to check if API is running)
@app.route('/')
def home():
    return "API running!"

# Prediction route (main functionality)
@app.route('/predict', methods=['POST'])
def predict():
    
    # Get data from request (JSON format)
    data = request.json
    
    # Extract 'experience' value from input
    exp = data['experience']
    
    # Predict salary using model
    # Model expects input in 2D format → 
    # [[value]]
    result = model.predict([[exp]])
    
    # Return result as JSON response
    return jsonify({
        "salary": int(result[0])   # Convert prediction to integer
    })
# Run the app
if __name__ == '__main__':
    app.run(debug=True)   # debug=True helps in development (auto-reload + error display)