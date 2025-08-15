from fastapi import FastAPI
import asyncio
import yfinance as yf
import requests

BOT_TOKEN = "7631070661:AAGmQLtV8DZIq2wUQPAaAvp_YLODwjQqgR4"
CHAT_ID = "5542748243"
SYMBOL = "EURUSD=X"

app = FastAPI()

async def get_signal():
    data = yf.download(SYMBOL, period="2m", interval="1m")
    if len(data) < 2:
        return None
    last_close = data['Close'].iloc[-1].item()
    prev_close = data['Close'].iloc[-2].item()
    if last_close > prev_close:
        return f"📈 BUY Signal for {SYMBOL} — Price: {last_close}"
    elif last_close < prev_close:
        return f"📉 SELL Signal for {SYMBOL} — Price: {last_close}"
    return None

async def signal_loop():
    while True:
        signal = await get_signal()
        if signal:
            requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage?chat_id={CHAT_ID}&text={signal}")
        await asyncio.sleep(60)

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(signal_loop())

@app.get("/")
async def root():
    return {"status": "Bot is running"}
