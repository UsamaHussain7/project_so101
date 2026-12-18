import serial

PORT = "/dev/serial/by-id/usb-1a86_USB_Single_Serial_5AB0179161-if00"
BAUD = 1000000

def packet(servo_id, instr, params=()):
    body = [servo_id, len(params) + 2, instr, *params]
    return bytes([0xFF, 0xFF, *body, (~sum(body)) & 0xFF])

def read_reg(s, servo_id, addr, n):
    s.reset_input_buffer()
    s.write(packet(servo_id, 0x02, [addr, n]))
    r = s.read(6 + n)
    if len(r) != 6 + n:
        raise IOError(f"servo {servo_id}: no or short reply")
    return r[5:5 + n]

def read_position(s, servo_id):
    d = read_reg(s, servo_id, 0x38, 2)
    return d[0] + d[1] * 256

def read_state(s, servo_id):
    d = read_reg(s, servo_id, 0x38, 8)
    pos = d[0] + d[1] * 256
    load_raw = d[4] + d[5] * 256
    load = (load_raw & 0x3FF) * (-1 if load_raw & 0x400 else 1)
    return pos, load, d[6] / 10, d[7]

def write_reg(s, servo_id, addr, data):
    s.reset_input_buffer()
    s.write(packet(servo_id, 0x03, [addr, *data]))
    r = s.read(6)
    if len(r) != 6 or r[4] != 0:
        raise IOError(f"servo {servo_id}: write failed, reply {r.hex(' ')}")

def ping(s, servo_id):
    s.reset_input_buffer()
    s.write(packet(servo_id, 0x01))
    r = s.read(6)
    return len(r) == 6 and r[2] == servo_id and r[4] == 0
