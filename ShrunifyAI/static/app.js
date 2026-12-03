const chatForm = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("chatMessages");

function addMessage(text, sender) {
  const row = document.createElement("div");
  row.className = `message ${sender}`;
  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = sender === "bot" ? "S" : "Y";
  const wrap = document.createElement("div");
  wrap.className = "bubble-wrap";
  const label = document.createElement("span");
  label.className = "sender";
  label.textContent = sender === "bot" ? "SHRUNIFY ASSISTANT" : "YOU";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  const time = document.createElement("time");
  time.textContent = "Just now";
  wrap.append(label, bubble, time);
  row.append(avatar, wrap);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
}

async function askQuestion(question) {
  if (!question.trim()) return;
  addMessage(question, "user");
  input.value = "";
  const waiting = document.createElement("div");
  waiting.className = "typing";
  waiting.textContent = "Shrunify is checking the campus knowledge base…";
  messages.appendChild(waiting);
  messages.scrollTop = messages.scrollHeight;
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: question})
    });
    const data = await response.json();
    waiting.remove();
    if (!response.ok) throw new Error(data.error || "Unable to send your question.");
    addMessage(data.reply, "bot");
  } catch (error) {
    waiting.remove();
    addMessage(error.message || "Something went wrong. Please try again.", "bot");
  }
}

if (chatForm) {
  chatForm.addEventListener("submit", event => {
    event.preventDefault();
    const question = input.value.trim();
    if (question) askQuestion(question);
  });
  document.querySelectorAll("[data-question]").forEach(button => {
    button.addEventListener("click", event => {
      event.preventDefault();
      askQuestion(button.dataset.question);
    });
  });
}
