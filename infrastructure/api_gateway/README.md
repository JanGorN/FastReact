# API Gateway artifacts

This folder contains example artifacts to deploy the FastReact backend behind AWS API Gateway (HTTP API).

Files:

- `openapi.yaml` — minimal OpenAPI v3 description for the backend (`/health`, `/items`).
- `terraform/` — example Terraform module that creates an HTTP API and routes, integrated with an existing backend URL.

How to use:

1. Review `openapi.yaml` and adjust paths or schemas if you change the backend API.
2. Use the Terraform examples in `terraform/` as a starting point to create an HTTP API and proxy traffic to your backend.

Notes:

- The Terraform example uses an HTTP_PROXY integration. For production, consider authentication, CORS, logging and stage management.
