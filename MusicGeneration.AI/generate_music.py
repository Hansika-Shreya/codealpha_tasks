import numpy as np
import pickle
import random
from tensorflow.keras.models import load_model
from music21 import instrument, note, chord, stream

# Load everything
model = load_model("model.keras")

with open("notes.pkl", "rb") as f:
    notes = pickle.load(f)

with open("pitchnames.pkl", "rb") as f:
    pitchnames = pickle.load(f)

with open("network_input.pkl", "rb") as f:
    network_input = pickle.load(f)

n_vocab = len(pitchnames)
int_to_note = {num: n for num, n in enumerate(pitchnames)}

# Pick random starting point
start = random.randint(0, len(network_input) - 1)
pattern = list(network_input[start])
prediction_output = []

print("Generating 200 notes...")

for i in range(200):
    pred_input = np.reshape(pattern, (1, len(pattern), 1))
    pred_input = pred_input / float(n_vocab)
    prediction = model.predict(pred_input, verbose=0)
    index = np.argmax(prediction)
    result = int_to_note[index]
    prediction_output.append(result)
    pattern.append(index)
    pattern = pattern[1:]

print(f"Generated notes sample: {prediction_output[:10]}")

# Convert to MIDI
offset = 0
output_notes = []

for pattern in prediction_output:
    try:
        if '.' in str(pattern):
            chord_notes = pattern.split('.')
            notes_list = [note.Note(int(n)) for n in chord_notes]
            new_chord = chord.Chord(notes_list)
            new_chord.offset = offset
            output_notes.append(new_chord)
        else:
            new_note = note.Note(pattern)
            new_note.offset = offset
            new_note.storedInstrument = instrument.Piano()
            output_notes.append(new_note)
    except Exception as e:
        print(f"Skipping note {pattern}: {e}")
    offset += 0.5

print(f"Total notes in output: {len(output_notes)}")

midi_stream = stream.Stream(output_notes)
midi_stream.write('midi', fp='generated_music.mid')
print("Done! Saved as generated_music.mid ✓")