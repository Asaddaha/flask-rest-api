"""Tests for the Flask notes API (GET reads, POST writes)."""

import unittest

from main import app, notes


class NotesApiTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.original = list(notes)

    def tearDown(self):
        notes[:] = self.original

    def test_health(self):
        res = self.client.get("/health")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json(), {"status": "ok"})

    def test_get_notes_returns_list(self):
        res = self.client.get("/notes")
        self.assertEqual(res.status_code, 200)
        body = res.get_json()
        self.assertIn("notes", body)
        self.assertEqual(len(body["notes"]), len(self.original))

    def test_post_creates_note_with_201(self):
        res = self.client.post("/notes", json={"text": "New note"})
        self.assertEqual(res.status_code, 201)
        created = res.get_json()
        self.assertEqual(created["text"], "New note")
        listed = self.client.get("/notes").get_json()["notes"]
        self.assertTrue(any(n["id"] == created["id"] for n in listed))

    def test_post_without_text_is_400(self):
        res = self.client.post("/notes", json={})
        self.assertEqual(res.status_code, 400)

    def test_get_single_note(self):
        first_id = self.original[0]["id"]
        res = self.client.get(f"/notes/{first_id}")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json()["id"], first_id)

    def test_get_missing_note_is_404(self):
        res = self.client.get("/notes/9999")
        self.assertEqual(res.status_code, 404)


if __name__ == "__main__":
    unittest.main()
