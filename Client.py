import socket
import threading

client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect(("127.0.0.1",55555))

name_of_the_client=input()

def receive():
    while True:
        try:
            message=client.recv(1024)
            if message.decode()=="say your name":
                message_to_server=name_of_the_client
                client.send(message_to_server.encode())
            else: 
                print(message)
        except:
            client.close()

def write():
    while True:
        new_message=f'{name_of_the_client} : {input("")}'
        client.send(new_message.encode())

t1=threading.Thread(target=receive)
t2=threading.Thread(target=write)
t1.start()
t2.start()
t1.join()
t2.join()