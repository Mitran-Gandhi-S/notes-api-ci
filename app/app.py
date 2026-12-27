from flask import Flask, jsonify, request

app = Flask(__name__)

notes = []
next_id = 1


@app.route("/")
def home():
    return jsonify({
        "message": "Notes API is running",
        "version": "v1"
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)


@app.route("/notes", methods=["POST"])
def create_note():
    global next_id

    data = request.get_json(silent=True) or {}
    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify({"error": "Content is required"}), 400

    note = {
        "id": next_id,
        "content": content.strip()
    }

    notes.append(note)
    next_id += 1

    return jsonify(note), 201


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return jsonify({"message": "Note deleted successfully"})

    return jsonify({"error": "Note not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
