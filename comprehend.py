import boto3

with open(r"C:\Users\magap\Downloads\AWS_Academy_Graduate___AWS_Academy_Cloud_Foundations_Badge20250717-27-qi949k.pdf", 'rb') as file:
    file_bytes = file.read()


textract = boto3.client('textract')


response = textract.detect_document_text(Document={'Bytes': file_bytes})


extracted_text = ''
for block in response['Blocks']:
    if block['BlockType'] == 'LINE':
        extracted_text += block['Text'] + ' '


comprehend = boto3.client('comprehend')

sentiment_result = comprehend.detect_sentiment(Text=extracted_text, LanguageCode='en')


print("Sentiment:", sentiment_result['Sentiment'])
