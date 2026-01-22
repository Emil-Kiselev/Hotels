from aiokafka import AIOKafkaProducer
import json

async def send_one(message):
    producer = AIOKafkaProducer(
        bootstrap_servers='broker:9092')
    # Get cluster layout and initial topic/partition leadership information
    await producer.start()
    try:
        # Produce message
        message = json.dumps(message)
        message = message.encode('utf-8')
        await producer.send_and_wait("notifications", message)
    finally:
        # Wait for all pending messages to be delivered or expire.
        await producer.stop()
