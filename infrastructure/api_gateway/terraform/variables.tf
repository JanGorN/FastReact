variable "region" {
  description = "AWS region to deploy into"
  type        = string
  default     = "us-east-1"
}

variable "backend_url" {
  description = "Full URL of the backend service to proxy (e.g. https://internal-host:8484)"
  type        = string
}
