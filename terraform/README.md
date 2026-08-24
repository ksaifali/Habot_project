# Terraform: secure staging foundation

This module provisions the requested D0 raw landing zone in Cloud Storage and
the D1 staged/enforced dataset in BigQuery.

## Files

- `versions.tf` pins Terraform and provider compatibility.
- `providers.tf` configures the Google provider.
- `variables.tf` declares and validates deployment inputs.
- `locals.tf` defines shared labels.
- `main.tf` contains resources and least-privilege IAM bindings.
- `outputs.tf` exposes resource identifiers.
- `terraform.tfvars.example` documents the required values.
- `.tflint.hcl` enables the recommended Terraform lint rules.

The repository workflow at `.github/workflows/security-gate.yml` runs secret
scanning, formatting, validation, linting, and infrastructure security checks.
Every check is mandatory: a non-zero result stops the job and prevents the
authorization step from running.

## Use

1. Authenticate with Google Cloud Application Default Credentials.
2. Copy `terraform.tfvars.example` to `terraform.tfvars` and replace every
   example value with the real project and service-account details.
3. Run `terraform init`.
4. Run `terraform fmt -check -recursive` and `terraform validate`.
5. Review `terraform plan` before applying it.

`terraform.tfvars` and state files are intentionally excluded from Git because
they can contain environment-specific or sensitive information.

## Row-level security

BigQuery row-level access policies apply to tables, not datasets. The hiring
brief does not provide the incoming JSON payload, final table schema, policy
filter, or authorized principals. Those resources should be added only after
those requirements are confirmed so the module does not invent a security
boundary or deploy an ineffective policy.
