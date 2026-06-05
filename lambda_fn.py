import json
import urllib.request
import boto3

sns = boto3.client('sns')

TOPIC_ARN = '' #COPY THE ARN LINK HERE

def lambda_handler(event, context):

    latitude = 13.08 #CHENNAI LATITUDE
    longitude = 80.27 #CHENNAI LONGITUDE
#url with rainfall probability parameter
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=precipitation_probability"
#to get more parameters url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,rain,precipitation,relative_humidity_2m,windspeed_10m"
    response = urllib.request.urlopen(url)

    data = json.loads(response.read())

    rain_probability = data['hourly']['precipitation_probability'][0]

    print(f"Rain Probability: {rain_probability}%")

    if rain_probability > 70:

        message = f"""
Rain Alert!

High probability of rain detected.

Chance of rain: {rain_probability}%
Location: Chennai
"""

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='Rain Alert Notification',
            Message=message
        )

        print("Rain alert sent!")

    return {
        'statusCode': 200,
        'body': json.dumps(data)
    }