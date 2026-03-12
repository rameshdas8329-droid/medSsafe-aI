#!/usr/bin/env python3
"""Standalone Kafka Producer for testing"""
import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer

def main():
    producer = KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    print("Starting Kafka producer...")

    try:
        while True:
            message = {
                'patient_id': f'PAT-{random.randint(1, 5):03d}',
                'timestamp': datetime.now().isoformat(),
                'vitals': {
                    'heart_rate': random.gauss(75, 10),
                    'bp_sys': random.gauss(120, 15),
                    'bp_dia': random.gauss(80, 10),
                    'temperature': random.gauss(36.6, 0.5),
                    'spo2': random.gauss(98, 2),
                    'respiratory_rate': random.gauss(16, 3)
                }
            }

            producer.send('patient_vitals', message)
            print(f"Sent: {message['patient_id']}")
            time.sleep(2)

    except KeyboardInterrupt:
        print("Stopping producer...")
    finally:
        producer.close()

if __name__ == '__main__':
    main()
