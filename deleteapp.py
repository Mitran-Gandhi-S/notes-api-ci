
from flask import Flask, jsonify

app = Flask(__name__)

# Temporary notes storage
notes = [
    {"id": 1, "text": "Learn Flask API"},
    {"id": 2, "text": "Practice Python"}
]


@app.delete("/notes/<int:note_id>")
def delete_note(note_id):

    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return jsonify({
                "message": "Note deleted successfully"
            }), 200

    return jsonify({
        "error": "Note not found"
    }), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
