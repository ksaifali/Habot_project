locals {
  common_labels = merge(
    {
      environment = var.environment
      managed_by  = "terraform"
      data_zone   = "staging"
    },
    var.labels
  )
}
