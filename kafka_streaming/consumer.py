#!/usr/bin/env python3
"""Standalone Kafka Consumer for testing"""
import json
from kafka import KafkaConsumer

def main():
    consumer = KafkaConsumer(
        'patient_vitals',
        bootstrap_servers='localhost:9092',
        group_id='test_group',
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        auto_offset_reset='latest'
    )

    print("Starting Kafka consumer...")

    try:
        for message in consumer:
            print(f"Received: {message.value}")

    except KeyboardInterrupt:
        print("Stopping consumer...")
    finally:
        consumer.close()

if __name__ == '__main__':
    main()
