import json
import logging
import os

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """
    Custom Lambda authorizer for API Gateway

    This is a simple authorizer that checks for a valid Authorization header.
    In a real implementation, you would validate JWT tokens, API keys, etc.
    """

    logger.info(f"Authorizer event: {json.dumps(event)}")

    # Check maintenance mode first
    maintenance_mode = os.environ.get("MAINTENANCE_MODE", "false").lower()
    if maintenance_mode == "true":
        logger.info("API is in maintenance mode - denying all requests")
        return {
            "principalId": "maintenance",
            "policyDocument": {
                "Version": "2012-10-17",
                "Statement": [
                    {
                        "Action": "execute-api:Invoke",
                        "Effect": "Deny",
                        "Resource": event.get("methodArn", ""),
                    }
                ],
            },
            "context": {"maintenanceMode": "true"},
        }

    # Get the authorization token from the event
    token = event.get("authorizationToken", "")
    method_arn = event.get("methodArn", "")

    # Simple token validation (in production, implement proper validation)
    customErrorMessage = ""
    if token == "Bearer valid-token":
        effect = "Allow"
        principal_id = "user123"
    else:
        effect = "Deny"
        principal_id = "unauthorized"
        customErrorMessage = "Invalid token"

    # Build the policy response
    policy = {
        "principalId": principal_id,
        "policyDocument": {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Action": "execute-api:Invoke",
                    "Effect": effect,
                    "Resource": method_arn,
                }
            ],
        },
        "context": {
            "userId": principal_id,
            "tokenValidated": str(effect == "Allow"),
            "customErrorMessage": f'"{customErrorMessage}"',
        },
    }

    logger.info(f"Authorizer response: {json.dumps(policy)}")

    return policy
