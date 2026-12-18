
environment = "dev"

catalogs = {
  hospitality_lab = {
    schemas = {
      bronze_dev = {
        comment = "Raw ingested data"
      }

      silver_dev = {
        comment = "Cleaned, validated, and enriched data"
      }

      gold_dev = {
        comment = "Analytics-ready data"
      }
    }
  }
}

managed_volumes = {
  raw_files = {
    catalog = "hospitality_lab"
    schema  = "bronze_dev"
    comment = "Landing zone for raw hospitality source files in development"
  }
}
