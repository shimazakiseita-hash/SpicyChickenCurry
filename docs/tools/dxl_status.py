"""モーターの状態を読むだけ (書き込まない. アームは動かない)."""
import time, serial
def crc16(data):
    crc = 0
    for b in data:
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x8005) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc
def read(s, i, addr, n):
    body = bytes([0xFF, 0xFF, 0xFD, 0x00, i, 0x07, 0x00, 0x02, addr & 0xFF, addr >> 8, n & 0xFF, n >> 8])
    c = crc16(body); s.reset_input_buffer(); s.write(body + bytes([c & 0xFF, c >> 8])); s.flush()
    r = s.read(11 + n)
    if len(r) < 11 + n or r[4] != i: return None, None
    return r[8], int.from_bytes(r[9:9 + n], 'little')
names = {2:'1 根元',3:'2 肩',4:'3 上腕ねじり',5:'4 肘',6:'5 前腕ねじり',7:'6 手首曲げ',8:'7 手ねじり',9:'指'}
bits = {0:'電圧',2:'過熱',3:'エンコーダ',4:'電気的衝撃',5:'過負荷'}
with serial.Serial('/dev/ttyUSB0', 3000000, timeout=0.05) as s:
    for i in range(2, 10):
        e, hw = read(s, i, 70, 1); time.sleep(0.005)
        _, torque = read(s, i, 64, 1); time.sleep(0.005)
        _, temp = read(s, i, 146, 1); time.sleep(0.005)
        _, volt = read(s, i, 144, 2); time.sleep(0.005)
        _, cur = read(s, i, 126, 2); time.sleep(0.005)
        _, pos = read(s, i, 132, 4); time.sleep(0.005)
        if hw is None: print(f'ID{i} {names[i]}: 返事なし'); continue
        err = [v for b, v in bits.items() if hw >> b & 1]
        cur_s = cur - 65536 if cur and cur > 32767 else cur
        print(f'ID{i} {names[i]:10s} 温度 {temp}°C 電圧 {volt/10 if volt else 0:.1f}V トルク{"ON" if torque else "OFF"} 電流 {cur_s} エラー {err or "なし"} (status {e})')
