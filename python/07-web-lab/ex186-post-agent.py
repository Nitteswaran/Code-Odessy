# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 186: The POST Agent
# MODULE: Web Lab | TOPIC: requests.post/put/delete/patch, REST Client
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Reading data is only half the job. The other half — and the half that
# changes the world — is creating, updating, and deleting it. You're
# building a REST client that speaks all five HTTP verbs fluently, using
# JSONPlaceholder as your sandbox (it simulates a real API perfectly).
#
# 🎯 YOUR MISSION:
# 1) GET:   requests.get("https://jsonplaceholder.typicode.com/posts/1")
# 2) POST:  requests.post(url, json={"title": "...", "body": "...", "userId": 1})
# 3) PUT:   requests.put(url/1, json=full_replacement_object)
# 4) PATCH: requests.patch(url/1, json={"title": "just update title"})
# 5) DELETE: requests.delete(url/1) — check status 200
# 6) Build a SimpleRESTClient class with get/post/put/patch/delete methods
#
# 💡 HINT: JSONPlaceholder simulates responses — it doesn't actually save data,
#          but it returns realistic status codes and response bodies.
#          POST returns 201 Created; DELETE returns 200 OK.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

# ─── Part 1: Direct verb demonstrations ────────────────────────────────────

def section(title: str):
    print(f"\n{'─' * 50}")
    print(f"  {title}")
    print(f"{'─' * 50}")

def show_response(label: str, r: requests.Response):
    print(f"\n  [{label}]")
    print(f"  Status : {r.status_code} {r.reason}")
    try:
        body = r.json()
        print(f"  Body   : {json.dumps(body, indent=4)[:300]}")
    except Exception:
        print(f"  Body   : {r.text[:200]}")

# GET
section("1️⃣  GET — Read a resource")
r = requests.get(f"{BASE_URL}/posts/1")
show_response("GET /posts/1", r)

# POST
section("2️⃣  POST — Create a resource")
new_post = {"title": "My New Post", "body": "This is the body text.", "userId": 1}
r = requests.post(f"{BASE_URL}/posts", json=new_post)
show_response("POST /posts", r)
print(f"\n  ✅ New resource created with id={r.json().get('id')}")

# PUT
section("3️⃣  PUT — Replace a resource entirely")
full_update = {"id": 1, "title": "Completely Replaced Title",
               "body": "Entirely new body.", "userId": 1}
r = requests.put(f"{BASE_URL}/posts/1", json=full_update)
show_response("PUT /posts/1", r)

# PATCH
section("4️⃣  PATCH — Update one field")
partial_update = {"title": "Only the Title Changed"}
r = requests.patch(f"{BASE_URL}/posts/1", json=partial_update)
show_response("PATCH /posts/1", r)

# DELETE
section("5️⃣  DELETE — Remove a resource")
r = requests.delete(f"{BASE_URL}/posts/1")
show_response("DELETE /posts/1", r)
print(f"\n  ✅ Resource deleted. Status 200 = success.")

# ─── Part 2: SimpleRESTClient class ────────────────────────────────────────

section("6️⃣  SimpleRESTClient class in action")

class SimpleRESTClient:
    """A minimal REST client with full CRUD support."""

    def __init__(self, base_url: str, default_headers: dict = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(self._url(path), **kwargs)

    def post(self, path: str, data: dict, **kwargs) -> requests.Response:
        return self.session.post(self._url(path), json=data, **kwargs)

    def put(self, path: str, data: dict, **kwargs) -> requests.Response:
        return self.session.put(self._url(path), json=data, **kwargs)

    def patch(self, path: str, data: dict, **kwargs) -> requests.Response:
        return self.session.patch(self._url(path), json=data, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.session.delete(self._url(path), **kwargs)


# Use the client
client = SimpleRESTClient(BASE_URL)

print("\n  Using SimpleRESTClient to fetch a todo item:")
r = client.get("/todos/1")
print(f"  GET /todos/1 → {r.status_code}: {r.json()}")

print("\n  Creating a new comment via POST:")
r = client.post("/comments", {"postId": 1, "name": "Test", "email": "test@x.com", "body": "Great!"})
print(f"  POST /comments → {r.status_code}: id={r.json().get('id')}")

print("\n✅ All HTTP verbs demonstrated!")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ HTTP verbs — GET (read), POST (create), PUT (replace), PATCH (partial update), DELETE (remove)
# ✅ Status codes — 200 OK, 201 Created indicate success type
# ✅ json= parameter — auto-serializes dict and sets Content-Type: application/json
# ✅ requests.Session() — shares headers/cookies across multiple requests
#
# 🔗 BUILDS ON: Exercise 181 (Response object), Exercise 182 (JSON handling)
# 🚀 NEXT: Exercise 187 — The Image Downloader
