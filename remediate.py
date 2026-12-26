import json
import boto3
from notify import send_alert

RISKY_PORTS = (22, 3389)  # remote login ports


def is_risky(rule):
    if rule["IpProtocol"] == "-1":
        return True
    low, high = rule.get("FromPort", 0), rule.get("ToPort", 65535)
    return any(low <= port <= high for port in RISKY_PORTS)


def handler(event, context=None):
    group_id = event["detail"]["requestParameters"]["groupId"]
    ec2 = boto3.client("ec2")
    group = ec2.describe_security_groups(GroupIds=[group_id])["SecurityGroups"][0]
    removed = []
    for rule in group["IpPermissions"]:
        if not is_risky(rule):
            continue
        public = {}
        v4 = [r for r in rule.get("IpRanges", []) if r["CidrIp"] == "0.0.0.0/0"]
        v6 = [r for r in rule.get("Ipv6Ranges", []) if r["CidrIpv6"] == "::/0"]
        if v4:
            public["IpRanges"] = v4
        if v6:
            public["Ipv6Ranges"] = v6
        if public:
            ports = {k: rule[k] for k in ("IpProtocol", "FromPort", "ToPort") if k in rule}
            ec2.revoke_security_group_ingress(GroupId=group_id, IpPermissions=[{**ports, **public}])
            removed.append({**ports, **public})
    report = {"group": group_id, "removed": removed}
    print(json.dumps(report))
    if removed:
        send_alert(report)
    return report
    