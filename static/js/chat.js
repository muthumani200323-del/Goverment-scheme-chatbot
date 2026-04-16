const messagesContainer = document.getElementById('messagesContainer');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');

userInput.addEventListener('input', function () {
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 120) + 'px';
});

function handleKey(e) {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(); }
}

function sendQuick(text) { userInput.value = text; sendMessage(); }

function clearChat() {
    if (!confirm('Clear chat history?')) return;
    const welcome = document.getElementById('welcomeMsg');
    messagesContainer.innerHTML = '';
    messagesContainer.appendChild(welcome);
}

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;
    userInput.value = '';
    userInput.style.height = 'auto';
    sendBtn.disabled = true;
    appendMessage('user', text, getCurrentTime());
    const typingId = showTyping();
    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        });
        if (!res.ok) throw new Error('Server error');
        const data = await res.json();
        removeTyping(typingId);
        renderBotResponse(data);
    } catch (err) {
        removeTyping(typingId);
        appendMessage('bot', '⚠️ Connection error. Please check if the server is running and try again.', getCurrentTime());
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}

function renderBotResponse(data) {
    const msgDiv = document.createElement('div');
    msgDiv.className = 'message bot-message';
    let schemeHTML = '';
    if (data.schemes && data.schemes.length > 0) {
        schemeHTML = `<div class="scheme-results">`;
        data.schemes.forEach(s => {
            schemeHTML += `
            <div class="scheme-result-card" onclick="showSchemeDetail(${s.id})">
                <div class="src-header">
                    <span class="src-name">${s.name}</span>
                    <div class="src-badges">
                        <span class="badge badge-${s.govt_type === 'Central' ? 'central' : 'state'}">${s.govt_type}</span>
                        <span class="badge badge-cat">${s.category}</span>
                    </div>
                </div>
                <p class="src-desc">${(s.description || '').substring(0, 120)}...</p>
                <p class="src-benefit"><i class="fas fa-gift"></i> ${(s.benefits || '').substring(0, 100)}</p>
                <div class="src-footer"><a href="/scheme/${s.id}" onclick="event.stopPropagation()">View Full Details →</a></div>
            </div>`;
        });
        schemeHTML += `</div>`;
    }
    msgDiv.innerHTML = `
        <div class="msg-avatar"><i class="fas fa-robot"></i></div>
        <div class="msg-bubble">
            <p>${data.message || ''}</p>
            ${schemeHTML}
            <span class="msg-time">${getCurrentTime()}</span>
        </div>`;
    messagesContainer.appendChild(msgDiv);
    scrollToBottom();
}

async function showSchemeDetail(id) {
    const modal = document.getElementById('schemeModal');
    const content = document.getElementById('modalContent');
    content.innerHTML = '<div style="text-align:center;padding:40px"><i class="fas fa-spinner fa-spin fa-2x"></i><p>Loading...</p></div>';
    modal.classList.add('open');
    try {
        const res = await fetch(`/scheme/${id}`);
        const html = await res.text();
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');
        const main = doc.querySelector('.detail-main');
        content.innerHTML = main ? main.innerHTML : `<p>Details not available. <a href="/scheme/${id}">Click here to view</a></p>`;
    } catch {
        content.innerHTML = `<p>Error loading. <a href="/scheme/${id}">Click here to view</a></p>`;
    }
}

function closeModal() { document.getElementById('schemeModal').classList.remove('open'); }
document.getElementById('schemeModal').addEventListener('click', function(e) { if(e.target===this) closeModal(); });

function appendMessage(role, text, time) {
    const div = document.createElement('div');
    div.className = `message ${role === 'user' ? 'user-message' : 'bot-message'}`;
    div.innerHTML = `
        <div class="msg-avatar"><i class="fas fa-${role === 'user' ? 'user' : 'robot'}"></i></div>
        <div class="msg-bubble"><p>${text}</p><span class="msg-time">${time}</span></div>`;
    messagesContainer.appendChild(div);
    scrollToBottom();
}

function showTyping() {
    const id = 'typing_' + Date.now();
    const div = document.createElement('div');
    div.id = id;
    div.className = 'message bot-message typing-indicator';
    div.innerHTML = `<div class="msg-avatar"><i class="fas fa-robot"></i></div><div class="msg-bubble"><span class="dot"></span><span class="dot"></span><span class="dot"></span></div>`;
    messagesContainer.appendChild(div);
    scrollToBottom();
    return id;
}

function removeTyping(id) { const el = document.getElementById(id); if(el) el.remove(); }
function scrollToBottom() { messagesContainer.scrollTop = messagesContainer.scrollHeight; }
function getCurrentTime() { return new Date().toLocaleTimeString('en-IN', {hour:'2-digit', minute:'2-digit'}); }

const urlParams = new URLSearchParams(window.location.search);
const q = urlParams.get('q');
if (q) { userInput.value = q; setTimeout(sendMessage, 500); }
