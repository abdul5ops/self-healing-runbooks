from notify import build_message, send_alert

REPORT = {"group": "sg-123", "removed": [{"FromPort": 22}]}


def test_message_names_group_and_port():
    text = build_message(REPORT)
    assert "sg-123" in text and "22" in text


def test_no_webhook_only_prints(monkeypatch):
    monkeypatch.delenv("SLACK_WEBHOOK_URL", raising=False)
    assert send_alert(REPORT) is False
    