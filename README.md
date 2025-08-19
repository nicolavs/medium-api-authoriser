# Medium API Authoriser

A serverless API Gateway with custom Lambda authorizer built using AWS SAM. This project demonstrates how to implement API authentication using Lambda authorizers with Python 3.13.

## Architecture

- **API Gateway**: REST API endpoint
- **Custom Lambda Authorizer**: Validates authorization tokens and supports maintenance mode
- **Hello World Lambda**: Simple API endpoint that returns a greeting

## Prerequisites

- AWS CLI configured with appropriate permissions
- AWS SAM CLI installed
- Python 3.13

## Deployment

1. **Build the application:**
   ```bash
   sam build
   ```

2. **Deploy the application:**
   ```bash
   sam deploy --guided
   ```
   
   For subsequent deployments:
   ```bash
   sam deploy
   ```

3. **Get the API endpoint URL:**
   ```bash
   sam list stack-outputs --stack-name <your-stack-name>
   ```

## Usage

### Authentication

The API requires an Authorization header with a valid token:

```bash
# Valid request
curl -H "Authorization: Bearer valid-token" https://your-api-url/hello

# Invalid token will return 403
curl -H "Authorization: Bearer invalid-token" https://your-api-url/hello
```

### Maintenance Mode

Set the `MAINTENANCE_MODE` environment variable to `true` on the authorizer Lambda to deny all requests