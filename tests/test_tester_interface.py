from fastapi.testclient import TestClient
import httpx

import tester.main as tester_main


class FakeResponse:
    def __init__(self, status_code: int, payload: dict):
        self.status_code = status_code
        self._payload = payload
        self.text = str(payload)
        self.headers = {"content-type": "application/json"}

    def json(self):
        return self._payload


def test_tester_setup_run_and_report(monkeypatch):
    def fake_request(method, target_url, path, *, json=None, actor=False):
        if method == "POST" and path == "/test/setup":
            return FakeResponse(201, {"session_id": json["session_id"]})

        if method == "GET" and path.startswith("/test/report?"):
            return FakeResponse(
                200,
                {
                    "coverage": {
                        "code": {
                            "covered": None,
                            "total": None,
                            "basis": "Source lines; instrumentation unavailable",
                        }
                    }
                },
            )

        raise AssertionError(f"unexpected request: {method} {path}")

    monkeypatch.setattr(tester_main, "_request", fake_request)
    monkeypatch.setattr(
        tester_main,
        "_run_suite",
        lambda target, results: [
            {"test_id": "AC-01", "outcome": "pass", "message": "stubbed success"}
        ],
    )

    client = TestClient(tester_main.app)

    setup = client.post(
        "/test/setup",
        json={"target_url": "https://example.test"},
    )

    assert setup.status_code == 201
    session_id = setup.json()["session_id"]

    before = client.get(
        "/test/report",
        params={"session_id": session_id},
    )
    assert before.status_code == 409

    run = client.post(
        "/test/run",
        json={"session_id": session_id},
    )

    assert run.status_code == 200

    body = run.json()

    assert body["session_id"] == session_id
    assert body["target_url"] == "https://example.test"
    assert body["results"][0]["outcome"] == "pass"
    assert "model" not in body["coverage"]
    assert body["coverage"]["component"]["covered"] is None
    assert body["coverage"]["component"]["total"] is None
    assert body["coverage"]["code"]["covered"] is None
    assert body["coverage"]["code"]["total"] is None
    assert body["coverage"]["system"]["covered"] == 1
    assert len(body["results"]) == 18

    report = client.get(
        "/test/report",
        params={"session_id": session_id},
    )

    assert report.status_code == 200
    assert report.json() == body

    rerun = client.post(
        "/test/run",
        json={"session_id": session_id},
    )

    assert rerun.status_code == 409


def test_target_specific_token_is_forwarded(monkeypatch):
    monkeypatch.setenv(
        "TARGET_TOKENS_JSON",
        '{"https://team17.example":"team17-test-token"}',
    )

    headers = tester_main._headers("https://team17.example")

    assert headers["Authorization"] == "Bearer team17-test-token"


def test_phase5_model_coverage_only_for_own_system(monkeypatch):
    monkeypatch.setattr(tester_main, "OWN_SYSTEM_URL", "https://team21.example")
    monkeypatch.setattr(
        tester_main,
        "_run_suite",
        lambda target, results: [
            {"test_id": "AC-18", "outcome": "pass", "message": "performance passed"}
        ],
    )

    def fake_request(method, target_url, path, *, json=None, actor=False):
        if method == "POST" and path == "/test/setup":
            return FakeResponse(201, {"session_id": json["session_id"]})
        if method == "GET" and path.startswith("/test/report?"):
            return FakeResponse(
                200,
                {
                    "coverage": {
                        "code": {
                            "covered": 50,
                            "total": 100,
                            "basis": "Source-line coverage for app",
                        }
                    }
                },
            )
        raise AssertionError(f"unexpected request: {method} {path}")

    monkeypatch.setattr(tester_main, "_request", fake_request)
    client = TestClient(tester_main.app)

    setup = client.post("/test/setup", json={"target_url": "https://team21.example"})
    assert setup.status_code == 201
    run = client.post("/test/run", json={"session_id": setup.json()["session_id"]})
    assert run.status_code == 200
    coverage = run.json()["coverage"]
    assert coverage["system"]["covered"] == 1
    assert coverage["system"]["total"] == 19
    assert coverage["model"]["covered"] == 2
    assert coverage["model"]["total"] == 4


def test_tester_errors_use_message_and_source():
    client = TestClient(tester_main.app)
    response = client.post("/test/run", json={"session_id": "unknown"})
    assert response.status_code == 404
    assert response.json() == {
        "message": "Unknown tester session",
        "source": "tester",
    }

    invalid = client.post("/test/run", json={})
    assert invalid.status_code == 400
    assert invalid.json()["source"] == "tester"


def test_abort_preserves_partial_report_and_consumes_session(monkeypatch):
    def fake_request(method, target_url, path, *, json=None, actor=False):
        if method == "POST":
            return FakeResponse(201, {"session_id": json["session_id"]})
        return FakeResponse(200, {"coverage": {"code": {"covered": 5, "total": 10, "basis": "lines"}}})

    def interrupted(target, results):
        results.append({"test_id": "AC-01", "outcome": "pass", "message": "done"})
        raise RuntimeError("simulated abort")

    monkeypatch.setattr(tester_main, "_request", fake_request)
    monkeypatch.setattr(tester_main, "_run_suite", interrupted)
    client = TestClient(tester_main.app)
    sid = client.post("/test/setup", json={"target_url": "https://abort.example"}).json()["session_id"]
    response = client.post("/test/run", json={"session_id": sid})
    assert response.status_code == 500
    assert response.json()["source"] == "tester"
    report = client.get("/test/report", params={"session_id": sid})
    assert report.status_code == 200
    body = report.json()
    assert len(body["results"]) == 18
    assert body["results"][0]["outcome"] == "pass"
    assert body["results"][1]["outcome"] == "error"
    assert body["results"][1]["source"] == "tester"
    assert all(x["outcome"] == "skip" for x in body["results"][2:])
    assert body["coverage"]["system"]["covered"] == 1
    assert client.get("/test/report", params={"session_id": sid}).json() == body
    assert client.post("/test/run", json={"session_id": sid}).status_code == 409


def test_setup_forwards_rate_limit_and_unknown_lookup_has_required_fields(monkeypatch):
    monkeypatch.setattr(tester_main, "_request", lambda *args, **kwargs:
        FakeResponse(429, {"message": "Rate limited", "source": "system"}))
    client = TestClient(tester_main.app)
    response = client.post("/test/setup", json={"target_url": "https://limited.example"})
    assert response.status_code == 429
    assert response.json() == {"message": "Rate limited", "source": "system"}
    unknown = client.get("/test/report", params={"session_id": "never-created"})
    assert unknown.status_code == 404
    assert unknown.json() == {"message": "Unknown tester session", "source": "tester"}


def test_invalid_target_coverage_is_reported_as_explicit_null(monkeypatch):
    session = tester_main.TesterSession("coverage-invalid", "https://example.test")
    monkeypatch.setattr(tester_main, "_request", lambda *args, **kwargs:
        FakeResponse(200, {"coverage": {"code": {"covered": 11, "total": 10, "basis": "lines"}}}))
    measure = tester_main._target_code_coverage(session)
    assert measure["covered"] is None
    assert measure["total"] is None
    assert measure["basis"]
