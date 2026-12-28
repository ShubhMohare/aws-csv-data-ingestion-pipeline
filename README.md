# aws-csv-data-ingestion-pipeline
Serverless event-driven CSV data ingestion pipeline using Amazon S3, AWS Lambda, Python, DynamoDB, IAM and CloudWatch.

# AWS Serverless CSV Data Ingestion Pipeline

## Project Overview

An automated, event-driven data ingestion pipeline using AWS services. The pipeline processes CSV files uploaded to Amazon S3, converts the data into structured records using Python, and stores them in Amazon DynamoDB.

## Technologies Used

- Amazon S3
- AWS Lambda (Python 3.12)
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch
- GitHub

## Architecture

```mermaid
flowchart LR
    A[CSV File] --> B[Amazon S3]
    B -->|S3 Event| C[AWS Lambda]
    C --> D[Amazon DynamoDB]
    E[AWS IAM] -.-> C
    C -.-> F[CloudWatch Logs]
```

## Implementation

1. Created a CSV file containing 10 product records.
2. Created an S3 bucket for CSV file storage.
3. Created a DynamoDB table with ProductID as the partition key.
4. Configured an IAM execution role with required permissions.
5. Developed a Python Lambda function to process CSV files.
6. Configured an S3 event trigger with the .csv suffix.
7. Inserted records into DynamoDB using batch_writer().
8. Monitored Lambda execution using CloudWatch.

## Project Structure

- architecture/ - Architecture documentation
- data/ - Sample CSV dataset
- iam/ - IAM permission policy
- lambda/ - Python Lambda function
- screenshots/ - Implementation screenshots

## Implementation Screenshots

### S3 CSV Upload

![S3 Upload](screenshots/01-s3-csv-upload.webp.png)

### S3 Lambda Trigger

![Lambda Trigger](screenshots/02-s3-lambda-trigger.webp.png)

### Lambda Function

![Lambda Code](screenshots/06-lambda-python-code.webp.png)

### DynamoDB Successful Output

![DynamoDB Output](screenshots/03-dynamodb-success-output.webp.png)

### CloudWatch Logs

![CloudWatch Logs](screenshots/07-cloudwatch-success-logs.webp.png)

## Troubleshooting

During implementation, Lambda encountered a Runtime.ImportModuleError due to an incorrect Python file name.

The issue was resolved by renaming the file to lambda_function.py, verifying the Python runtime and handler configuration, and redeploying the function.

## Deployment Note

Replace the AWS account ID and S3 bucket name placeholders in the IAM policy with your own values before deployment.

## Final Result

- Successfully processed 10 product records.
- Automated CSV ingestion using S3 events.
- Stored structured product data in DynamoDB.
- Implemented IAM permissions and CloudWatch logging.
- Completed a serverless data ingestion workflow.

## Author

Shubham Mohare

AWS Cloud & DevOps

