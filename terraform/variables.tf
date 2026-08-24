variable "project_id" {
  description = "Google Cloud project ID in which staging resources will be created."
  type        = string

  validation {
    condition     = length(trimspace(var.project_id)) > 0
    error_message = "project_id must not be empty."
  }
}

variable "region" {
  description = "Google Cloud region used for regional resources."
  type        = string
  default     = "asia-south1"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "staging"

  validation {
    condition     = contains(["development", "staging", "production"], var.environment)
    error_message = "environment must be development, staging, or production."
  }
}

variable "raw_bucket_name" {
  description = "Globally unique name for the D0 raw landing bucket."
  type        = string

  validation {
    condition     = can(regex("^[a-z0-9][a-z0-9._-]{1,61}[a-z0-9]$", var.raw_bucket_name))
    error_message = "raw_bucket_name must be a valid 3-63 character GCS bucket name."
  }
}

variable "bigquery_dataset_id" {
  description = "ID of the D1 staged/enforced BigQuery dataset."
  type        = string
  default     = "d1_staged_enforced"
}

variable "labels" {
  description = "Additional labels to apply to supported resources."
  type        = map(string)
  default     = {}
}

variable "raw_writer_service_account" {
  description = "Service-account email allowed to create objects in the raw bucket."
  type        = string

  validation {
    condition     = can(regex("^[^@]+@[^@]+\\.iam\\.gserviceaccount\\.com$", var.raw_writer_service_account))
    error_message = "raw_writer_service_account must be a Google service-account email."
  }
}

variable "bigquery_data_editor_service_account" {
  description = "Service-account email allowed to write staged BigQuery data."
  type        = string

  validation {
    condition     = can(regex("^[^@]+@[^@]+\\.iam\\.gserviceaccount\\.com$", var.bigquery_data_editor_service_account))
    error_message = "bigquery_data_editor_service_account must be a Google service-account email."
  }
}

variable "force_destroy" {
  description = "Whether Terraform may delete non-empty storage resources. Keep false outside disposable tests."
  type        = bool
  default     = false
}
