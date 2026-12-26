# Self-Healing Cloud Runbooks

A Python Lambda-style function that removes public SSH/RDP access from AWS security groups.

Status: tested with a mocked AWS (moto). Not yet deployed to AWS.

## Run the test
    python -m pip install boto3 "moto[ec2]" pytest
    python -m pytest
    