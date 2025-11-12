<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AI Chatbot</title>
    <meta name="csrf-token" content="{{ csrf_token() }}">
    <style>
        body { font-family: Arial; padding: 30px; }
        #chatbox { border: 1px solid #ccc; padding: 15px; width: 400px; height: 400px; overflow-y: auto; }
        #user-input { width: 300px; padding: 10px; }
    </style>
</head>
<body>

<h2>Chat with Seif’s Smart Bot 🤖</h2>

<div id="chatbox"></div><br>
<input type="text" id="user-input" placeholder="Type a message...">
<button onclick="sendMessage()">Send</button>

<script>
async function sendMessage() {
    let message = document.getElementById("user-input").value;
    if (!message) return;

    let chatbox = document.getElementById("chatbox");
    chatbox.innerHTML += `<p><b>You:</b> ${message}</p>`;
    document.getElementById("user-input").value = "";

    try {
        let response = await fetch("http://127.0.0.1:5000/chat", {
            method: "POST",
            headers: { 
                "Content-Type": "application/json",
                "X-CSRF-TOKEN": document.querySelector('meta[name="csrf-token"]').content
            },
            body: JSON.stringify({ message: message })
        });

        let data = await response.json();
        chatbox.innerHTML += `<p><b>Bot:</b> ${data.reply}</p>`;
        chatbox.scrollTop = chatbox.scrollHeight;
    } catch (err) {
        chatbox.innerHTML += `<p><b>Bot:</b> Error connecting to chatbot ❌</p>`;
    }
}
</script>

</body>
</html>
