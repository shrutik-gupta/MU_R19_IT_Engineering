import json

def lambda_handler(event, context):

    my_string = "i love python"
    for value in my_string:
        if value == "p":
            continue
        print(value) 
    
    # Return a success response for Lambda
    return {
        'statusCode': 200,
        'body': json.dumps('Lambda function executed successfully!')
    }