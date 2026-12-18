data "databricks_catalog" "selected" {
  for_each = var.catalogs

  name = each.key
}

resource "databricks_schema" "schemas" {
  for_each = {
    for item in flatten([
      for catalog, config in var.catalogs : [
        for schema, schema_config in config.schemas : {
          catalog = catalog
          schema  = schema
          comment = schema_config.comment
        }
      ]
    ]) :
    "${item.catalog}.${item.schema}" => item
  }

  catalog_name = data.databricks_catalog.selected[each.value.catalog].name
  name         = each.value.schema
  comment      = each.value.comment
}

resource "databricks_volume" "managed" {
  for_each = var.managed_volumes

  catalog_name = each.value.catalog

  schema_name = databricks_schema.schemas[
    "${each.value.catalog}.${each.value.schema}"
  ].name

  name        = each.key
  volume_type = "MANAGED"
  comment     = each.value.comment
}