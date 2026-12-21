
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.6"
    }
  }
}

provider "docker" {
  host = "unix:///var/run/docker.sock"
}

resource "docker_container" "notes_api" {
  name  = "notes-api-container"
  image = "notes-api:latest"

  ports {
    internal = 5000
    external = 5000
  }
}

