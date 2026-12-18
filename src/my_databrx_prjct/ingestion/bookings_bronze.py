# Databricks notebook source

from pyspark.sql.types import (
    DoubleType,
    IntegerType,
    StringType,
    StructField,
    StructType,
)

catalog = dbutils.widgets.get("catalog")  # noqa: F821
bronze_schema = dbutils.widgets.get("bronze_schema")  # noqa: F821

table_name = f"{catalog}.{bronze_schema}.bookings_bronze"

schema = StructType(
    [
        StructField("booking_id", StringType(), True),
        StructField("property_id", StringType(), True),
        StructField("property_name", StringType(), True),
        StructField("check_in_date", StringType(), True),
        StructField("check_out_date", StringType(), True),
        StructField("room_type", StringType(), True),
        StructField("rate_per_night", DoubleType(), True),
        StructField("guest_id", StringType(), True),
        StructField("guest_name", StringType(), True),
        StructField("guest_email", StringType(), True),
        StructField("booking_status", StringType(), True),
        StructField("channel", StringType(), True),
        StructField("adults", IntegerType(), True),
        StructField("children", IntegerType(), True),
    ]
)

raw_data = [
    # (booking_id, property_id, property_name, check_in, check_out, room_type, rate, guest_id, guest_name, guest_email, status, channel, adults, children)
    (
        "B001",
        "P01",
        "Grand Harbor Hotel",
        "2025-06-15",
        "2025-06-18",
        "Deluxe",
        250.00,
        "G001",
        "Alex Rivera",
        "alex.r@email.com",
        "confirmed",
        "direct",
        2,
        0,
    ),
    (
        "B002",
        "P01",
        "Grand Harbor Hotel",
        "2025-06-20",
        "2025-06-22",
        "Suite",
        450.00,
        "G002",
        "Maria Santos",
        "m.santos@corp.com",
        "confirmed",
        "corporate",
        1,
        0,
    ),
    (
        "B003",
        "P02",
        "Sunset Beach Resort",
        "2025-07-01",
        "2025-07-08",
        "Sea View",
        180.00,
        "G003",
        "James Chen",
        "jchen@email.com",
        "confirmed",
        "ota",
        2,
        2,
    ),
    (
        "B004",
        "P02",
        "Sunset Beach Resort",
        "2025-07-10",
        "2025-07-12",
        "Garden",
        140.00,
        "G004",
        "Sarah Johnson",
        None,
        "confirmed",
        "direct",
        2,
        0,
    ),  # null email
    (
        "B005",
        "P03",
        "Mountain Pines Lodge",
        "2025-08-05",
        "2025-08-10",
        None,
        120.00,
        "G005",
        "Robert Kim",
        "rkim@email.com",
        "cancelled",
        "ota",
        1,
        0,
    ),  # null room_type
    (
        "B006",
        "P03",
        "Mountain Pines Lodge",
        "2025-08-15",
        "2025-08-12",
        "Standard",
        110.00,
        "G006",
        "Emily Brown",
        "ebrown@email.com",
        "confirmed",
        "direct",
        2,
        1,
    ),  # check_out < check_in
    (
        "B001",
        "P01",
        "Grand Harbor Hotel",
        "2025-06-15",
        "2025-06-18",
        "Deluxe",
        250.00,
        "G001",
        "Alex Rivera",
        "alex.r@email.com",
        "confirmed",
        "direct",
        2,
        0,
    ),  # DUPLICATE of B001
    (
        "B007",
        "P04",
        "City Center Inn",
        "2025-09-10",
        "2025-09-11",
        "Standard",
        -50.00,
        "G007",
        "Michael Turner",
        "mturner@email.com",
        "confirmed",
        "corporate",
        1,
        0,
    ),  # negative rate
    (
        "B008",
        "P04",
        "City Center Inn",
        "2025-09-15",
        "2025-09-18",
        "Superior",
        195.00,
        "G008",
        "Lisa Wong",
        "lwong@email.com",
        "confirmed",
        "ota",
        2,
        0,
    ),
    (
        "B009",
        "P01",
        "Grand Harbor Hotel",
        "2025-10-01",
        "2025-10-05",
        "Suite",
        480.00,
        "G009",
        "Carlos Mendez",
        "cmendes@biz.com",
        "confirmed",
        "corporate",
        2,
        0,
    ),
    (
        "B010",
        "P02",
        "Sunset Beach Resort",
        "2025-11-20",
        "2025-11-25",
        "Sea View",
        155.00,
        "G010",
        "Aisha Patel",
        "aisha.p@email.com",
        "confirmed",
        "direct",
        2,
        1,
    ),
    (
        "B011",
        "P03",
        "Mountain Pines Lodge",
        "2025-12-22",
        "2025-12-26",
        "Deluxe",
        180.00,
        "G011",
        "Thomas Muller",
        "tmuller@email.com",
        "confirmed",
        "ota",
        2,
        0,
    ),
    (
        "B012",
        "P04",
        "City Center Inn",
        "2025-10-08",
        "2025-10-09",
        "Standard",
        0.00,
        "G012",
        "Yuki Tanaka",
        "ytanaka@email.com",
        "confirmed",
        "direct",
        1,
        0,
    ),  # zero rate
    (
        "B013",
        "P01",
        "Grand Harbor Hotel",
        "2025-07-04",
        "2025-07-07",
        "Deluxe",
        275.00,
        "G013",
        "Sophie Anderson",
        "sanderson@travel.com",
        "confirmed",
        "ota",
        2,
        2,
    ),
    (
        "B014",
        "P02",
        "Sunset Beach Resort",
        "2025-08-20",
        "2025-08-27",
        "Suite",
        350.00,
        "G014",
        "Daniel Hart",
        "dhart@email.com",
        "pending",
        "direct",
        2,
        0,
    ),
    (
        "B015",
        "P05",
        "Airport Transit Hotel",
        "2025-06-30",
        "2025-07-01",
        "Standard",
        99.00,
        "G015",
        "Priya Sharma",
        None,
        "confirmed",
        "ota",
        1,
        0,
    ),  # null email
]

# Create raw DataFrame
raw_df = spark.createDataFrame(raw_data, schema)  # noqa: F821

print(f"Raw records: {raw_df.count()}")

# Write data to Bronze table
raw_df.write.mode("overwrite").saveAsTable(table_name)

# Verify Bronze table
bronze_df = spark.table(table_name)  # noqa: F821

raw_count = raw_df.count()
bronze_count = bronze_df.count()

print(f"Raw records:    {raw_count}")
print(f"Bronze records: {bronze_count}")

if bronze_count == raw_count:
    print("Bronze table written successfully.")
else:
    raise RuntimeError("Bronze record count does not match raw record count.")
