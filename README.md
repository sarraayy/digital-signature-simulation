# Digital Signature Simulation

This project demonstrates a basic digital signature system using Python.

The simulation shows how a message can be:
- hashed using SHA-256
- signed using a private key
- verified using a public key
- rejected if the message is tampered with

## Purpose

The purpose of this project is to model how digital signatures provide authentication and data integrity in secure communication systems.

## How It Works

1. The sender creates a message.
2. The message is hashed using SHA-256.
3. The hash is signed using a private key.
4. The receiver verifies the signature using a public key.
5. If the message is changed, verification fails.

## How to Run

Make sure Python is installed.

Run:

```bash
python digital_signature_simulation.py
