terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 4.0"
    }
  }
}

provider "aws" {
  region = var.region
}

# Create an HTTP API
resource "aws_apigatewayv2_api" "fastreact_http" {
  name          = "fastreact-http-api"
  protocol_type = "HTTP"
}

# Integration that proxies to an existing backend URL (set var.backend_url)
resource "aws_apigatewayv2_integration" "backend_integration" {
  api_id = aws_apigatewayv2_api.fastreact_http.id
  integration_type = "HTTP_PROXY"
  integration_method = "ANY"
  integration_uri = var.backend_url
}

# Routes
resource "aws_apigatewayv2_route" "health" {
  api_id    = aws_apigatewayv2_api.fastreact_http.id
  route_key = "GET /health"
  target    = "integrations/${aws_apigatewayv2_integration.backend_integration.id}"
}

resource "aws_apigatewayv2_route" "items" {
  api_id    = aws_apigatewayv2_api.fastreact_http.id
  route_key = "POST /items"
  target    = "integrations/${aws_apigatewayv2_integration.backend_integration.id}"
}

# Default stage
resource "aws_apigatewayv2_stage" "default" {
  api_id = aws_apigatewayv2_api.fastreact_http.id
  name   = "$default"
  auto_deployed = true
}

output "api_endpoint" {
  value = aws_apigatewayv2_api.fastreact_http.api_endpoint
}
