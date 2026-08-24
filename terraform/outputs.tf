output "raw_bucket_name" {
  description = "Name of the D0 raw landing bucket."
  value       = google_storage_bucket.d0_raw_landing.name
}

output "raw_bucket_url" {
  description = "Cloud Storage URL of the D0 raw landing bucket."
  value       = google_storage_bucket.d0_raw_landing.url
}

output "bigquery_dataset_id" {
  description = "Fully qualified ID of the D1 staged/enforced dataset."
  value       = google_bigquery_dataset.d1_staged_enforced.id
}
