import json 

import boto3

client_bedrock_knowledgebase = boto3.client('bedrock-agent-runtime')

def lambda_handler(event, context):
    print(event['prompt'])

    user_prompt=event['prompt']

   
    client_knowledgebase = client_bedrock_knowledgebase.retrieve_and_generate(
      input={
         'text': user_prompt
      },
      
    retrieveAndGenerateConfiguration={
      'type': 'KNOWLEDGE_BASE',
      'knowledgeBaseConfiguration': {
        'knowledgeBaseId': '',
        'modelArn': ''
        }
      }
    )
     
   print(client_knowledgebase)



x=lambda_handler(event, context)

print(x)
       
    
      
           
          
          
