import boto3

import json

client_db = boto3.client('dynamodb')

def lambda_handler(event, context):
    print(f"This is the input from agent{event}")
    account_id = event['AccountID']
    response = client_db.get_item(
         TableName='',
         Key={'AccountID': {'N': account_id}})
    print(response)

    response_body = {
      'statusCode': 200,
      'body': json.dumps('Hello from Lambda')
     }

    action_response = {
      'actionGroup': event['actionGroup'],
      'apiPath': event['apiPath'],
      'httpMethod': event['httpMethod'],
      'httpStatusCode': 200,
      'responseBody': response-body

   }

    session_attributes = event['sessionAttributes']
    prompt_session_attributes = event['promptSessionAttributes']
   
    api_response = {
      'messageVersion': '1.0',
      'response': action_response,
      'sessionAttributes': session_attributes,
      'promptSessionAttributes': prompt_session_attributes
   }

    return api_response

x = lambda_handler(event, context)

print(x)
