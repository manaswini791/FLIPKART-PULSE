from pathlib import Path
import duckdb
import pandas as pd
import json

# ----------------------------------------------------------
# CONFIGURATION
# ----------------------------------------------------------

PROJECT = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT / "database" / "flipkart_pulse.duckdb"

OUTPUT_DIR = (
    PROJECT / "reports" / "python_analysis_outputs"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ----------------------------------------------------------
# 1. DATABASE CONNECTION
# ----------------------------------------------------------

def connect_database():

    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"DuckDB database not found: {DB_PATH}"
        )

    connection = duckdb.connect(
        str(DB_PATH),
        read_only=True
    )

    print("Database connected successfully.")

    return connection


# ----------------------------------------------------------
# 2. DATABASE INSPECTION
# ----------------------------------------------------------

def inspect_database(con):

    query = """
        SELECT
            table_schema,
            table_name,
            table_type
        FROM information_schema.tables
        WHERE table_schema IN ('raw', 'staging', 'analytics')
        ORDER BY table_schema, table_name
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "database_inventory.csv",
        index=False
    )

    print("\nDATABASE INVENTORY")
    print(result.to_string(index=False))

    return result


# ----------------------------------------------------------
# 3. DATA QUALITY ANALYSIS
# ----------------------------------------------------------

def analyze_data_quality(con):

    query = """
        SELECT
            refined_delivery_status,
            COUNT(*) AS total_orders,
            COUNT(*) FILTER (
                WHERE trusted_delivery_eligible = TRUE
            ) AS trusted_orders
        FROM staging.orders_quality
        GROUP BY refined_delivery_status
        ORDER BY total_orders DESC
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "data_quality_summary.csv",
        index=False
    )

    print("\nDATA QUALITY SUMMARY")
    print(result.to_string(index=False))

    return result


# ----------------------------------------------------------
# 4. DELIVERY PERFORMANCE ANALYSIS
# ----------------------------------------------------------

def analyze_delivery_performance(con):

    query = """
        SELECT *
        FROM analytics.vw_executive_kpis
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "delivery_performance_kpis.csv",
        index=False
    )

    print("\nDELIVERY PERFORMANCE")
    print(result.to_string(index=False))

    return result


# ----------------------------------------------------------
# 5. STATE PERFORMANCE ANALYSIS
# ----------------------------------------------------------

def analyze_state_performance(con):

    query = """
        SELECT *
        FROM analytics.vw_state_performance
        ORDER BY late_delivery_percentage DESC
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "state_performance.csv",
        index=False
    )

    print("\nSTATE PERFORMANCE - TOP 10")
    print(result.head(10).to_string(index=False))

    return result


# ----------------------------------------------------------
# 6. SELLER PERFORMANCE ANALYSIS
# ----------------------------------------------------------

def analyze_seller_performance(con):

    query = """
        SELECT *
        FROM analytics.vw_seller_performance
        ORDER BY late_delivery_percentage DESC
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "seller_performance.csv",
        index=False
    )

    print("\nSELLER PERFORMANCE - TOP 10")
    print(result.head(10).to_string(index=False))

    return result


# ----------------------------------------------------------
# 7. PRODUCT CATEGORY ANALYSIS
# ----------------------------------------------------------

def analyze_category_performance(con):

    query = """
        SELECT *
        FROM analytics.vw_category_performance
        ORDER BY late_delivery_percentage DESC
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "category_performance.csv",
        index=False
    )

    print("\nCATEGORY PERFORMANCE - TOP 10")
    print(result.head(10).to_string(index=False))

    return result


# ----------------------------------------------------------
# 8. CUSTOMER SATISFACTION ANALYSIS
# ----------------------------------------------------------

def analyze_customer_satisfaction(con):

    query = """
        SELECT *
        FROM analytics.vw_customer_satisfaction
        ORDER BY refined_delivery_status
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "customer_satisfaction.csv",
        index=False
    )

    print("\nCUSTOMER SATISFACTION")
    print(result.to_string(index=False))

    return result


# ----------------------------------------------------------
# 9. PAYMENT ANALYSIS
# ----------------------------------------------------------

def analyze_payment_methods(con):

    query = """
        SELECT *
        FROM analytics.vw_payment_analysis
        ORDER BY total_payment_value DESC
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "payment_analysis.csv",
        index=False
    )

    print("\nPAYMENT ANALYSIS")
    print(result.to_string(index=False))

    return result


# ----------------------------------------------------------
# 10. FREIGHT ANALYSIS
# ----------------------------------------------------------

def analyze_freight(con):

    query = """
        SELECT *
        FROM analytics.vw_freight_analysis
        ORDER BY late_delivery_percentage DESC
    """

    result = con.execute(query).fetchdf()

    result.to_csv(
        OUTPUT_DIR / "freight_analysis.csv",
        index=False
    )

    print("\nFREIGHT ANALYSIS")
    print(result.to_string(index=False))

    return result


# ----------------------------------------------------------
# 11. EXPORT SUMMARY
# ----------------------------------------------------------

def create_export_summary():

    files = sorted(OUTPUT_DIR.glob("*.csv"))

    summary = []

    for file in files:

        df = pd.read_csv(file)

        summary.append({
            "file_name": file.name,
            "rows": len(df),
            "columns": len(df.columns),
            "file_size_kb": round(
                file.stat().st_size / 1024, 2
            )
        })

    summary_df = pd.DataFrame(summary)

    summary_df.to_csv(
        OUTPUT_DIR / "export_summary.csv",
        index=False
    )

    print("\nEXPORT SUMMARY")
    print(summary_df.to_string(index=False))

    return summary_df


# ----------------------------------------------------------
# 12. MAIN EXECUTION
# ----------------------------------------------------------

def main():

    print("=" * 65)
    print("FLIPKART PULSE - PYTHON ANALYTICS")
    print("=" * 65)

    con = connect_database()

    try:

        inspect_database(con)

        analyze_data_quality(con)

        analyze_delivery_performance(con)

        analyze_state_performance(con)

        analyze_seller_performance(con)

        analyze_category_performance(con)

        analyze_customer_satisfaction(con)

        analyze_payment_methods(con)

        analyze_freight(con)

        create_export_summary()

    finally:

        con.close()

    print("\n" + "=" * 65)
    print("PYTHON ANALYSIS COMPLETED SUCCESSFULLY")
    print("Output directory:", OUTPUT_DIR)
    print("=" * 65)


if __name__ == "__main__":
    main()
