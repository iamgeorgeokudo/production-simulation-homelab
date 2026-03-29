from flask import Flask, request, jsonify
import pika, json

app = Flask(__name__)

def publish_event(event):
    connection = pika.BlockingConnection(pika.ConnectionParameters(host='rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='notifications')
    channel.basic_publish(exchange='', routing_key='notifications', body=json.dumps(event))
    connection.close()

@app.route("/apply", methods=["POST"])
def apply_loan():
    data = request.json
    publish_event({"type": "LOAN_APPROVED", "user_id": data.get("user_id"), "amount": data.get("amount")})
    return jsonify({"message": "Loan processed"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
