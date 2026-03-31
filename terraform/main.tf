terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.23"
    }
  }
}

# Tell Terraform to talk to your local Minikube cluster
provider "kubernetes" {
  config_path    = "~/.kube/config"
  config_context = "minikube"
}

# Define the Serverless Function as Infrastructure
resource "kubernetes_manifest" "infobyte_webhook" {
  manifest = {
    "apiVersion" = "openfaas.com/v1"
    "kind"       = "Function"
    "metadata" = {
      "name"      = "infobyte-webhook"
      "namespace" = "openfaas-fn"
    }
    "spec" = {
      "name"  = "infobyte-webhook"
      "image" = "giretharan0172/infobyte-webhook:latest"
      "labels" = {
        "com.openfaas.scale.min" = "1"
        "com.openfaas.scale.max" = "3"
      }
    }
  }
}
