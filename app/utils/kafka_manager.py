"""
Apache Kafka Manager for Real-Time Streaming
"""

import json
from datetime import datetime
from kafka import KafkaProducer, KafkaConsumer
from kafka.errors import KafkaError
import streamlit as st

class KafkaManager:
    """Apache Kafka Manager for real-time streaming"""

    def __init__(self, bootstrap_servers=None):
        self.bootstrap_servers = bootstrap_servers or st.session_state.get('kafka_servers', 'localhost:9092')
        self.topic = st.session_state.get('kafka_topic', 'patient_vitals')
        self.producer = None
        self.consumer = None

    def create_producer(self):
        """Create Kafka producer"""
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=self.bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                acks='all',
                retries=3,
                request_timeout_ms=5000
            )
            return True
        except Exception as e:
            return False

    def create_consumer(self, group_id=None):
        """Create Kafka consumer"""
        group_id = group_id or st.session_state.get('kafka_group', 'medsafe_group')
        try:
            self.consumer = KafkaConsumer(
                self.topic,
                bootstrap_servers=self.bootstrap_servers,
                group_id=group_id,
                value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                auto_offset_reset='latest',
                enable_auto_commit=True,
                consumer_timeout_ms=5000
            )
            return True
        except Exception as e:
            return False

    def send_vitals(self, patient_id, vitals):
        """Send vitals to Kafka"""
        if not self.producer:
            if not self.create_producer():
                return False

        message = {
            'patient_id': patient_id,
            'timestamp': datetime.now().isoformat(),
            'vitals': vitals
        }

        try:
            future = self.producer.send(self.topic, message)
            future.get(timeout=10)
            return True
        except KafkaError as e:
            print(f"Send error: {e}")
            return False

    def consume_messages(self, callback, max_messages=100):
        """Consume messages from Kafka"""
        if not self.consumer:
            if not self.create_consumer():
                return []

        messages = []
        try:
            for message in self.consumer:
                callback(message.value)
                messages.append(message.value)
                if len(messages) >= max_messages:
                    break
        except Exception as e:
            print(f"Consume error: {e}")

        return messages

    def close(self):
        """Close connections"""
        if self.producer:
            self.producer.close()
        if self.consumer:
            self.consumer.close()
