import boto3


OUTPUT_BUCKET = "s3://aws-athena-query-results-ap-northeast-1-927009813210/"
CATALOG_NAME = "AwsDataCatalog"
DATABASE_NAME = "ikdstack-share-database"
TABLE_NAME = "ikdstack-share-customer-voice-table"

athena = boto3.client("athena")

QUERY = 'SELECT * FROM "ikdstack-share-database"."ikdstack-share-customer-voice-table" LIMIT 10;'

response = athena.start_query_execution(
    QueryString=QUERY,
    QueryExecutionContext={
            'Database': DATABASE_NAME,
            'Catalog': CATALOG_NAME
        },
    ResultConfiguration={
        'OutputLocation': OUTPUT_BUCKET,
    }
)

# QueryExecutionId の取得
query_exec_id = response["QueryExecutionId"]

# クエリーが終了するまで待機
status = ""
while status != "SUCCEEDED":
    response = athena.get_query_execution(QueryExecutionId=query_exec_id)
    status = response["QueryExecution"]["Status"]["State"]
    print(status)

# クエリーの結果取得
response = athena.get_query_results(QueryExecutionId=query_exec_id)
print("--- Query Result ---")
print(response)
