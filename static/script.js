
document.addEventListener('DOMContentLoaded', () => {
    const messagesContainer = document.getElementById('messages');
    const userInput = document.getElementById('user-input');
    const sendButton = document.getElementById('send-button');
    const newChatButton = document.querySelector('.new-chat');
    const chatList = document.getElementById('chat-list');
    const countrySelect = document.getElementById('country-select');
    const countryButton = document.getElementById('country-button');

    async function fetchApi(url, options = {}) {
        const response = await fetch(url, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        });

        if (!response.ok) {
            throw new Error(`Request failed: ${response.status}`);
        }

        return response.json();
    }

    function appendMessage(message, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.textContent = sender === 'bot' ? '🤖' : '👤';

        const bubble = document.createElement('div');
        bubble.className = 'message-bubble';
        bubble.textContent = message;

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(bubble);

        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    async function sendMessage(customMessage = null) {
        const message = customMessage || userInput.value.trim();

        if (!message) return;

        appendMessage(message, 'user');
        userInput.value = '';
        userInput.focus();
        sendButton.disabled = true;

        try {
            const data = await fetchApi('/chat', {
                method: 'POST',
                body: JSON.stringify({ message })
            });

            appendMessage(data.response || 'I could not generate a response.', 'bot');

            if (data.chatName) {
                updateCurrentChatName(data.chatName);
            }

        } catch (error) {
            console.error('Error sending message:', error);
            appendMessage(
                'Sorry, I could not connect to the server. Please try again.',
                'bot'
            );
        } finally {
            sendButton.disabled = false;
        }
    }

    function updateCurrentChatName(name) {
        const currentChat = document.querySelector('.chat-entry.current');

        if (currentChat) {
            const chatName = currentChat.querySelector('.chat-name');
            if (chatName) chatName.textContent = name;
        }
    }

    function createChatEntry(chat, index) {
        const entry = document.createElement('div');
        entry.className = 'chat-entry';

        const name = document.createElement('span');
        name.className = 'chat-name';
        name.textContent = chat.metadata?.name || `Chat ${index + 1}`;
        name.title = 'Double-click to rename';
        name.contentEditable = 'false';

        const buttons = document.createElement('div');
        buttons.className = 'chat-buttons';

        const editButton = document.createElement('button');
        editButton.className = 'edit-chat';
        editButton.textContent = '✏️';
        editButton.title = 'Rename chat';

        const deleteButton = document.createElement('button');
        deleteButton.className = 'delete-chat';
        deleteButton.textContent = '🗑';
        deleteButton.title = 'Delete chat';

        editButton.addEventListener('click', (event) => {
            event.stopPropagation();
            name.contentEditable = 'true';
            name.focus();

            const range = document.createRange();
            range.selectNodeContents(name);
            const selection = window.getSelection();
            selection.removeAllRanges();
            selection.addRange(range);
        });

        name.addEventListener('blur', async () => {
            name.contentEditable = 'false';
            const newName = name.textContent.trim();

            if (!newName) {
                name.textContent = chat.metadata?.name || `Chat ${index + 1}`;
                return;
            }

            try {
                await fetchApi('/rename_chat', {
                    method: 'POST',
                    body: JSON.stringify({ index, name: newName })
                });

                await updateChatList();
            } catch (error) {
                console.error('Rename error:', error);
            }
        });

        name.addEventListener('keydown', (event) => {
            if (event.key === 'Enter') {
                event.preventDefault();
                name.blur();
            }

            if (event.key === 'Escape') {
                name.textContent = chat.metadata?.name || `Chat ${index + 1}`;
                name.blur();
            }
        });

        deleteButton.addEventListener('click', async (event) => {
            event.stopPropagation();

            if (!confirm('Are you sure you want to delete this chat?')) {
                return;
            }

            try {
                await fetchApi('/delete_chat', {
                    method: 'POST',
                    body: JSON.stringify({ index })
                });

                await updateChatList();
            } catch (error) {
                console.error('Delete error:', error);
            }
        });

        buttons.appendChild(editButton);
        buttons.appendChild(deleteButton);

        entry.appendChild(name);
        entry.appendChild(buttons);

        entry.addEventListener('click', async () => {
            document.querySelectorAll('.chat-entry').forEach(item => {
                item.classList.remove('current');
            });

            entry.classList.add('current');
            await loadSavedChat(index);
        });

        return entry;
    }

    async function updateChatList() {
        chatList.innerHTML = '';

        try {
            const savedChats = await fetchApi('/get_saved_chat/all');

            savedChats.forEach((chat, index) => {
                chatList.appendChild(createChatEntry(chat, index));
            });
        } catch (error) {
            console.error('Error loading chat list:', error);
        }
    }

    async function loadSavedChat(index) {
        try {
            const chat = await fetchApi(`/get_saved_chat/${index}`);

            messagesContainer.innerHTML = '';

            if (chat.messages && chat.messages.length > 0) {
                chat.messages.forEach(msg => {
                    appendMessage(msg.user, 'user');
                    appendMessage(msg.bot, 'bot');
                });
            }
        } catch (error) {
            console.error('Error loading saved chat:', error);
        }
    }

    async function startNewChat() {
        try {
            await fetchApi('/new_chat', { method: 'POST' });

            messagesContainer.innerHTML = '';
            appendMessage(
                'Welcome to Travel Assistant! How can I help you plan your journey today?',
                'bot'
            );

            await updateChatList();
        } catch (error) {
            console.error('Error starting new chat:', error);
        }
    }

    async function loadInitialChat() {
        try {
            const history = await fetchApi('/get_chat_history');

            messagesContainer.innerHTML = '';

            if (history.length > 0) {
                history.forEach(msg => {
                    appendMessage(msg.user, 'user');
                    appendMessage(msg.bot, 'bot');
                });
            } else {
                appendMessage(
                    'Welcome to Travel Assistant! How can I help you plan your journey today?',
                    'bot'
                );
            }
        } catch (error) {
            console.error('Error loading chat history:', error);
            appendMessage('Welcome to Travel Assistant!', 'bot');
        }
    }

    // Event listeners
    sendButton.addEventListener('click', () => sendMessage());

    userInput.addEventListener('keydown', (event) => {
        if (event.key === 'Enter') {
            sendMessage();
        }
    });

    newChatButton.addEventListener('click', startNewChat);

    countryButton.addEventListener('click', () => {
        const country = countrySelect.value;

        sendMessage(
            `Please provide travel and tourism information about ${country}, including popular attractions and travel advice.`
        );
    });

    // Initial loading
    loadInitialChat();
    updateChatList();
});
