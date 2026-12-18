
environment = "prod"

catalogs = {
  hospitality_lab = {
    schemas = {
      bronze_prod = {
        comment = "Raw ingested data"
      }

      silver_prod = {
        comment = "Cleaned, validated, and enriched data"
      }

      gold_prod = {
        comment = "Analytics-ready data"
      }
    }
  }
}

managed_volumes = {
  raw_files = {
    catalog = "hospitality_lab"
    schema  = "bronze_prod"
    comment = "Landing zone for raw hospitality source files in development"
  }
}
