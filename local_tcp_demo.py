import socket
def demo():
    # All communication stays on 127.0.0.1 and both ends are owned by this process.
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as server:
        server.settimeout(3)
        server.bind(('127.0.0.1',0))
        server.listen(1)
        with socket.create_connection(server.getsockname(),timeout=3) as client:
            connection,_=server.accept()
            with connection:
                connection.settimeout(3)
                client.sendall(b'hello')
                client.shutdown(socket.SHUT_WR)
                parts=[]
                while chunk:=connection.recv(1024): parts.append(chunk)
                received=b''.join(parts)
                assert received==b'hello'
                print('Server received:',received.decode())
if __name__=='__main__': demo()
