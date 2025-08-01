import sys, os, subprocess
sys.path.append("./backend/")
from WebServer import WebServer

def main():
    if not os.path.exists("./local_storage"):
        subprocess.run(["python", "./data/CustomData.py"])
        subprocess.run(["python", "./data/ProductData.py"])
        subprocess.run(["python", "./data/PurchaseData.py"])
        
    server = WebServer()
    
    server.run()

if __name__ == "__main__":
    main()