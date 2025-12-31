import os
import subprocess
import sys
import time
from pyngrok import ngrok

print("🚀 INITIALIZING MASTER BOT...")

# --- 1. SYSTEM REPAIR & INSTALL ---
def repair_system():
    print("🛠️  Checking and Installing Dependencies...")
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found! Please ensure all files are in the same folder.")
        return False

    try:
        # Install packages from requirements.txt
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "--no-cache-dir"])
        print("✅ Dependencies Installed.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Error installing dependencies: {e}")
        return False

# --- 2. LAUNCHER ---
if __name__ == "__main__":
    if repair_system():
        print("✅ System Ready. Launching App...")
        
        # Kill old streamlit processes if needed
        if os.name == 'posix':
            os.system("pkill -9 streamlit")
        
        # NGROK CONFIGURATION
        # REPLACE THIS WITH YOUR OWN NGROK AUTH TOKEN
        NGROK_AUTH_TOKEN = "37HhDOnG7J2UYRnzapiXYja4nGa_4sPKvnPJ4TqdjRB7Gyeej" 
        
        if NGROK_AUTH_TOKEN:
            print("🔗 Setting up Ngrok Tunnel...")
            try:
                os.environ["NGROK_AUTHTOKEN"] = NGROK_AUTH_TOKEN
                ngrok.set_auth_token(NGROK_AUTH_TOKEN)
                
                # Kill previous ngrok tunnels
                ngrok.kill()
                
                # Open a HTTP tunnel on port 8501
                public_url = ngrok.connect(8501).public_url
                print(f"\n💎 MASTER LINK: {public_url}\n")
            except Exception as e:
                print(f"⚠️  Ngrok Error: {e}")
                print("   (The app will still run locally on localhost:8501)")
        
        # Start Streamlit
        try:
            subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501", "--server.headless", "true"])
        except KeyboardInterrupt:
            print("\n🛑 Bot Stopped.")
    else:
        print("❌ Setup failed. Please check your Python installation.")


