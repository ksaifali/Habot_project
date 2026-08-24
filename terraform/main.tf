resource "google_storage_bucket" "d0_raw_landing" {
  name                        = var.raw_bucket_name
  project                     = var.project_id
  location                    = var.region
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = var.force_destroy
  labels                      = local.common_labels

  versioning {
    enabled = true
  }

  lifecycle_rule {
    condition {
      age        = 30
      with_state = "ARCHIVED"
    }

    action {
      type = "Delete"
    }
  }
}

resource "google_storage_bucket_iam_member" "raw_object_creator" {
  bucket = google_storage_bucket.d0_raw_landing.name
  role   = "roles/storage.objectCreator"
  member = "serviceAccount:${var.raw_writer_service_account}"

  condition {
    title       = "OnlyWriteD0IncomingObjects"
    description = "Restricts ingestion writes to the incoming object prefix."
    expression  = "resource.name.startsWith('projects/_/buckets/${google_storage_bucket.d0_raw_landing.name}/objects/incoming/')"
  }
}

resource "google_bigquery_dataset" "d1_staged_enforced" {
  project                    = var.project_id
  dataset_id                 = var.bigquery_dataset_id
  friendly_name              = "D1 Staged Enforced"
  description                = "Validated staging data ready for governed analytics."
  location                   = var.region
  delete_contents_on_destroy = var.force_destroy
  labels                     = local.common_labels
}

resource "google_bigquery_dataset_iam_member" "staged_data_editor" {
  project    = var.project_id
  dataset_id = google_bigquery_dataset.d1_staged_enforced.dataset_id
  role       = "roles/bigquery.dataEditor"
  member     = "serviceAccount:${var.bigquery_data_editor_service_account}"
}
