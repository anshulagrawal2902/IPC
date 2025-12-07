from multiprocessing import shared_memory
import time

SHM_NAME = "mySharedMemory"
SHM_SIZE = 1024

shm = shared_memory.SharedMemory(name=SHM_NAME)

buf = shm.buf

print("Python waiting for Go message...")

time.sleep(1)

go_msg = bytes(buf[:64]).decode()
print("Python read:", go_msg)

# Write reply at offset 256
reply = b"hello from python"
buf[256:256+len(reply)] = reply
print("Python wrote:", reply.decode())

shm.close()
shm.unlink()

