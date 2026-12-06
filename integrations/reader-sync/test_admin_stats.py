import hashlib
import secrets
import unittest
from datetime import timedelta
from unittest.mock import patch

import mongomock
from admin_stats import GA_SALT, OWNER_GITHUB_ID, ga_user_id
from app import create_app, digest, now
from catalog import load_catalog

PAGES = "https://pages.example"
READER = "https://reader.example"


class AdminStatsTests(unittest.TestCase):
    def setUp(self):
        self.db = mongomock.MongoClient(tz_aware=True).reader
        self.app = create_app(dict(READER_ENV="staging", READER_ORIGIN=READER, PAGES_ORIGIN=PAGES,
                                   GITHUB_CLIENT_ID="test", GITHUB_CLIENT_SECRET="test",
                                   SESSION_SECRET="test"), self.db)
        self.catalog = load_catalog()
        self.key = next(iter(self.catalog))

    def receipt(self, owner, login):
        proof = secrets.token_hex(32)
        sid = secrets.token_urlsafe(8)
        self.db.sessions.insert_one({"_id": digest(sid), "owner": owner, "login": login,
                                     "expires": now() + timedelta(days=1)})
        self.db.pages_logins.insert_one({"_id": hashlib.sha256(proof.encode()).hexdigest(), "status": "issued",
                                         "session_id": digest(sid), "expires": now() + timedelta(days=1)})
        return proof

    def get(self, proof=None, origin=PAGES):
        headers = {"Origin": origin} if origin else {}
        if proof:
            headers["Authorization"] = "Bearer " + proof
        return self.app.test_client(use_cookies=False).get("/api/pages/admin/stats", headers=headers, base_url=READER)

    def test_only_the_owner_account_can_read(self):
        self.assertEqual(self.get(origin=None).status_code, 403)
        self.assertEqual(self.get(origin=READER).status_code, 403)
        self.assertEqual(self.get().status_code, 401)
        self.assertEqual(self.get("0" * 64).status_code, 401)
        other = self.receipt("999", "clarkhuang")  # a look-alike handle is not enough
        response = self.get(other)
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json, {"error": "forbidden"})
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        self.assertEqual(self.get(self.receipt(OWNER_GITHUB_ID, "clarkhuang")).status_code, 200)

    def test_preflight_is_exact_origin(self):
        ok = self.app.test_client().options("/api/pages/admin/stats", headers={"Origin": PAGES})
        self.assertEqual(ok.status_code, 204)
        self.assertEqual(ok.headers["Access-Control-Allow-Origin"], PAGES)
        self.assertEqual(self.app.test_client().options("/api/pages/admin/stats",
                                                        headers={"Origin": READER}).status_code, 403)

    def test_users_progress_and_lessons(self):
        admin = self.receipt(OWNER_GITHUB_ID, "clarkhuang")
        t1 = now() - timedelta(days=2)
        self.db.reader_notices.insert_one({"_id": "42", "login": "learner", "first_login_at": t1,
                                           "last_login_at": t1, "last_visit_at": t1 + timedelta(hours=1)})
        self.db.reader_notices.insert_one({"_id": "43", "first_login_at": t1, "last_login_at": t1})
        self.db.sessions.insert_one({"_id": "x", "owner": "43", "login": "oldsession",
                                     "expires": now() + timedelta(days=1)})
        duration = self.catalog[self.key]["duration"]
        self.db.progress.insert_one({"owner": "42", "item": self.key, "revision": 3, "position": duration / 2,
                                     "completed": False, "updated_at": t1 + timedelta(hours=2)})
        self.db.progress.insert_one({"owner": "43", "item": self.key, "revision": 1, "position": duration,
                                     "completed": True})
        self.db.progress.insert_one({"owner": "43", "item": "gone/01@deadbeef", "revision": 1, "position": 1,
                                     "completed": False})
        self.db.profiles.insert_one({"_id": "42", "goal": "SECRET GOAL"})
        data = self.get(admin).json
        self.assertNotIn("SECRET GOAL", str(data))
        self.assertEqual(data["totals"]["users"], 3)
        by_id = {u["id"]: u for u in data["users"]}
        self.assertEqual(by_id["42"]["login"], "learner")
        self.assertEqual(by_id["43"]["login"], "oldsession")
        self.assertEqual(by_id["42"]["ga_user_id"], hashlib.sha256((GA_SALT + "42").encode()).hexdigest())
        self.assertEqual(by_id["42"]["lessons"][0]["percent"], 50)
        self.assertEqual((by_id["43"]["lessons_started"], by_id["43"]["lessons_completed"]), (2, 1))
        self.assertEqual(data["users"][0]["id"], "42" if by_id["42"]["last_active_at"] >= by_id["43"]["last_active_at"] else "43")
        row = next(l for l in data["lessons"] if l["item"] == self.key)
        self.assertEqual((row["started"], row["completed"]), (2, 1))
        self.assertTrue(any(l["item"] == "gone/01@deadbeef" and not l["current"] for l in data["lessons"]))

    def test_login_is_recorded_and_hash_matches_browser_formula(self):
        with patch("app.github_json", side_effect=[{"access_token": "p"}, {"id": 77, "login": "Someone"}]):
            client = self.app.test_client()
            with client.session_transaction(base_url=READER) as sess:
                sess["login"] = ["s", "v", int(now().timestamp()), False]
            response = client.get("/callback", query_string={"state": "s", "code": "c"}, base_url=READER)
            self.assertEqual(response.status_code, 302)
        row = self.db.reader_notices.find_one({"_id": "77"})
        self.assertEqual(row["login"], "Someone")
        self.assertEqual(ga_user_id("77"), hashlib.sha256(b"clarkhuang.github.io:77").hexdigest())

    def test_progress_save_stamps_time_but_api_hides_it(self):
        owner = "5"
        sid = "sid5"
        self.db.sessions.insert_one({"_id": digest(sid), "owner": owner, "expires": now() + timedelta(hours=1)})
        client = self.app.test_client()
        with client.session_transaction(base_url=READER) as sess:
            sess["sid"] = sid
        response = client.put("/api/progress", json={"item": self.key, "revision": 0, "position": 1, "completed": False},
                              headers={"Origin": READER}, base_url=READER)
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(self.db.progress.find_one({"owner": owner})["updated_at"])
        self.assertNotIn("updated_at", client.get("/api/progress", base_url=READER).json[0])


if __name__ == "__main__":
    unittest.main()
