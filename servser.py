import socket
import datetime

# إعدادات الخادم
HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(" enter  your  data ")
    
    while True:
        conn, addr = s.accept()
        with conn:
            # مرحلة الـ Handshake
            data = conn.recv(1024).decode()
            if data == "CLIENT_AUTH_KEY": # مثال لهوية العميل
                # إرسال الوقت الحالي
                current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                conn.sendall(current_time.encode())
            else:
                conn.sendall("Unauthorized".encode())
