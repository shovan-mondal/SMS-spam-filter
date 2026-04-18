from flask import Flask, request, render_template
import joblib

app = Flask(__name__)

# Load the trained model and vectorizer
vect = joblib.load('vectorizer.joblib')
nb = joblib.load('model.joblib')

def check_message(text):
    """Predicts if a message is spam or ham."""
    text_dtm = vect.transform([text])
    prediction = nb.predict(text_dtm)
    return "🚨 SPAM" if prediction[0] == 1 else "✅ HAM (Not Spam)"

@app.route('/')
def home():
    """Renders the main page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handles the prediction request."""
    if request.method == 'POST':
        message = request.form['message']
        result = check_message(message)
        return render_template('index.html', message=message, result=result)

if __name__ == '__main__':
    app.run(debug=True)
