# Self-Healing Cloud Runbooks

A Python Lambda-style function that removes public SSH/RDP access from AWS security groups.

## Flow
1. Receives an event with a security group ID
2. Removes rules that open ports 22 or 3389 to everyone
3. Logs what it removed and prepares an alert (Slack optional)

## Run the tests
    python -m pip install boto3 "moto[ec2]" pytest
    python -m pytest

## Status
Tested with a mocked AWS (moto). Not yet deployed to AWS.

## Tests passing in GitHub Actions
![Tests](screenshots/tests.png)
