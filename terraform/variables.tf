variable "app_name" {
  description = "Name of the App Runner service"
  type        = string
  default     = "insight-agent"
}

variable "ecr_repo_name" {
  description = "Name of the existing ECR repository (created manually)"
  type        = string
  default     = "insight-agent"
}

variable "image_tag" {
  description = "Tag for the Docker image in ECR"
  type        = string
  default     = "v1.0"
}

variable "container_port" {
  description = "Port your container listens on"
  type        = number
  default     = 5000
}
variable "auto_deploy" {
  description = "Enable automatic deployments for App Runner service"
  type        = bool
  default     = true
}