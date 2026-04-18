from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# ✅ Load the model
model_path = os.path.join(os.path.dirname(__file__), 'crop.pkl')
model = joblib.load(open(model_path, 'rb'))

@app.route('/')
def home():
    return render_template('Home_1.html')  # welcome page

@app.route('/Predict')
def prediction():
    return render_template('index.html')  # form page

@app.route('/form', methods=["POST"])
def brain():
    try:
        Nitrogen = float(request.form['Nitrogen'])
        Phosphorus = float(request.form['Phosphorus'])
        Potassium = float(request.form['Potassium'])
        Temperature = float(request.form['Temperature'])
        Humidity = float(request.form['Humidity'])
        Ph = float(request.form['ph'])
        Rainfall = float(request.form['Rainfall'])

        values = [Nitrogen, Phosphorus, Potassium, Temperature, Humidity, Ph, Rainfall]

        if Ph > 0 and Ph <= 14 and Temperature < 100 and Humidity > 0:
            prediction = model.predict([values])
            return render_template('prediction.html', prediction=str(prediction[0]))
        else:
            return "❌ Invalid values entered. Please check and try again."

    except Exception as e:
        return f"⚠️ An error occurred: {str(e)}"

# ✅ New routes for additional pages
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
