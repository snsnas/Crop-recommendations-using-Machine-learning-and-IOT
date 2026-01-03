# THIS IS THE CODE FOR ONLY MANUAL INPUT 

# from flask import Flask,request,render_template
# import numpy as np
# import pandas
# import sklearn
# import pickle

# model = pickle.load(open('model.pkl','rb'))
# sc = pickle.load(open('standscaler.pkl','rb'))
# mx = pickle.load(open('minmaxscaler.pkl','rb'))


# app = Flask(__name__)

# @app.route('/')
# def index():
#     return render_template("index.html")

# @app.route("/predict",methods=['POST'])
# def predict():
#     N = request.form['Nitrogen']
#     P = request.form['Phosporus']
#     K = request.form['Potassium']
#     temp = request.form['Temperature']
#     humidity = request.form['Humidity']
#     ph = request.form['pH']
#     rainfall = request.form['Rainfall']

#     feature_list = [N, P, K, temp, humidity, ph, rainfall]
#     single_pred = np.array(feature_list).reshape(1, -1)

#     mx_features = mx.transform(single_pred)
#     sc_mx_features = sc.transform(mx_features)
#     prediction = model.predict(sc_mx_features)

#     crop_dict = {1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton", 5: "Coconut", 6: "Papaya", 7: "Orange",
#                  8: "Apple", 9: "Muskmelon", 10: "Watermelon", 11: "Grapes", 12: "Mango", 13: "Banana",
#                  14: "Pomegranate", 15: "Lentil", 16: "Blackgram", 17: "Mungbean", 18: "Mothbeans",
#                  19: "Pigeonpeas", 20: "Kidneybeans", 21: "Chickpea", 22: "Coffee"}

#     if prediction[0] in crop_dict:
#         crop = crop_dict[prediction[0]]
#         result = "{} is the best crop to be cultivated right there".format(crop)
#     else:
#         result = "Sorry, we could not determine the best crop to be cultivated with the provided data."
#     return render_template('index.html',result = result)


# if __name__ == "__main__":
#     app.run(debug=True)






# THIS CODE IS FOR ONLY JSON FILE PREDICTION

# from flask import Flask, render_template
# import numpy as np
# import pandas
# import pickle
# import json

# # Load ML models
# model = pickle.load(open('model.pkl', 'rb'))
# sc = pickle.load(open('standscaler.pkl', 'rb'))
# mx = pickle.load(open('minmaxscaler.pkl', 'rb'))

# app = Flask(__name__)

# @app.route('/')
# def index():
#     return render_template("index.html")

# @app.route('/predict_from_json')
# def predict_from_json():

#     # Load data from JSON file
#     with open('input.json', 'r') as file:
#         data = json.load(file)

#     # Extract features
#     feature_list = [
#         data['Nitrogen'],
#         data['Phosporus'],
#         data['Potassium'],
#         data['Temperature'],
#         data['Humidity'],
#         data['pH'],
#         data['Rainfall']
#     ]

#     # Convert to numpy array
#     single_pred = np.array(feature_list).reshape(1, -1)

#     # Apply scaling
#     mx_features = mx.transform(single_pred)
#     sc_mx_features = sc.transform(mx_features)

#     # Predict
#     prediction = model.predict(sc_mx_features)

#     # Crop dictionary
#     crop_dict = {
#         1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton",
#         5: "Coconut", 6: "Papaya", 7: "Orange", 8: "Apple",
#         9: "Muskmelon", 10: "Watermelon", 11: "Grapes",
#         12: "Mango", 13: "Banana", 14: "Pomegranate",
#         15: "Lentil", 16: "Blackgram", 17: "Mungbean",
#         18: "Mothbeans", 19: "Pigeonpeas",
#         20: "Kidneybeans", 21: "Chickpea", 22: "Coffee"
#     }

#     if prediction[0] in crop_dict:
#         crop = crop_dict[prediction[0]]
#         result = f"{crop} is the best crop to be cultivated."
#     else:
#         result = "Unable to determine the best crop."

#     return render_template("index.html", result=result)

# if __name__ == "__main__":
#     app.run(debug=True)






# THIS CODE FILE WE CAN GET PREDICTION THROUGH BOTH THE MANUAL ENTRY AND JSON FILE FROM THE json

from flask import Flask, render_template, request
import numpy as np
import pickle
import json

# ================= LOAD MODELS =================
model = pickle.load(open('model.pkl', 'rb'))
sc = pickle.load(open('standscaler.pkl', 'rb'))
mx = pickle.load(open('minmaxscaler.pkl', 'rb'))

app = Flask(__name__)

# ================= HOME =================
@app.route('/')
def index():
    return render_template("index.html")

# ================= MANUAL PREDICTION =================
@app.route('/predict', methods=['POST'])
def predict_manual():
    try:
        # Read form inputs
        features = [
            float(request.form['Nitrogen']),
            float(request.form['Phosporus']),
            float(request.form['Potassium']),
            float(request.form['Temperature']),
            float(request.form['Humidity']),
            float(request.form['pH']),
            float(request.form['Rainfall'])
        ]

        result = predict_crop(features)
        return render_template("index.html", result=result)

    except Exception as e:
        return render_template("index.html", result=f"Error: {e}")

# ================= JSON FILE PREDICTION =================
@app.route('/predict_from_json')
def predict_from_json():
    try:
        with open('input.json', 'r') as file:
            data = json.load(file)

        features = [
            data['Nitrogen'],
            data['Phosporus'],
            data['Potassium'],
            data['Temperature'],
            data['Humidity'],
            data['pH'],
            data['Rainfall']
        ]

        result = predict_crop(features)
        return render_template("index.html", result=result)

    except Exception as e:
        return render_template("index.html", result=f"Error: {e}")

# ================= COMMON PREDICTION FUNCTION =================
def predict_crop(feature_list):
    arr = np.array(feature_list).reshape(1, -1)

    arr = mx.transform(arr)
    arr = sc.transform(arr)

    prediction = model.predict(arr)[0]

    crop_dict = {
        1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton",
        5: "Coconut", 6: "Papaya", 7: "Orange", 8: "Apple",
        9: "Muskmelon", 10: "Watermelon", 11: "Grapes",
        12: "Mango", 13: "Banana", 14: "Pomegranate",
        15: "Lentil", 16: "Blackgram", 17: "Mungbean",
        18: "Mothbeans", 19: "Pigeonpeas",
        20: "Kidneybeans", 21: "Chickpea", 22: "Coffee"
    }

    return (
        f"{crop_dict[prediction]} is the best crop to be cultivated."
        if prediction in crop_dict
        else "Unable to determine the best crop."
    )

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
