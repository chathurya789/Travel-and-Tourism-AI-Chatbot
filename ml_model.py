from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import pandas as pd
import os

class ChatbotML:
    def __init__(self, dataset_path='data/dataset.csv'):
        self.dataset_path = dataset_path
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.using_ml = False
        self.history = []

        try:
            self.initialize_models()
            self.load_dataset()
            self.using_ml = True
            print("ML models loaded successfully.")
        except Exception as e:
            print(f"Error initializing ML components: {str(e)}")
            self.initialize_basic_mode()

    def log_conversation(self, user_input, bot_response):
        log_path = 'logs/conversation_history.csv'
        os.makedirs('logs', exist_ok=True)

        log_entry = pd.DataFrame([{'user': user_input, 'bot': bot_response}])

        if os.path.exists(log_path):
            log_entry.to_csv(log_path, mode='a', header=False, index=False)
        else:
            log_entry.to_csv(log_path, index=False)


    def initialize_models(self):
        # Load models
        self.sentence_model = SentenceTransformer('paraphrase-MiniLM-L6-v2', device=str(self.device))
        self.tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-small")
        self.model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-small").to(self.device)

    def load_dataset(self):
        if os.path.exists(self.dataset_path):
            self.df = pd.read_csv(self.dataset_path)
            if not self.df.empty:
                self.questions = self.df['question'].tolist()
                self.answers = self.df['answer'].tolist()
                self.question_embeddings = self.sentence_model.encode(self.questions, convert_to_tensor=True)
            else:
                self.initialize_basic_mode()
        else:
            self.initialize_basic_mode()

    def initialize_basic_mode(self):
        self.df = pd.DataFrame(columns=['question', 'answer'])
        self.questions = []
        self.answers = []
        self.question_embeddings = torch.empty((0, 384))  # 384 dims for MiniLM
        self.using_ml = False
        print("Initialized in basic mode without ML capabilities.")

    def encode_query(self, query):
        return self.sentence_model.encode(query, convert_to_tensor=True)

    def find_best_match(self, query, threshold=0.65):
        if len(self.questions) == 0:
            return None, 0

        query_embedding = self.encode_query(query)

        similarities = cosine_similarity(
            query_embedding.cpu().numpy().reshape(1, -1),
            self.question_embeddings.cpu().numpy()
        )[0]

        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]

        if best_score >= threshold:
            return self.answers[best_idx], best_score
        else:
            return None, best_score

    def generate_dialo_response(self, query):
        # Maintain conversation history for more natural dialogs
        new_user_input_ids = self.tokenizer.encode(query + self.tokenizer.eos_token, return_tensors='pt').to(self.device)

        if self.history:
            bot_input_ids = torch.cat([*self.history, new_user_input_ids], dim=-1)
        else:
            bot_input_ids = new_user_input_ids

        chat_history_ids = self.model.generate(
            bot_input_ids,
            max_length=1000,
            pad_token_id=self.tokenizer.eos_token_id,
            no_repeat_ngram_size=3,
            do_sample=True,
            top_k=100,
            top_p=0.7,
            temperature=0.8
        )

        # Update history
        self.history.append(new_user_input_ids)
        self.history.append(chat_history_ids[:, bot_input_ids.shape[-1]:])

        response = self.tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
        return response

    def generate_response(self, query):
        if not self.using_ml:
            return "Sorry, I'm currently running in basic mode."

        # First try dataset matching
        response, confidence = self.find_best_match(query)

        if response and confidence >= 0.65:
            return response

        # Else, generate dynamically
        return self.generate_dialo_response(query)

    def train_on_conversation(self, user_input, bot_response):
        # Add to memory
        self.questions.append(user_input)
        self.answers.append(bot_response)

        # Update embeddings
        new_embedding = self.encode_query(user_input)
        self.question_embeddings = torch.cat([self.question_embeddings, new_embedding.unsqueeze(0)])

        # Save back to CSV
        self.save_dataset()

    def save_dataset(self):
        if not os.path.exists(os.path.dirname(self.dataset_path)):
            os.makedirs(os.path.dirname(self.dataset_path))

        df = pd.DataFrame({'question': self.questions, 'answer': self.answers})
        df.to_csv(self.dataset_path, index=False)

