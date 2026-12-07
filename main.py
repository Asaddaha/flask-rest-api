"""Flask REST API demo — GET reads, POST writes.

A tiny notes API showing the two verbs behind every app:
GET returns the list, POST adds one and the server answers 201 Created.
In-memory store only (resets on restart) — no database, no API keys,
no personal data.
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

notes = [
    {"id": 1, "text": "Learn Flask routes"},
    {"id": 2, "text": "Try GET and POST with curl"},
]


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/notes")
def list_notes():
    return jsonify({"notes": notes})


@app.get("/notes/<int:note_id>")
def get_note(note_id):
    for note in notes:
        if note["id"] == note_id:
            return jsonify(note)
    return jsonify({"error": "note not found"}), 404


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    if not text:
        return jsonify({"error": "text is required"}), 400
    note = {"id": max((n["id"] for n in notes), default=0) + 1, "text": text}
    notes.append(note)
    return jsonify(note), 201


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
