
import boto3
import csv
import json
import io
from decimal import Decimal
from urllib.parse import unquote_plus

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('products-table')


def lambda_handler(event, context):

    total_records = 0

    for record in event['Records']:

        bucket = record['s3']['bucket']['name']
        key = unquote_plus(record['s3']['object']['key'])

        print(f"Processing file: {key}")

        response = s3.get_object(Bucket=bucket, Key=key)

        content = response['Body'].read().decode('utf-8-sig')

        csv_reader = csv.DictReader(io.StringIO(content))

        with table.batch_writer() as batch:

            for row in csv_reader:

                item = {
                    'ProductID': row['ProductID'],
                    'Name': row['Name'],
                    'Price': Decimal(row['Price'])
                }

                batch.put_item(Item=item)
                total_records += 1

        print(f"Successfully processed: {key}")

    print(f"Total records inserted: {total_records}")

    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 'CSV ingestion completed successfully',
            'records_processed': total_records
        })
    }
