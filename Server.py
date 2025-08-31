import threading
import socket
import time

host="127.0.0.1" # Local_Host_IP
port =55555

server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((host,port))

server.listen()

clients=[] # adding the new client into this list
names=[] # name of the client

def Broadcast(message):
    for client in clients:
        broadcasting_mesage='{}'.format(message)
        client.send(broadcasting_mesage.encode())

def Handler(client):
    while True:
        try:
            message=client.recv(1024)
            Broadcast(message)
        except:
            index=clients.index(client)
            clients.remove(client)
            client.close()
            name=names[index]
            Broadcast('{} left the chat'.format(name))
            names.remove(name)
            break

def receiver():
    while True:
        client,address=server.accept()
        print(f"connected with {address}")
        client.send(b'say your name')
        name=client.recv(1024)
        clients.append(client)
        names.append(name)
        print(f'name of the client {name}')
        Broadcast(f"{name} joined our chat")

        t1=threading.Thread(target=Handler,args=(client,))
        t1.start()

if __name__=="__main__":
    print("server started")
    receiver()


        







