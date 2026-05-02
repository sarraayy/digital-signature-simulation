import hashlib
import time

# RSA example values
# These numbers are for demonstration only, not for real security.
n = 3233
e = 17
d = 2753

def hash_message(message):
  hash_value = hashlib.sha256(message.encode()).hexdigest()
  return int(hash_value, 16) % n

def sign_message(message):
  h = hash_message(message)
  signature = pow(h, d, n)
  return signature

def verify_signature(message, signature):
  h = hash_message(message)
  verified_hash = pow(signature, e, n)
  return h == verified_hash

# Test cases
tests = [
  ("Original message", "Transfer $100 to Bob"),
  ("Tampered message", "Transfer $900 to Bob").
]

original_message = "Transfer $100 to Bob"

start = time.time()
signature = sign_message(original_message)
sign_time = time.time() - start

results = []

for test_name, message in tests:
  start = time.time()
  valid = verify_signature(message, signature)
  verify_time = time.time() - start
  results.append([test_name, message, valid, verify_time)]

print("Digital Signature Simulation Results")
print("------------------------------------")
print(f"Original Message: {original_message}")
print(f"Original Signature: {signature}")
print(f"Signing Time: {sign_time:.8f}seconds")
print()

for row in results:
  print(f"Test: {row[0]}")
  print(f"Message: {row[1]}")
  print(f"Signature Valid: {row[2]}")
  print(f"Verification Time: {row[3]:.8f}seconds")
  print()
  
  




