import boto3
import time


#AWS SDK for Python
ddb =  boto3.client('dynamodb', region_name='us-east-1' )
# The name of the Table
TABLE_NAME = 'Agrivision'

#Create the Table
resp = ddb.create_table(
    TableName=TABLE_NAME,

    #KeySchema defining how the data will be structured
    KeySchema=[
        {'AttributeName': 'PK', 'AttributeType': 'S'},      #String Type
        {'AttributeName': 'SK', 'AttributeType': 'S'},      #String Type
        {'AttributeName': 's3_key', 'AttributeType': 'S'}   #For Global Search Index
    ],

    #Billing Mode  Pay Per Request
    #(It is Free Tier*)
    BillingMode='PAY_PER_REQUEST',

    #Global Secondary Index (GSI) for fast lookups on the s3 bucket
    GlobalSecondaryIndexes=[
    {
        'IndexName': 's3_key_index',
        'KeySchema': [{'AttributeName': 's3_key', 'KeyType': 'HASH'}],
        'Projection': {'ProjectionType': 'ALL'}
    }
    ]
    )

print("Creating Table....:", resp)


#Wait for table to be ready
while True:
    status = ddb.describe_table(TableName=TABLE_NAME)['Table']['TableStatus']
    print('Table Status is:', status)

    if status == 'ACTIVE':
        break
    time.sleep(4)

#Enabling TTL(Time To Live) for weather data to expire'
#TTL will use the attribute 'expires_at'
resp = ddb.update_time_to_live(
    TableName = TABLE_NAME,
    TimeToLiveSpecification = {'Enabled':True, 'AttributeName': 'expires_at'}
    )

print("Enabled TTL on 'expires_at':", resp



















)