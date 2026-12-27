variable "subscription_id" {
  description = "Azure subscription ID"
  type        = string
}

variable "resource_group_name" {
  description = "Azure resource group name"
  type        = string
  default     = "rg-notes-api-cicd"
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "centralindia"
}

variable "acr_name" {
  description = "Globally unique Azure Container Registry name"
  type        = string
  default     = "mitrannotescicd2026"
}

variable "container_app_name" {
  description = "Azure Container App name"
  type        = string
  default     = "notes-api-cicd"
}

variable "deploy_container_app" {
  description = "Whether to create the Container App"
  type        = bool
  default     = false
}

variable "image_tag" {
  description = "Docker image tag deployed to Azure"
  type        = string
  default     = "latest"
}

variable "tfstate_storage_account_name" {
  description = "Globally unique name for Terraform state storage"
  type        = string
  default     = "mitrannotestfstate2026"
}
