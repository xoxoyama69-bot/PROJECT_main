import socket
import json
import os

UDS_PATH = "/tmp/vllm.sock"

def test_uds_connection():
    if not os.path.exists(UDS_PATH):
        print(f"Error: UDS socket not found at {UDS_PATH}")
        return

    print(f"Connecting to UDS at {UDS_PATH}...")
    
    # Simple check using socket
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
            client.connect(UDS_PATH)
            print("Successfully connected to UDS socket.")
            
            # For a more advanced test, we could send an HTTP GET to /v1/models
            # but since vLLM is speaking HTTP over UDS, we'd need to format it correctly.
            request = b"GET /v1/models HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"
            client.sendall(request)
            
            response = b""
            while True:
                data = client.recv(4096)
                if not data:
                    break
                response += data
            
            print("Response received from server:")
            print(response.decode(errors='ignore')[:500] + "...")
            
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    test_uds_connection()
