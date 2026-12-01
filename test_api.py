import requests

BASE_URL: str = "http://127.0.0.1:8000"
TIMEOUT: int = 10


def check(name: str, response: requests.Response, expected_status: int) -> None:
    status = "PASS" if response.status_code == expected_status else "FAIL"
    print(f"[{status}] {name}: {response.status_code} -> {response.json()}")


def main() -> None:
    # 1. Home
    r = requests.get(f"{BASE_URL}/", timeout=TIMEOUT)
    check("Home", r, 200)

    # 2. Create two tasks
    r = requests.post(f"{BASE_URL}/tasks", json={"title": "Learn FastAPI"}, timeout=TIMEOUT)
    check("Create task 1", r, 201)
    r = requests.post(f"{BASE_URL}/tasks", json={"title": "Learn Docker", "done": True}, timeout=TIMEOUT)
    check("Create task 2", r, 201)

    # 3. List all tasks
    r = requests.get(f"{BASE_URL}/tasks", timeout=TIMEOUT)
    check("List tasks", r, 200)

    # 4. Missing task -> 404
    r = requests.get(f"{BASE_URL}/tasks/999", timeout=TIMEOUT)
    check("Missing task", r, 404)

    # 5. Empty title -> 422 (Pydantic validation error)
    r = requests.post(f"{BASE_URL}/tasks", json={"title": ""}, timeout=TIMEOUT)
    check("Empty title", r, 422)


if __name__ == "__main__":
    main()
