document.addEventListener('DOMContentLoaded', () => {
    // Converter Logic
    const convertBtn = document.getElementById('convert-btn');
    const resultDisplay = document.getElementById('conversion-result');
    const sourceTimeInput = document.getElementById('source-time');
    
    // Set default time to now
    const now = new Date();
    now.setMinutes(now.getMinutes() - now.getTimezoneOffset());
    sourceTimeInput.value = now.toISOString().slice(0, 16);

    convertBtn.addEventListener('click', async () => {
        const sourceTime = sourceTimeInput.value;
        const sourceZone = document.getElementById('source-zone').value;
        const targetZone = document.getElementById('target-zone').value;

        resultDisplay.textContent = 'Converting...';

        try {
            const response = await fetch('/api/convert', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    time: sourceTime,
                    source_zone: sourceZone,
                    target_zone: targetZone
                }),
            });

            const data = await response.json();

            if (data.success) {
                resultDisplay.textContent = data.result;
            } else {
                resultDisplay.textContent = 'Error: ' + data.error;
            }
        } catch (error) {
            resultDisplay.textContent = 'Network Error';
            console.error('Error:', error);
        }
    });

    // Chat Logic
    const chatHistory = document.getElementById('chat-history');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');

    function addMessage(text, isUser) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message');
        messageDiv.classList.add(isUser ? 'user-message' : 'bot-message');
        messageDiv.textContent = text;
        chatHistory.appendChild(messageDiv);
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    async function handleChat() {
        const message = userInput.value.trim();
        if (!message) return;

        addMessage(message, true);
        userInput.value = '';

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message }),
            });

            const data = await response.json();
            addMessage(data.response, false);
        } catch (error) {
            addMessage('Sorry, I encountered an error.', false);
            console.error('Error:', error);
        }
    }

    sendBtn.addEventListener('click', handleChat);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleChat();
    });
});
