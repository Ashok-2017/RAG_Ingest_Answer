import boto3

import json

client_sme = boto3.client('bedrock-runtime')

def lambda_handler(event, context):
    user_input = event['prompt']
    print(user_input)

    message_prompt = [{"role": "user", "content": [{"text": user_input}]}]

    system_prompt = [
      {
       "text": "Act as windturbine assistant. Summarize logs in the five lines"
      }
    ]
    
    request_body = {
      "schemaVersion": "messages-v1",
      "messages": message_prompt,
      "system": system_prompt,
      "inferenceConfig": inf_params,
      
     }

    response = client_sme.invoke_model(
        body=json.dumps(request_body),
        contentType='application/json',
        accept='application/json',
        modelId='',
        trace='ENABLED',
        performanceConfigLatency='standard',
    ) 

    response_dict = response['body'].read()
    print(type(response_dict))

    final_response = response_dict['output']['message']['content'][0]['text']
    print(final_response)

    return {
      'statuscode': 200,
      'body': json.dumps(final_response)
    } 
    
