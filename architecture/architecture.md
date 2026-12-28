# AWS Serverless Data Ingestion Architecture

```mermaid
flowchart TD
    A["Local Laptop - products.csv"]
    B["Amazon S3"]
    C["AWS Lambda - Python 3.12"]
    D["Amazon DynamoDB - products-table"]
    E["AWS IAM - Execution Role"]
    F["Amazon CloudWatch - Logs"]

    A -->|Upload CSV| B
    B -->|ObjectCreated Event - .csv| C
    C -->|Batch Write| D
    E -.->|Permissions| C
    C -.->|Execution Logs| F

    style B fill:#569A31,color:#fff
    style C fill:#FF9900,color:#000
    style D fill:#4053D6,color:#fff
    style E fill:#DD344C,color:#fff
    style F fill:#E7157B,color:#fff
```

## Workflow

1. Upload the products.csv file to Amazon S3.
2. S3 automatically triggers AWS Lambda.
3. Lambda reads and processes the CSV using Python.
4. Product records are inserted into DynamoDB.
5. IAM provides the required permissions.
6. CloudWatch captures execution logs.

## Final Result

Successfully ingested 10 product records into DynamoDB.
