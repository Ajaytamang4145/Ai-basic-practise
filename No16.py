from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

# Sample dataset
texts = [
    "Win money now",                # spam
    "Cheap meds available",         # spam
    "Call this number for prize",   # spam
    "Hi, how are you?",             # ham
    "Let's meet for lunch",         # ham
    "Are you coming to the party?"  # ham
]

labels = ['spam', 'spam', 'spam', 'ham', 'ham', 'ham']

# Step 1: Convert text data into numerical features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Step 2: Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.33, random_state=42)

# Step 3: Create and train the Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train, y_train)

# Step 4: Test the model
predictions = model.predict(X_test)

# Step 5: Print predictions
for text, prediction in zip(X_test, predictions):
    print("Predicted:", prediction)

# Step 6: Test with new input
new_data = vectorizer.transform(["Free prize now", "Lunch at 1?"])
new_preds = model.predict(new_data)
print("\nNew Predictions:")
for msg, pred in zip(["Free prize now", "Lunch at 1?"], new_preds):
    print(f"{msg} --> {pred}")
print("Lab no.15")
print("Name: Ajay Tamang, Roll no:94")