import pika, json

def callback(ch, method, properties, body):
    event = json.loads(body)
    print(f"Received event: {event}")

connection = pika.BlockingConnection(pika.ConnectionParameters(host='rabbitmq'))
channel = connection.channel()
channel.queue_declare(queue='notifications')

channel.basic_consume(queue='notifications', on_message_callback=callback, auto_ack=True)

print("Waiting for messages...")
channel.start_consuming()
