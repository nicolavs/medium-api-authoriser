import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    Simple Hello World Lambda function for API Gateway
    """
    
    logger.info(f"Hello World event: {json.dumps(event)}")
    
    # Get user information from authorizer context if available
    authorizer_context = event.get('requestContext', {}).get('authorizer', {})
    user_id = authorizer_context.get('userId', 'anonymous')
    
    # Create response
    response_body = {
        'message': 'Hello, World!',
        'userId': user_id,
        'timestamp': context.aws_request_id,
        'statusCode': 200
    }
    
    response = {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type,Authorization',
            'Access-Control-Allow-Methods': 'GET,OPTIONS'
        },
        'body': json.dumps(response_body)
    }
    
    logger.info(f"Hello World response: {json.dumps(response)}")
    
    return response