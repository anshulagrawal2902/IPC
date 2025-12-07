from multiprocessing import shared_memory
import time

SHM_NAME = "mySharedMemory"
SHM_SIZE = 1024

# Create shared memory
shm = shared_memory.SharedMemory(name=SHM_NAME, create=True, size=SHM_SIZE)

buf = shm.buf

# Write a message to offset 0
msg = b"hello from producer"
buf[:len(msg)] = msg
print("Producer wrote:", msg.decode())

# Wait for consumer to write a reply at offset 256
print("Producer waiting for consumer reply...")
while buf[256] == 0:  # check first byte of reply
    time.sleep(0.1)

reply = bytes(buf[256:256+64]).split(b'\x00')[0]
print("Producer read reply:", reply.decode())

# Cleanup

