import hashlib

message = "Python Pool"
digest = hashlib.sha256(message.encode("utf-8")).hexdigest()

print(digest)
print(len(digest))
