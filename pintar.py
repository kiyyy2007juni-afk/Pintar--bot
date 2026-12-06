
import requests, base64, io
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
TELEGRAM_TOKEN="8603229517:AAHb7u8SPP2lJPy23XHldMPm2RSstW45578"
OPENROUTER_KEY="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"
def tanya_ai(pesan, gambar_b64=None):
    headers={"Authorization": f"Bearer {OPENROUTER_KEY}", "Content-Type": "application/json"}
    if gambar_b64:
        content=[{"type":"text","text":pesan},{"type":"image_url","image_url":{"url":f"data:image/jpeg;base64,{gambar_b64}"}}]
    else:
        content=pesan
    data={"model":"openrouter/free","messages":[{"role":"system","content":"Kamu PINTAR, guru + programmer. Jawab Indonesia santai, jelas."},{"role":"user","content":content}]}
    r=requests.post("https://openrouter.ai/api/v1/chat/completions",headers=headers,json=data,timeout=90)
    j=r.json()
    print("STATUS",r.status_code)
    if "choices" in j: return j["choices"][0]["message"]["content"]
    return f"Error {r.status_code}: {j.get('error',j)}"
async def jawab(update: Update, context: ContextTypes.DEFAULT_TYPE):
    teks=update.message.text or "Jelasin gambar ini"
    await update.message.reply_text("PINTAR lagi mikir... 🤔")
    try:
        if teks.lower().startswith("gambar "):
            prompt=teks[7:]
            url=f"https://image.pollinations.ai/prompt/{prompt}"
            await update.message.reply_photo(photo=url, caption=f"Ini gambarnya: {prompt} 🎨")
            return
        await update.message.reply_text(tanya_ai(teks))
    except Exception as e: await update.message.reply_text(f"Error: {e}")
async def jawab_foto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("PINTAR lagi liat fotonya... 👀")
    try:
        f=await update.message.photo[-1].get_file()
        b=await f.download_as_bytearray()
        b64=base64.b64encode(bytes(b)).decode()
        cap=update.message.caption or "Jawab soal di foto ini dengan detail"
        await update.message.reply_text(tanya_ai(cap,b64))
    except Exception as e: await update.message.reply_text(f"Error foto: {e}")
app=ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, jawab))
app.add_handler(MessageHandler(filters.PHOTO, jawab_foto))
print("PINTAR SULTAN SUDAH HIDUP!")
app.run_polling()
