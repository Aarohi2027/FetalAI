from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load model
model = pickle.load(open('fetal_health1.pkl', 'rb'))

# ---------------- ROUTES ---------------- #

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        try:
            input_features = [float(x) for x in request.form.values()]
            final_input = np.array([input_features])
            prediction = model.predict(final_input)

            if prediction[0] == 1:
                result = "✅ Normal"
            elif prediction[0] == 2:
                result = "⚠️ Suspect"
            else:
                result = "🚨 Pathological"

            return render_template('result.html', prediction_text=result)

        except Exception as e:
            return render_template('result.html', prediction_text="Error: " + str(e))

    return render_template('predict.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


if __name__ == "__main__":
    app.run(debug=True)