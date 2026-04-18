# SMS Spam Filter

This project is a simple web application that uses a Naive Bayes classifier to detect whether an SMS message is spam or not. The frontend is built with Flask.

## File Structure

```
.
├── static/
│   └── style.css       # CSS for styling the web interface
├── templates/
│   └── index.html      # HTML template for the web interface
├── .gitignore          # Files and folders to be ignored by Git
├── app.py              # Main Flask application to serve the UI and handle predictions
├── requirements.txt    # Python dependencies
├── train_model.py      # Script to train the model and save it
└── README.md           # This file
```

## How to Run

1.  **Clone the repository** (or download the files).

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    venv\Scripts\activate  # On Windows
    # source venv/bin/activate  # On macOS/Linux
    ```

3.  **Install the required packages**:
    Open a terminal in the project directory and run:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Train the model**:
    Run the training script to generate the model and vectorizer files:
    ```bash
    python train_model.py
    ```
    This will create `model.joblib` and `vectorizer.joblib`.

5.  **Run the Flask application**:
    Start the web server:
    ```bash
    python app.py
    ```

6.  **Open the application in your browser**:
    Navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000).

    You can now enter a message to see if it's classified as spam or ham.

## Technologies Used

- **Backend**: Python, Flask
- **Machine Learning**: Scikit-learn, Pandas
- **Frontend**: HTML, CSS
