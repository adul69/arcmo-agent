# 🤖 ArcMo Agent

> **AI-Powered Assistant for ARC Network** — Built with MiMo AI

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com)
[![ARC Network](https://img.shields.io/badge/ARC-Network-purple.svg)](https://arc.network)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📖 Overview

**ArcMo Agent** is an AI-powered conversational agent for **ARC Network** — a Layer-1 blockchain with **USDC as native gas token** and sub-second finality.

Users can interact with ARC blockchain using **natural language** powered by **MiMo AI**:

- 💬 "Check my USDC balance"
- 🌉 "Bridge 100 USDC to Ethereum"
- 🔄 "Swap 50 USDC to ETH"
- 📤 "Send 25 USDC to 0x..."

---

## 🎯 Key Features

| Feature | Description |
|---------|-------------|
| **Natural Language Interface** | Chat with AI to perform blockchain operations |
| **MiMo AI Integration** | Powered by Xiaomi MiMo V2.5 model |
| **ARC Network Support** | Bridge, Swap, Send USDC on ARC |
| **Real-time Balance** | Check USDC balance across chains |
| **Transaction History** | AI explains your transactions |
| **Fee Estimation** | Smart gas fee predictions |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    ArcMo Agent                          │
├─────────────────────────────────────────────────────────┤
│  Frontend (HTML/CSS/JS)                                 │
│    ↓                                                    │
│  Flask API Server                                       │
│    ↓                                                    │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐ │
│  │  MiMo AI    │    │ ARC Network │    │  Wallet     │ │
│  │  (NLP)      │    │ (Blockchain)│    │  (Keys)     │ │
│  └─────────────┘    └─────────────┘    └─────────────┘ │
│         ↓                  ↓                  ↓         │
│    Parse Intent    Execute Txns         Sign & Send     │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone https://github.com/adul69/arcmo-agent.git
cd arcmo-agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your API keys
```

### 4. Run Application

```bash
python app.py
```

Visit `http://localhost:5000` to start chatting!

---

## 🔑 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `MIMO_API_KEY` | MiMo AI API key | ✅ Yes |
| `MIMO_API_URL` | MiMo API endpoint | No (default: xiaomimimo.com) |
| `ARC_RPC_URL` | ARC Network RPC | No (default: testnet) |
| `WALLET_ADDRESS` | Your wallet address | Optional |
| `WALLET_PRIVATE_KEY` | Wallet private key | Optional |

---

## 💡 How It Works

### Step 1: User sends message
```
User: "Bridge 100 USDC to Ethereum"
```

### Step 2: MiMo AI parses intent
```json
{
  "action": "bridge",
  "params": {
    "amount": 100,
    "token": "USDC",
    "destination": "Ethereum"
  }
}
```

### Step 3: Execute on ARC Network
- Uses ARC App Kit for bridge operations
- Sub-second finality confirmation
- USDC native gas (no ETH needed!)

### Step 4: Return result to user
```
ArcMo: "Successfully initiated bridge of 100 USDC to Ethereum. 
       TX: 0x... | Finality: <1s"
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **AI Model** | Xiaomi MiMo V2.5 |
| **Backend** | Python + Flask |
| **Blockchain** | ARC Network (EVM compatible) |
| **SDK** | ARC App Kit (Bridge, Swap, Send) |
| **Gas Token** | USDC (native) |
| **Finality** | Sub-second deterministic |

---

## 📁 Project Structure

```
arcmo-agent/
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment template
├── .env                # Your config (gitignored)
├── .gitignore
├── README.md
├── templates/
│   └── index.html      # Chat UI
└── arc_sdk/
    └── (future ARC integration)
```

---

## 🔐 Security Notes

- **Never commit `.env`** — it contains your API keys
- **Private keys** — only use for testing, not production
- **Demo mode** — works without API keys (limited features)

---

## 🌐 Deployment

### Option A: PythonAnywhere (Free)

1. Upload files to PythonAnywhere
2. Set environment variables in Web tab
3. Configure WSGI file

### Option B: Vercel

```bash
npm i -g vercel
vercel --prod
```

### Option C: Railway

```bash
railway login
railway init
railway up
```

---

## 📊 ARC Network Info

| Property | Value |
|----------|-------|
| **Type** | Layer-1 Blockchain |
| **Gas Token** | USDC |
| **Finality** | <1 second |
| **Compatibility** | EVM (Solidity) |
| **Testnet** | testnet.arcscan.app |
| **Faucet** | faucet.circle.com |

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🙏 Acknowledgments

- **Xiaomi MiMo** — AI model powering the agent
- **ARC Network** — Next-gen Layer-1 blockchain
- **Circle** — USDC and ARC platform integration

---

## 📧 Contact

- **GitHub**: [@adul69](https://github.com/adul69)
- **Project**: [ArcMo Agent](https://github.com/adul69/arcmo-agent)

---

<p align="center">
  Built with ❤️ using MiMo AI + ARC Network
</p>
