#!/usr/bin/env python3
import binascii

def xor_repeat(data: bytes, key: bytes) -> bytes:
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

def generate_ciphertext() -> str:
    flag = b"FLAG{xor_known_plaintext}"
    prefix = b"The secret flag is: "
    key = b"key12345"
    pt = prefix + flag
    ct = xor_repeat(pt, key)
    return binascii.hexlify(ct).decode()

def check_solution(candidate: str) -> bool:
    return candidate == "FLAG{xor_known_plaintext}"

if __name__ == "__main__":
    print(generate_ciphertext())
