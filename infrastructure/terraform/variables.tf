
variable "environment" {
  description = "Deployment environment"
  type        = string

  validation {
    condition     = contains(["dev", "prod"], var.environment)
    error_message = "Environment must be dev or prod."
  }
}

variable "catalogs" {
  description = "Unity Catalogs and schemas"

  type = map(object({
    schemas = map(object({
      comment = optional(string, "")
    }))
  }))
}

variable "managed_volumes" {
  description = "Unity Catalog managed volumes"

  type = map(object({
    catalog = string
    schema  = string
    comment = optional(string, "")
  }))

  default = {}
}