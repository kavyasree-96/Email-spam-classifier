# AI Spam Detector Prototype (Updated with TF-IDF)

# Step 1: Import necessary libraries
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer  # ✅ Using TF-IDF now
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Step 2: Load the dataset
# Ensure the file 'spam.csv' is in the same directory as this script
data = pd.read_csv('spam.csv', encoding='latin-1')


# Print the first few rows to verify correct loading
print(data.head())

# Select and rename the relevant columns
data = data[['Category', 'Message']]  # Update with actual column names
data.columns = ['Label', 'Message']  # Rename columns for clarity

# Debugging: Print the first few rows to verify
print(data.head())

# Step 3: Data preprocessing
# Map 'ham' to 0 and 'spam' to 1
data['Label'] = data['Label'].map({'ham': 0, 'spam': 1})

# Check for missing values
if data.isnull().sum().sum() > 0:
    print("Missing values found in the dataset. Please clean the dataset.")
    exit()

# Step 4: Split the data into training and testing sets
X = data['Message']
y = data['Label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 5: Vectorize text data using TF-IDF
vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)  # ✅ Updated here
X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)

# Step 6: Train the model
model = MultinomialNB()
model.fit(X_train_vectorized, y_train)

# Step 7: Evaluate the model
y_pred = model.predict(X_test_vectorized)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Step 8: Test the model with manual input
def predict_spam(message):
    message_vectorized = vectorizer.transform([message])
    prediction = model.predict(message_vectorized)
    return 'Spam' if prediction[0] == 1 else 'Ham'

# Example test
test_message = "Congratulations! you have won a free gift worth 5 lakh rupees!"
print("---------------------------------------------------------------------------")
print("\nTest Message:", test_message)
print("Prediction:", predict_spam(test_message))
print("---------------------------------------------------------------------------")

# Step 9: Save the trained model and vectorizer
with open("spam_model.pkl", "wb") as model_file:
    pickle.dump(model, model_file)

with open("vectorizer.pkl", "wb") as vec_file:
    pickle.dump(vectorizer, vec_file)

print("✅ Model and vectorizer saved successfully!")

print("Spam Count:", data['Label'].value_counts()[1])
print("Ham Count:", data['Label'].value_counts()[0])
