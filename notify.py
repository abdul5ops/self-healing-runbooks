import json
import os
import urllib.request


def build_message(report):
    ports = ", ".join(str(r.get("FromPort", "all")) for r in report["removed"]) or "none"
    return f"Security group {report['group']}: removed public access on ports: {ports}"


def send_alert(report):
    text = build_message(report)
    url = os.getenv("SLACK_WEBHOOK_URL")
    if not url:
        print(text)
        return False
    request = urllib.request.Request(
        url, data=json.dumps({"text": text}).encode(),
        headers={"Content-Type": "application/json"})
    urllib.request.urlopen(request, timeout=5)
    return True
    