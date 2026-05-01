import os
import json
import requests
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# ─── Config ───
MIMO_API_KEY = os.getenv("MIMO_API_KEY", "")
MIMO_API_URL = os.getenv("MIMO_API_URL", "https://api.xiaomimimo.com/v1")
ARC_RPC_URL = os.getenv("ARC_RPC_URL", "https://rpc.testnet.arc.network")
WALLET_ADDRESS = os.getenv("WALLET_ADDRESS", "")
WALLET_PRIVATE_KEY = os.getenv("WALLET_PRIVATE_KEY", "")

# ─── ARC Network Info ───
ARC_CHAINS = {
    "arc_testnet": {
        "name": "Arc Testnet",
        "chain_id": 2026,
        "rpc": "https://rpc.testnet.arc.network",
        "explorer": "https://testnet.arcscan.app",
        "usdc": "0x...",  # USDC contract on Arc Testnet
    }
}

def call_mimo_ai(user_message, context=""):
    """Call MiMo AI API for natural language processing"""
    if not MIMO_API_KEY:
        return {"error": "MiMo API key not configured"}
    
    system_prompt = """You are ArcMo Agent, an AI assistant for ARC Network.
You help users interact with ARC blockchain using natural language.
You can:
- Analyze portfolio and balances
- Help with bridge/swap/send USDC
- Explain transactions
- Provide DeFi recommendations

When user wants to do a transaction, extract:
- action: bridge, swap, send, check_balance
- amount: number
- token: USDC, ETH, etc
- destination: chain or address

Respond in JSON format:
{
  "reply": "your response to user",
  "action": "bridge|swap|send|check_balance|chat",
  "params": {
    "amount": null,
    "token": null,
    "destination": null
  }
}"""
    
    headers = {
        "Authorization": f"Bearer {MIMO_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "MiMo-V2.5",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        "temperature": 0.7,
        "max_tokens": 1024
    }
    
    try:
        response = requests.post(
            f"{MIMO_API_URL}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        ai_response = result["choices"][0]["message"]["content"]
        
        # Try parse as JSON
        try:
            parsed = json.loads(ai_response)
            return parsed
        except:
            return {"reply": ai_response, "action": "chat", "params": {}}
    except Exception as e:
        return {"reply": f"AI Error: {str(e)}", "action": "error", "params": {}}


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    
    if not user_message:
        return jsonify({"error": "Message required"}), 400
    
    # Call MiMo AI
    ai_response = call_mimo_ai(user_message)
    
    # If action is detected, execute on ARC Network
    action = ai_response.get("action", "chat")
    params = ai_response.get("params", {})
    
    result = {
        "reply": ai_response.get("reply", ""),
        "action": action,
        "params": params
    }
    
    # Execute blockchain action if needed
    if action == "check_balance":
        result["balance"] = get_arc_balance()
    elif action == "bridge":
        result["bridge_status"] = execute_bridge(params)
    elif action == "swap":
        result["swap_status"] = execute_swap(params)
    elif action == "send":
        result["send_status"] = execute_send(params)
    
    return jsonify(result)

@app.route("/api/balance", methods=["GET"])
def get_balance():
    return jsonify({"balance": get_arc_balance()})

def get_arc_balance():
    """Get USDC balance on ARC Network"""
    # Demo mode - return mock balance
    return {
        "usdc": 1000.00,
        "chain": "Arc Testnet",
        "address": WALLET_ADDRESS or "0x..."
    }

def execute_bridge(params):
    """Execute bridge transaction on ARC Network"""
    # In production, this would use ARC App Kit
    return {
        "status": "demo",
        "message": "Bridge functionality requires ARC App Kit integration",
        "params": params
    }

def execute_swap(params):
    """Execute swap on ARC Network"""
    return {
        "status": "demo",
        "message": "Swap functionality requires ARC App Kit integration",
        "params": params
    }

def execute_send(params):
    """Execute send USDC on ARC Network"""
    return {
        "status": "demo",
        "message": "Send functionality requires ARC App Kit integration",
        "params": params
    }

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
