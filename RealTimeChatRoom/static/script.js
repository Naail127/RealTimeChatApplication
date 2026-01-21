var socket = io();

socket.on('connect', function() {
    socket.emit('join', {username: username, room: room});
});

socket.on('message', function(data) {
    const msgDiv = document.getElementById('messages');
    const p = document.createElement('p');

    if (data.user === 'System') {
        p.classList.add('system-msg');
        p.innerHTML = data.msg;
    } else {
        // Check if message is mine or others
        p.classList.add(data.user === username ? 'my-msg' : 'other-msg');
        p.innerHTML = `<strong>${data.user}:</strong> ${data.msg}`;
    }

    msgDiv.appendChild(p);
    msgDiv.scrollTop = msgDiv.scrollHeight; // Auto-scroll to bottom
});

function sendMessage() {
    const input = document.getElementById('message-input');
    if (input.value) {
        socket.emit('message', {msg: input.value});
        input.value = '';
    }
}

document.getElementById("message-input").addEventListener("keypress", function(event) {
    if (event.key === "Enter") sendMessage();
});

document.getElementById('leave-btn').addEventListener('click', function() {
    socket.emit('leave', {username: username, room: room});
});