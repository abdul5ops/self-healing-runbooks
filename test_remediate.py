import boto3
from moto import mock_aws
from remediate import handler


def rule(port):
    return {"IpProtocol": "tcp", "FromPort": port, "ToPort": port,
            "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}


@mock_aws
def test_removes_only_public_ssh(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    ec2 = boto3.client("ec2")
    group_id = ec2.create_security_group(GroupName="demo", Description="demo")["GroupId"]
    ec2.authorize_security_group_ingress(GroupId=group_id, IpPermissions=[rule(22), rule(443)])

    report = handler({"detail": {"requestParameters": {"groupId": group_id}}})

    left = ec2.describe_security_groups(GroupIds=[group_id])["SecurityGroups"][0]["IpPermissions"]
    assert len(report["removed"]) == 1
    assert [r["FromPort"] for r in left] == [443]