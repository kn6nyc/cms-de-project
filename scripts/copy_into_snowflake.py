import snowflake.connector
import os

# Connect to Snowflake
conn = snowflake.connector.connect(
    user=os.getenv('SNOWFLAKE_USER'),
    password=os.getenv('SNOWFLAKE_PASSWORD'),
    account=os.getenv('SNOWFLAKE_ACCOUNT'),
    warehouse='COMPUTE_WH',
    database='CMS_DEMO',
    schema='STG',
    role='DE_DEV'
)

# Create a cursor to execute queries
cursor = conn.cursor()

try:
    # Create table
    print("Creating table...")
    cursor.execute("""
        CREATE OR REPLACE TABLE opt_out_affidavits
        USING TEMPLATE (
            SELECT ARRAY_AGG(OBJECT_CONSTRUCT(*))
            FROM TABLE(
                INFER_SCHEMA(
                    LOCATION => '@cms_raw_stage/opt_out_affidavits/year=latest/',
                    FILE_FORMAT => 'json_default'
                )
            )
        )
    """)
    print("Table created!")

    cursor.execute("""
        TRUNCATE TABLE opt_out_affidavits
    """)

    cursor.execute("""
        COPY INTO opt_out_affidavits
        FROM @cms_raw_stage/opt_out_affidavits/year=latest/
        FILE_FORMAT = (FORMAT_NAME = 'json_default')
        MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
        ON_ERROR = 'CONTINUE'
    """)

    cursor.execute("""
        ALTER WAREHOUSE COMPUTE_WH SUSPEND
    """)

except Exception as e:
    print(f"Error occurred: {e}")
    import traceback
    traceback.print_exc()

finally:
    cursor.close()
    conn.close()
    print("Connection closed")
