
output "environment" {
  description = "Deployment environment"
  value       = var.environment
}

output "catalog_names" {
  description = "Unity Catalog catalogs used by this environment"
  value = [
    for catalog in data.databricks_catalog.selected :
    catalog.name
  ]
}

output "created_schemas" {
  description = "Schemas grouped by catalog"
  value = {
    for catalog_name, catalog_config in var.catalogs :
    catalog_name => [
      for schema_name in keys(catalog_config.schemas) :
      databricks_schema.schemas["${catalog_name}.${schema_name}"].name
    ]
  }
}

output "managed_volumes" {
  description = "Managed volumes grouped by name"
  value = {
    for volume_name, volume in databricks_volume.managed :
    volume_name => {
      name         = volume.name
      catalog_name = volume.catalog_name
      schema_name  = volume.schema_name
      volume_type  = volume.volume_type
    }
  }
}
