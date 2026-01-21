const chatWindow = document.getElementById('chat-window');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const micBtn = document.getElementById('mic-btn');
const statusText = document.getElementById('status');

let mediaRecorder;
let audioChunks = [];

const scrollToBottom = () => {
    chatWindow.scrollTop = chatWindow.scrollHeight;
};

const addMessage = (text, sender) => {
    const div = document.createElement('div');
    div.classList.add('message', sender);
    
    const avatar = document.createElement('div');
    avatar.classList.add('avatar');
    avatar.innerText = sender === 'bot' ? '🤖' : '👤';
    
    const textDiv = document.createElement('div');
    textDiv.classList.add('text');
    textDiv.textContent = text;
    
    div.appendChild(avatar);
    div.appendChild(textDiv);
    
    chatWindow.appendChild(div);
    scrollToBottom();
};

const playAudio = (url) => {
    if (!url) return;
    const audio = new Audio(url);
    audio.play().catch(e => console.log("Audio play failed, user interaction needed", e));
};

const sendText = async () => {
    const text = userInput.value.trim();
    if (!text) return;
    
    addMessage(text, 'user');
    userInput.value = '';
    
    // UI Loading State
    const loadingId = "loading-" + Date.now();
    const loadingDiv = document.createElement('div');
    loadingDiv.id = loadingId;
    loadingDiv.classList.add('message', 'bot');
    loadingDiv.innerHTML = `<div class="avatar">🤖</div><div class="text">सोच रहा हूँ... (Thinking...)</div>`;
    chatWindow.appendChild(loadingDiv);
    scrollToBottom();

    sendBtn.disabled = true;
    
    try {
        const res = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        const data = await res.json();
        
        // Remove loading
        document.getElementById(loadingId).remove();
        
        addMessage(data.reply, 'bot');
        if (data.audio_url) playAudio(data.audio_url);
    } catch (e) {
        document.getElementById(loadingId).remove();
        addMessage("⚠️ Error communicating with server.", 'bot');
        console.error(e);
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
};

sendBtn.addEventListener('click', sendText);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendText();
});

micBtn.addEventListener('click', async () => {
    if (mediaRecorder && mediaRecorder.state === 'recording') {
        mediaRecorder.stop();
        micBtn.classList.remove('recording');
        statusText.classList.add('hidden');
    } else {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);
            audioChunks = [];
            
            mediaRecorder.ondataavailable = (e) => audioChunks.push(e.data);
            
            mediaRecorder.onstop = async () => {
                const audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
                const formData = new FormData();
                formData.append("file", audioBlob, "recording.wav");
                
                // Temporary message
                addMessage("🎤 [आवाज़ भेज रहा हूँ...]", 'user');
                
                try {
                    const res = await fetch('/voice-chat', {
                        method: 'POST',
                        body: formData
                    });
                    const data = await res.json();
                    
                    // Update user text
                    if (data.user_text) {
                       const msgs = document.querySelectorAll('.message.user .text');
                       const lastUserMsg = msgs[msgs.length - 1];
                       if(lastUserMsg) lastUserMsg.textContent = data.user_text;
                    }
                    
                    addMessage(data.reply, 'bot');
                    if (data.audio_url) playAudio(data.audio_url);
                } catch (e) {
                    addMessage("Voice processing failed.", 'bot');
                    console.error(e);
                }
            };
            
            mediaRecorder.start();
            micBtn.classList.add('recording');
            statusText.classList.remove('hidden');
            
        } catch (err) {
            console.error(err);
            alert("Microphone access denied or error.");
        }
    }
});
