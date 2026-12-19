from my_databrx_prjct.ingestion.bronze.bookings_data import raw_data, schema


def test_bookings_data_not_empty():
    assert len(raw_data) > 0


def test_bookings_data_has_expected_number_of_records():
    assert len(raw_data) == 16


def test_bookings_schema_has_expected_columns():
    expected_columns = [
        "booking_id",
        "property_id",
        "property_name",
        "check_in_date",
        "check_out_date",
        "room_type",
        "rate_per_night",
        "guest_id",
        "guest_name",
        "guest_email",
        "booking_status",
        "channel",
        "adults",
        "children",
    ]

    actual_columns = schema.fieldNames()

    assert actual_columns == expected_columns


def test_bookings_data_contains_duplicate_booking_ids():
    booking_ids = [record[0] for record in raw_data]

    assert len(booking_ids) != len(set(booking_ids))


def test_bookings_data_contains_invalid_rates():
    rates = [record[6] for record in raw_data]

    assert any(rate < 0 for rate in rates)
    assert any(rate == 0 for rate in rates)


def test_bookings_data_contains_null_values():
    guest_emails = [record[9] for record in raw_data]
    room_types = [record[5] for record in raw_data]

    assert any(email is None for email in guest_emails)
    assert any(room_type is None for room_type in room_types)


def test_bookings_data_contains_invalid_date_ranges():
    invalid_records = [record for record in raw_data if record[4] < record[3]]

    assert len(invalid_records) > 0
