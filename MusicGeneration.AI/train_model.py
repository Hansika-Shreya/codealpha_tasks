import numpy as np
import pickle
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.utils import to_categorical

# Load notes
with open("notes.pkl", "rb") as f:
    notes = pickle.load(f)

# Get all unique notes
pitchnames = sorted(set(notes))
n_vocab = len(pitchnames)
print(f"Unique notes: {n_vocab}")

# Map note to number
note_to_int = {note: num for num, note in enumerate(pitchnames)}

sequence_length = 50
network_input = []
network_output = []

for i in range(len(notes) - sequence_length):
    seq_in  = notes[i : i + sequence_length]
    seq_out = notes[i + sequence_length]
    network_input.append([note_to_int[n] for n in seq_in])
    network_output.append(note_to_int[seq_out])

n_patterns = len(network_input)
print(f"Total patterns: {n_patterns}")

X = np.reshape(network_input, (n_patterns, sequence_length, 1))
X = X / float(n_vocab)
y = to_categorical(network_output)

# Build LSTM model
model = Sequential([
    LSTM(256, input_shape=(X.shape[1], X.shape[2]), return_sequences=True),
    Dropout(0.3),
    LSTM(256),
    Dropout(0.3),
    Dense(128, activation='relu'),
    Dense(n_vocab, activation='softmax')
])

model.compile(loss='categorical_crossentropy', optimizer='adam')
model.summary()

# Train
model.fit(X, y, epochs=50, batch_size=64)

# Save everything
model.save("model.keras")

with open("pitchnames.pkl", "wb") as f:
    pickle.dump(pitchnames, f)

with open("network_input.pkl", "wb") as f:
    pickle.dump(network_input, f)

print("\nTraining complete! model.keras saved.")