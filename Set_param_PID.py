from pymavlink import mavutil
import time
import socket
import os

interface = "Ethernet"
ip = "192.168.0.2"
msk = "255.255.255.0"
gateway = "192.168.0.1"
matip = "192.168.0.7"
port = 5760
os.system(f'netsh interface ip set address name="{interface}" static {ip} {msk} {gateway}')

timeout = 30
startTime = time.time()
while True:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        s.connect((matip, port))
        s.close()
        print(f"Контроллер доступен")
        break
    except (socket.timeout, ConnectionRefusedError, OSError):
        print(".", end="", flush=True)
        time.sleep(0.5)
    if time.time() - startTime > timeout:
        print("Не удалось подключиться к контроллеру")
        input("\nНажмите Enter для выхода...")
        exit(1)

def connect(address):
    master = mavutil.mavlink_connection(address)
    master.wait_heartbeat(timeout=5)
    if master != 0:
        print(f"Подключенно")
        return master
    else:
        return None
def get_param(master, name, timeout=3):
    master.mav.param_request_read_send(
        master.target_system,
        master.target_component,
        name.encode("utf-8"),
        -1
    )
    start = time.time()
    while time.time() - start < timeout:
        msg = master.recv_match(type="PARAM_VALUE", blocking=True, timeout=1)
        if msg:
            if isinstance(msg.param_id, bytes):
                param_id = msg.param_id.decode("utf-8").strip("\x00")
            else:
                param_id = msg.param_id.strip("\x00")
            if param_id == name:
                return msg.param_value
    return None
def set_param(master, name, value, param_type=mavutil.mavlink.MAV_PARAM_TYPE_REAL32):
    master.mav.param_set_send(
        master.target_system,
        master.target_component,
        name.encode("utf-8"),
        float(value),
        param_type
    )
    time.sleep(0.5)
    new_val = get_param(master, name)
    if round(new_val, 3) == round(value, 3):
        return True
    else:
        return False
if __name__ == "__main__":
    master = connect("tcp:192.168.0.7:5760")
    if master:
        success = True
        success &= set_param(master, "ATC_STR_RAT_P", 0.2)
        success &= set_param(master, "ATC_STR_RAT_I", 0.09)
        success &= set_param(master, "ATC_STR_RAT_IMAX", 0.7)
        success &= set_param(master, "WP_SPEED", 1.5)
        if success:
            print("\nПараметры успешно установлены")
        else:
            print("\nНеудалось установить парамтеры")

        input("\nНажмите Enter для выхода...")
    else:
        print("\nНеудалось установить парамтеры")
        input("\nНажмите Enter для выхода...")