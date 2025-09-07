const chatContainer = document.getElementById("chat-container");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const resetBtn = document.getElementById("reset-btn");
const historyDiv = document.getElementById("history");
const sidebar = document.getElementById("sidebar");
const container = document.getElementById("container");
const toggleBtn = document.getElementById("toggle-btn");

function appendMessage(sender, text) {
  const msg = document.createElement("div");
  msg.className = sender;
  msg.textContent = text;
  chatContainer.appendChild(msg);
  chatContainer.scrollTop = chatContainer.scrollHeight;

  if (sender === "user") {
    const hist = document.createElement("div");
    hist.textContent = text;
    historyDiv.appendChild(hist);
  }
}

async function sendMessage() {
  const text = userInput.value.trim();
  if (!text) return;
  appendMessage("user", text);
  userInput.value = "";

  const typingMsg = document.createElement("div");
  typingMsg.className = "bot";
  typingMsg.textContent = "🤖 Typing...";
  chatContainer.appendChild(typingMsg);
  chatContainer.scrollTop = chatContainer.scrollHeight;

  const res = await fetch("/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text })
  });
  const data = await res.json();

  chatContainer.removeChild(typingMsg);
  appendMessage("bot", data.reply);
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", (e) => { if (e.key === "Enter") sendMessage(); });

toggleBtn.addEventListener("click", () => {
  sidebar.classList.toggle("hidden");
  container.classList.toggle("expanded");
});

resetBtn.addEventListener("click", async () => {
  await fetch("/reset", { method: "POST" });
  chatContainer.innerHTML = '<div class="bot">🤖 Chat reset. Ask me anything about Iron Lady Academy!</div>';
  historyDiv.innerHTML = "";
  userInput.value = "";
});
