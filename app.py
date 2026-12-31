from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import pandas as pd
import os
import json
from ml_model import ChatbotML

# Initialize app
app = Flask(__name__, static_url_path='', static_folder='static')
CORS(app)
app.secret_key = os.environ.get('2e42468693fe48c1247183e08bba5e548b1b9afb8fe384f163388668f2ca7c59')

# Create folders if missing
os.makedirs('data', exist_ok=True)
os.makedirs('static', exist_ok=True)
os.makedirs('templates', exist_ok=True)

# Load chatbot ML model
chatbot = ChatbotML()

# Chat history file
CHAT_HISTORY_FILE = 'data/chat_history.json'

# Load static knowledge base
knowledge_base = {
    "thank you": "You are welcome!",
    "good morning": "Good morning! How can I assist you today?",
    "hello": "Hello! How can I help you with your travel plans?",
    "HI":"HI"
}

# Load dataset
try:
    data = pd.read_csv('data/dataset.csv')
    dataset_loaded = True
except Exception as e:
    print(f"Error loading dataset: {str(e)}")
    data = pd.DataFrame(columns=['question', 'answer'])
    dataset_loaded = False

# Helper functions
def save_chats_to_file():
    try:
        chats = {
            'saved_chats': session.get('saved_chats', []),
            'current_chat': session.get('chat_history', [])
        }
        with open(CHAT_HISTORY_FILE, 'w') as f:
            json.dump(chats, f)
    except Exception as e:
        print(f"Error saving chats: {str(e)}")

def load_chats_from_file():
    try:
        if os.path.exists(CHAT_HISTORY_FILE):
            with open(CHAT_HISTORY_FILE, 'r') as f:
                chats = json.load(f)
                session['saved_chats'] = chats.get('saved_chats', [])
                session['chat_history'] = chats.get('current_chat', [])
    except Exception as e:
        print(f"Error loading chats: {str(e)}")
        session['saved_chats'] = []
        session['chat_history'] = []

def generate_chat_name(question):
    max_length = 30
    clean_question = question.strip().capitalize()
    if len(clean_question) > max_length:
        clean_question = clean_question[:max_length].rsplit(' ', 1)[0] + '...'
    return clean_question

def get_response(user_input):
    # 1. Check static knowledge base
    if user_input in knowledge_base:
        return knowledge_base[user_input]
    
    # 2. Check dataset
    if dataset_loaded:
        for _, row in data.iterrows():
            if user_input in row['question'].lower():
                return row['answer']
    
    # 3. Use ML model as fallback
    return chatbot.generate_response(user_input)

def save_chats_to_file():
    try:
        chats = {
            'saved_chats': session.get('saved_chats', []),
            'current_chat': session.get('chat_history', []),
            'memory': session.get('memory', {})  # Save memory too!
        }
        with open(CHAT_HISTORY_FILE, 'w') as f:
            json.dump(chats, f)
    except Exception as e:
        print(f"Error saving chats: {str(e)}")

def load_chats_from_file():
    try:
        if os.path.exists(CHAT_HISTORY_FILE):
            with open(CHAT_HISTORY_FILE, 'r') as f:
                chats = json.load(f)
                session['saved_chats'] = chats.get('saved_chats', [])
                session['chat_history'] = chats.get('current_chat', [])
                session['memory'] = chats.get('memory', {})  # Load memory too!
    except Exception as e:
        print(f"Error loading chats: {str(e)}")
        session['saved_chats'] = []
        session['chat_history'] = []
        session['memory'] = {}


# Routes
@app.route('/')
def index():
    if 'chat_history' not in session:
        session['chat_history'] = []
    if 'saved_chats' not in session:
        session['saved_chats'] = []
    load_chats_from_file()
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    if 'memory' not in session:
        session['memory'] = {}
    
    user_input = request.json.get('message', '').lower()

    # Memory learning
    if "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip()
        session['memory']['name'] = name
        response = f"Nice to meet you, {name}!"
    elif "i am" in user_input:
        info = user_input.split("i am")[-1].strip()
        session['memory']['info'] = info
        response = f"Thanks for telling me that you are {info}."
    elif "what is my name" in user_input:
        name = session['memory'].get('name')
        if name:
            response = f"Your name is {name}!"
        else:
            response = "I don't know your name yet. Tell me by saying 'My name is ...'."
    else:
        response = get_response(user_input)
    
    chat_entry = {"user": user_input, "bot": response}
    if 'chat_history' not in session:
        session['chat_history'] = []
    session['chat_history'].append(chat_entry)
    
    if len(session['chat_history']) == 1:
        session['current_chat_name'] = generate_chat_name(user_input)

    session.modified = True
    save_chats_to_file()
    
    return jsonify({
        "response": response,
        "chatName": session.get('current_chat_name')
    })

@app.route('/get_chat_history', methods=['GET'])
def get_chat_history():
    return jsonify(session.get('chat_history', []))

@app.route('/get_saved_chat/all', methods=['GET'])
def get_all_saved_chats():
    return jsonify(session.get('saved_chats', []))

@app.route('/get_saved_chat/<int:chat_index>', methods=['GET'])
def get_saved_chat(chat_index):
    saved_chats = session.get('saved_chats', [])
    if 0 <= chat_index < len(saved_chats):
        return jsonify(saved_chats[chat_index])
    return jsonify({"error": "Chat not found"}), 404

@app.route('/rename_chat', methods=['POST'])
def rename_chat():
    data = request.json
    chat_index = data.get('index')
    new_name = data.get('name')
    
    saved_chats = session.get('saved_chats', [])
    if 0 <= chat_index < len(saved_chats):
        if isinstance(saved_chats[chat_index], dict):
            if 'metadata' not in saved_chats[chat_index]:
                saved_chats[chat_index]['metadata'] = {}
            saved_chats[chat_index]['metadata']['name'] = new_name
        else:
            saved_chats[chat_index] = {
                'messages': saved_chats[chat_index],
                'metadata': {'name': new_name}
            }
        session.modified = True
        save_chats_to_file()
        return jsonify({"message": "Chat renamed successfully"})
    return jsonify({"error": "Chat not found"}), 404

@app.route('/delete_chat', methods=['POST'])
def delete_chat():
    data = request.json
    chat_index = data.get('index')
    
    saved_chats = session.get('saved_chats', [])
    if 0 <= chat_index < len(saved_chats):
        saved_chats.pop(chat_index)
        session.modified = True
        save_chats_to_file()
        return jsonify({"message": "Chat deleted successfully"})
    return jsonify({"error": "Chat not found"}), 404

@app.route('/new_chat', methods=['POST'])
def new_chat():
    current_chat = session.get('chat_history', [])
    if current_chat:
        if 'saved_chats' not in session:
            session['saved_chats'] = []
        chat_data = {
            'messages': current_chat,
            'metadata': {
                'name': session.get('current_chat_name', f'Chat {len(session["saved_chats"]) + 1}'),
                'timestamp': pd.Timestamp.now().isoformat()
            }
        }
        session['saved_chats'].append(chat_data)
    
    session['chat_history'] = []
    session['current_chat_name'] = None
    session.modified = True
    save_chats_to_file()
    return jsonify({"message": "New chat started"})

@app.route('/welcome', methods=['GET'])
def welcome():
    return jsonify({"message": ""})

if __name__ == '__main__':
    app.run(debug=True)
