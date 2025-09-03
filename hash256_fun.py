import hashlib

data = "hello, world!"

hash_object = hashlib.sha256(data.encode())
hash_hex = hash_object.hexdigest()

print(f"SHA-256 hash av strängen '{data}' är: {hash_hex}")

# 1010 --> 1*(2^3) + 0*(2^2) + 1*(2^1) + 0*(2^0)
# Binära representationer

hash_object_2 = hashlib.sha3_256(data.encode())
hash_hex_2 = hash_object_2.hexdigest()

print(f"SHA3-256 hash av strängen '{data}' är: {hash_hex_2}")


hash_object_3 = hash(data)

print(f"Pythons inbyggda hash av strängen '{data}' är: {hash_object_3}")

print(hash(23))
print(h_value:=hash("Hej"))
print(f"{hash(h_value):e}")
