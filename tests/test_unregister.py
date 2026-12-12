import unittest

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.name = "Chess Club"
        self.participants = activities[self.name]["participants"]
        self.original_participants = self.participants[:]

    def tearDown(self):
        self.participants[:] = self.original_participants
        self.client.close()

    def test_unregister_removes_all_existing_registrations(self):
        email = "student+test@example.com"
        self.participants.extend([email, email])

        response = self.client.delete(
            f"/activities/{self.name}/signup", params={"email": email}
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(email, self.client.get("/activities").json()[self.name]["participants"])
        self.assertEqual(self.participants, self.original_participants)

    def test_missing_activity_or_participant_returns_404(self):
        for name, email in [
            ("Missing activity", self.participants[0]),
            (self.name, "missing@example.com"),
        ]:
            with self.subTest(name=name):
                response = self.client.delete(
                    f"/activities/{name}/signup", params={"email": email}
                )
                self.assertEqual(response.status_code, 404)
                self.assertEqual(self.participants, self.original_participants)


if __name__ == "__main__":
    unittest.main()
