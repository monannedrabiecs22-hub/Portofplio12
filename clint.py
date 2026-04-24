import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    # إرسال الهوية أولاً
    s.sendall(b"CLIENT_AUTH_KEY")
    
    # استقبال الوقت
    data = s.recv(1024)
    print(f"successful: {data.decode()}")