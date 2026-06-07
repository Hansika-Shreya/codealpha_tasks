from music21 import converter, note, chord
import glob
import pickle

notes = []

for file in glob.glob("midi_files/*.mid"):
    print(f"Reading: {file}")
    try:
        midi = converter.parse(file)
        parts = midi.parts
        for part in parts:
            for element in part.recurse():
                if isinstance(element, note.Note):
                    notes.append(str(element.pitch))
                elif isinstance(element, chord.Chord):
                    notes.append('.'.join(str(n) for n in element.normalOrder))
    except Exception as e:
        print(f"Skipping {file}: {e}")

print(f"Total notes found: {len(notes)}")

with open("notes.pkl", "wb") as f:
    pickle.dump(notes, f)

print("Saved to notes.pkl ✓")