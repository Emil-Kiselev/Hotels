from aiokafka import AIOKafkaConsumer
import asyncio


async def process_msg_batch(messages):
    for msg in messages:
        print("consumed:", msg.topic, msg.partition, msg.offset,
              msg.key, msg.value, msg.timestamp)


async def consume():
    consumer = AIOKafkaConsumer(
        'notifications',
        bootstrap_servers='broker:9092',
        group_id="my-group",
    )
    await consumer.start()

    while True:
        result = await consumer.getmany(timeout_ms=10 * 100)
        for tp, messages in result.items():
            if messages:
                await process_msg_batch(messages)
                await consumer.commit({tp: messages[-1].offset + 1})