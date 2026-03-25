# AWS API Gateway — connect and maintain

This document provides a concise workflow to expose the backend API through AWS API Gateway and maintain it.

1. Create an API Gateway (HTTP API)
   - In AWS Console → API Gateway → Create API → HTTP API.
   - For Integration, add a new integration of type "HTTP" pointing to your backend endpoint (e.g., http://<ALB-or-EC2-or-ELB>:8484 or the service DNS).

2. Configure routes
   - Add routes you need, e.g. `/health` (GET) and `/items` (POST).
   - For each route configure method and attach the HTTP integration.

3. Enable CORS (if frontend hosted separately)
   - On the route settings, enable CORS and allow origins for your frontend (e.g., https://app.example.com or http://localhost:3434 for local testing).

4. Deploy the API
   - Create a stage (e.g., `dev`, `staging`, `prod`) and deploy.
   - Note the invoke URL (https://{api-id}.execute-api.{region}.amazonaws.com).

5. Secure the API
   - Use an AWS WAF in front of the API for basic protections (rate-limiting, common rules).
   - For authentication, require JWT via a Lambda authorizer or use Cognito integration.

6. Observability and logging
   - Enable Access Logs in the stage settings and push logs to CloudWatch Logs.
   - Use CloudWatch Metrics + Alarms for 5xx rates, latency (p95), and concurrency.

7. CI/CD and versioning
   - Export your API config as an OpenAPI definition (or use CloudFormation / Terraform) and store alongside code.
   - Use CI to deploy updates: build backend image, push to registry, update service (ECS/EKS or EC2), then deploy API Gateway stage if integration endpoints change.

8. Maintenance checklist
   - Rotate keys/certificates periodically (if using custom domains).
   - Review WAF rules and rate limits after traffic changes.
   - Monitor CloudWatch dashboards and set pager alerts for errors and high latency.

9. Local testing tips
   - For local development, either run the backend locally and point API Gateway to a reachable tunnel (ngrok) or call backend directly at `http://localhost:8484` from the frontend.

Notes

- If you run the backend behind an Application Load Balancer (recommended for production), point API Gateway integration at the ALB.
- Keep your OpenAPI schema up to date for easier API Gateway configuration and client SDK generation.
