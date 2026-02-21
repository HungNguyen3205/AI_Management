const messagesDiv = document.getElementById("chat-messages");

function addMessage(text, sender) {
  if (!text) return; // chống undefined
  const msg = document.createElement("div");
  msg.className = `message ${sender}`;
  msg.innerText = text;
  messagesDiv.appendChild(msg);
  messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function addMenuItem(item) {
  const msg = document.createElement("div");
  msg.className = "message ai menu-item";
  msg.innerHTML = `
    🍽️ <b>${item.name}</b> – ${item.price.toLocaleString()}đ
    <button onclick="addToCart('${item.id}', '${item.name}')">Chọn</button>
  `;
  messagesDiv.appendChild(msg);
  messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function addToCart(itemId, itemName) {
  addMessage(`✅ Đã chọn món: ${itemName}`, "ai");
  // sau này gọi API /cart/add tại đây
}

async function sendMessage() {
  const input = document.getElementById("chat-input");
  const text = input.value.trim();
  if (!text) return;

  addMessage(text, "user");
  input.value = "";

  try {
    const res = await fetch("/chat/food", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text })
    });

    const data = await res.json();

    // ✅ LUÔN HIỂN THỊ LỜI NÓI TRƯỚC
    if (data.reply) {
      addMessage(data.reply, "ai");
    }

    // ✅ SAU ĐÓ MỚI HIỂN THỊ DANH SÁCH MÓN
    if (Array.isArray(data.items)) {
      data.items.forEach(item => addMenuItem(item));
    }

    // fallback cuối
    if (!data.reply && !data.items) {
      addMessage("Dạ, Bếp Việt chưa hiểu yêu cầu của quý khách ạ.", "ai");
    }

  } catch (e) {
    addMessage("❌ Lỗi kết nối hệ thống", "ai");
  }
}

const inputBox = document.getElementById("chat-input");
inputBox.addEventListener("keydown", function (e) {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});
