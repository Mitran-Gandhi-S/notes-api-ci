# Notes API - Azure Terraform CI/CD

A Flask-based Notes API deployed to Azure Container Apps.

## Architecture

GitHub Actions
  -> Run Python tests
  -> Build Docker image
  -> Push image to Azure Container Registry
  -> Authenticate to Azure using GitHub OIDC
  -> Terraform plan and apply
  -> Azure Container Apps deployment

## Technologies

- Python and Flask
- Pytest
- Docker
- GitHub Actions
- Terraform
- Microsoft Azure
- Azure Container Registry
- Azure Container Apps

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API information |
| GET | /health | Health check |
| GET | /notes | List notes |
| POST | /notes | Create a note |
| DELETE | /notes/<id> | Delete a note |

## Infrastructure

Terraform manages the Azure resource group, container registry,
monitoring workspace, Container Apps environment, identities,
permissions, and Container App.

## Deployment

A push to the main branch triggers the GitHub Actions pipeline.
The pipeline tests the application, builds and pushes the image,
and applies the Terraform configuration.

GitHub Actions authenticates to Azure using OpenID Connect (OIDC).
