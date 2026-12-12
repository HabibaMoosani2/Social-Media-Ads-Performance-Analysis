def clean_data(data):
    """Convert numeric columns to suitable Python data types."""
    cleaned_data = []

    numeric_columns = {
        "Campaign_ID": int,
        "Conversion_Rate": float,
        "ROI": float,
        "Clicks": int,
        "Impressions": int,
        "Engagement_Score": int,
    }

    for row in data:
        cleaned_row = {}

        for key, value in row.items():
            value = value.strip() if isinstance(value, str) else value

            if key in numeric_columns:
                cleaned_row[key] = numeric_columns[key](value)
            elif key == "Duration":
                cleaned_row[key] = int(value.replace(" days", ""))
            elif key == "Acquisition_Cost":
                # Remove currency symbols and commas before converting.
                cleaned_row[key] = float(value.replace("$", "").replace(",", ""))
            elif key == "Duration":
                cleaned_row[key] = int(value.replace(" days", ""))
            else:
                cleaned_row[key] = value

        cleaned_data.append(cleaned_row)

    print("\nData cleaning completed!")
    return cleaned_data


def check_data_quality(data, columns):
    """Check missing values and duplicate Campaign_ID values."""
    print("\nDATA QUALITY CHECK")
    print("------------------")

    missing_values = {}
    for column in columns:
        count = 0
        for row in data:
            if row.get(column, "") == "":
                count += 1
        missing_values[column] = count
        print(column, "missing values:", count)

    campaign_ids = set()
    duplicate_count = 0

    for row in data:
        campaign_id = row.get("Campaign_ID")
        if campaign_id in campaign_ids:
            duplicate_count += 1
        else:
            campaign_ids.add(campaign_id)

    print("Unique Campaign IDs:", len(campaign_ids))
    print("Duplicate Campaign IDs:", duplicate_count)
    return missing_values, duplicate_count
