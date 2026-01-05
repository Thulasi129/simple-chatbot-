# chatbot.py

# Import necessary libraries
import json
import pickle
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder

# --- 1. Load and Preprocess the Data ---

# Load the intents JSON file
with open('intents.json', 'r') as file:
    data = json.load(file)

# Create lists for patterns and their corresponding tags
patterns = []
tags = []
for intent in data['intents']:
    for pattern in intent['patterns']:
        patterns.append(pattern.lower())  # Lowercase the pattern
        tags.append(intent['tag'])

# --- 2. Vectorize the Text ---

# Use TF-IDF to convert text patterns into numerical vectors
# We will save this vectorizer to use it in the Flask app
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(patterns)

# --- 3. Encode the Labels ---

# Convert the categorical tags into numerical format
# We will save this encoder to use it in the Flask app
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(tags)
num_classes = len(np.unique(y))

# --- 4. Build the Neural Network Model ---

# Create a simple Sequential model
model = Sequential([
    Dense(128, input_shape=(X.shape[1],), activation='relu'),
    Dropout(0.5),
    Dense(64, activation='relu'),
    Dropout(0.5),
    Dense(num_classes, activation='softmax')
])

# Compile the model
model.compile(loss='sparse_categorical_crossentropy',
              optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
              metrics=['accuracy'])

# Print model summary to understand the architecture
model.summary()

# --- 5. Train the Model ---

# Train the model with the preprocessed data
model.fit(X.toarray(), y, epochs=200, batch_size=5, verbose=1)
print("Model training completed.")

# --- 6. Save the Model and Preprocessing Objects ---

# Save the trained model
model.save('chatbot_model.keras')

# Save the TF-IDF vectorizer
with open('vectorizer.pkl', 'wb') as f:
    pickle.dump(vectorizer, f)

# Save the Label Encoder
with open('label_encoder.pkl', 'wb') as f:
    pickle.dump(label_encoder, f)

print("Model, vectorizer, and label encoder saved to disk.")