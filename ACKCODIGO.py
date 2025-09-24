# i2c_ping_0x3c_min.py
import machine, time
i2c = machine.I2C(1, scl=machine.Pin(15), sda=machine.Pin(14), freq=100000)
ADDR = 0x3D
time.sleep_ms(1000)   # tiempo para armar el analizador
print("Probing 0x3C ...")
try:
    i2c.writeto(ADDR, b"", True)   # si falla, usa b"\x00"
    print("ACK de 0x3C")
except OSError as e:
    print("NACK / no responde:", e)
