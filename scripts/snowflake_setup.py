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
    # Create file format
    print("Creating file format...")
    cursor.execute("""
        CREATE OR REPLACE FILE FORMAT json_default
        TYPE = 'JSON'
        STRIP_OUTER_ARRAY = TRUE
    """)
    print("File format created!")

    # Create stage
    print("Creating stage...")
    cursor.execute("""
        CREATE OR REPLACE STAGE cms_raw_stage
        STORAGE_INTEGRATION = s3_integration
        URL = 's3://cms-de-project-eileen/'
        FILE_FORMAT = json_default
    """)
    print("Stage created!")

    # Grant usage
    print("Granting usage..")
    cursor.execute("""
        GRANT USAGE ON INTEGRATION s3_integration TO ROLE DE_DEV;
    """)
    print("Usage granted!")

except Exception as e:
    print(f"Error occurred: {e}")
    import traceback
    traceback.print_exc()

finally:
    cursor.close()
    conn.close()
    print("Connection closed")
