import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

# Load the dataset
url = 'https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv'
df = pd.read_table(url, header=None, names=['label', 'message'])

# Map labels to numerical values
df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})

# Define features (X) and target (y)
X = df['message']
y = df['label_num']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Initialize and train the vectorizer
vect = CountVectorizer()
X_train_dtm = vect.fit_transform(X_train)

# Initialize and train the Naive Bayes model
nb = MultinomialNB()
nb.fit(X_train_dtm, y_train)

# Save the vectorizer and the model
joblib.dump(vect, 'vectorizer.joblib')
joblib.dump(nb, 'model.joblib')

print("Model and vectorizer saved successfully!")
