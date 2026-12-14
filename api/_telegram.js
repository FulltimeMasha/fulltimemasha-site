// Best-effort Telegram notify — never throws.
export async function notifyTelegram(text, opts = {}) {
  const token = opts.token || process.env.TELEGRAM_BOT_TOKEN, chatId = opts.chatId || process.env.TELEGRAM_CHAT_ID;
  if (!token || !chatId) return;
  try {
    await fetch(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: chatId, text }),
    });
  } catch (e) { /* best-effort only */ }
}
