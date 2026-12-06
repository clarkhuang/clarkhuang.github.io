"""Owner-only reader statistics for the private /admin/ page on Pages.

The Pages receipt is resolved to a live reader session on the server. Only the numeric GitHub
account IDs in ADMIN_GITHUB_IDS (default: Clark Huang's account) may read it. Everyone else
gets a 403, including a signed-in reader. The response never contains profile text, session or
grant tokens, or the database connection string.
"""
import hashlib
import os

from flask import abort, jsonify, request

OWNER_GITHUB_ID = "612010"  # github.com/clarkhuang (public numeric account ID)
GA_SALT = "clarkhuang.github.io:"
MAX_USERS = 1000
MAX_PROGRESS = 50000


def ga_user_id(owner):
    """The opaque GA4 user_id the site computes in the browser for the same account."""
    return hashlib.sha256((GA_SALT + str(owner)).encode()).hexdigest()


def admin_ids(conf):
    raw = conf.get("ADMIN_GITHUB_IDS", OWNER_GITHUB_ID)
    return {part.strip() for part in raw.split(",") if part.strip().isdigit()}


def iso(value):
    return value.isoformat().replace("+00:00", "Z") if value else None


def register_admin(app, db, catalog, pages_origin, env, now, receipt_session, allowed):
    @app.route("/api/pages/admin/stats", methods=["GET", "OPTIONS"])
    def admin_stats():
        if request.headers.get("Origin") != pages_origin:
            abort(403)
        if request.method == "OPTIONS":
            response = app.make_response(("", 204))
            response.headers.update({"Access-Control-Allow-Headers": "Authorization",
                                     "Access-Control-Allow-Methods": "GET"})
        else:
            account = receipt_session()
            if not account:
                response = jsonify(error="sign-in required")
                response.status_code = 401
            elif account.get("owner") not in allowed:
                response = jsonify(error="forbidden")
                response.status_code = 403
            else:
                response = jsonify(build_stats(db, catalog, env, now))
        response.headers["Access-Control-Allow-Origin"] = pages_origin
        response.vary.add("Origin")
        return response


def build_stats(db, catalog, env, now):
    users = {}

    def user(owner):
        return users.setdefault(owner, {"id": owner, "login": None, "first_login_at": None,
                                        "last_login_at": None, "last_visit_at": None, "items": []})
    for row in db.reader_notices.find({}).limit(MAX_USERS):
        record = user(row["_id"])
        record.update(login=row.get("login"), first_login_at=row.get("first_login_at"),
                      last_login_at=row.get("last_login_at"), last_visit_at=row.get("last_visit_at"))
    active = 0
    for row in db.sessions.find({"expires": {"$gt": now()}}).limit(MAX_USERS):
        active += 1
        record = user(row["owner"])
        # Readers who signed in before handles were stored still resolve while a session is live.
        record["login"] = record["login"] or row.get("login")
    per_lesson = {}
    for row in db.progress.find({}).limit(MAX_PROGRESS):
        record = user(row["owner"])
        entry = catalog.get(row["item"])
        duration = entry["duration"] if entry else None
        position = row.get("position") or 0
        item = {"item": row["item"], "title": entry["title"] if entry else row["item"],
                "series": entry["series_title"] if entry else None,
                "kind": entry["kind"] if entry else None, "current": entry is not None,
                "position": round(position, 1), "duration": duration,
                "percent": min(100, round(100 * position / duration)) if duration else None,
                "completed": bool(row.get("completed")), "updated_at": row.get("updated_at")}
        record["items"].append(item)
        total = per_lesson.setdefault(row["item"], {"item": row["item"], "title": item["title"],
                                                    "series": item["series"], "kind": item["kind"],
                                                    "current": item["current"], "started": 0, "completed": 0})
        total["started"] += 1
        total["completed"] += item["completed"]
    out = []
    for record in users.values():
        items = sorted(record["items"], key=lambda i: (i["updated_at"] is None, i["updated_at"] and -i["updated_at"].timestamp(), i["title"]))
        last_progress = max((i["updated_at"] for i in items if i["updated_at"]), default=None)
        for i in items:
            i["updated_at"] = iso(i["updated_at"])
        last_seen = max([t for t in (record["last_login_at"], record["last_visit_at"], last_progress) if t], default=None)
        out.append({"id": record["id"], "login": record["login"], "ga_user_id": ga_user_id(record["id"]),
                    "first_login_at": iso(record["first_login_at"]), "last_login_at": iso(record["last_login_at"]),
                    "last_visit_at": iso(record["last_visit_at"]), "last_active_at": iso(last_seen),
                    "lessons_started": len(items), "lessons_completed": sum(i["completed"] for i in items),
                    "lessons": items})
    out.sort(key=lambda u: u["last_active_at"] or "", reverse=True)
    lessons = []
    for key, entry in catalog.items():
        total = per_lesson.pop(key, None) or {"started": 0, "completed": 0}
        lessons.append({"item": key, "title": entry["title"], "series": entry["series_title"], "kind": entry["kind"],
                        "current": True, "started": total["started"], "completed": total["completed"]})
    lessons += sorted(per_lesson.values(), key=lambda l: l["item"])  # older media versions
    return {"environment": env, "generated_at": iso(now()),
            "totals": {"users": len(out), "active_sessions": active,
                       "users_with_progress": sum(1 for u in out if u["lessons_started"]),
                       "lessons_started": sum(u["lessons_started"] for u in out),
                       "lessons_completed": sum(u["lessons_completed"] for u in out)},
            "users": out, "lessons": lessons,
            "notes": "Counts cover signed-in readers only. A lesson shows here after it is played in the account "
                     "player (Watch with account sync), which saves position and completion. Public page views "
                     "and guest playback are not recorded by the reader service; they are in Google Analytics. "
                     "Positions saved before this release have no timestamp."}
