# 🌍 Travel and Tourism AI Chatbot

A modern and intelligent **Travel and Tourism AI Chatbot** developed using Python, Flask, Machine Learning (ML), and Natural Language Processing (NLP).

The chatbot helps users explore travel and tourism information, ask travel-related questions, and receive relevant responses through an AI-powered conversational system.

It combines a custom travel and tourism CSV dataset, semantic question matching, and a pretrained conversational language model to provide informative and interactive responses.

---

## ✨ Features

### 💬 Modern Chat Interface
- Modern and user-friendly chatbot interface.
- Material-inspired user interface design.
- Light and dark themes.
- Responsive design for different screen sizes.
- Interactive conversational experience.

### 📚 Chat History Management
- Sidebar displaying previous conversations.
- Automatic chat history saving.
- Automatic conversation naming.
- Rename existing conversations.
- Permanently delete conversations.
- Load previously saved conversations.
- Start new conversations.

### 🤖 Artificial Intelligence
- Machine Learning-powered chatbot.
- Natural Language Processing (NLP).
- Semantic question matching.
- AI-generated conversational responses.
- Cosine similarity-based answer retrieval.
- Automatic CPU/GPU detection.
- Basic response mode fallback if ML initialization fails.

### ✈️ Travel and Tourism Knowledge
- Travel and tourism-related questions and answers.
- Information retrieved from a custom CSV dataset.
- Travel-related conversational assistance.
- Dataset-based response retrieval.
- Contextual conversational responses.

### 📈 Prediction Feature
- Travel and tourism-related prediction functionality.
- Designed to explore potential tourism trends and future developments.

*Note: Prediction capabilities depend on the implemented prediction logic and the availability of relevant dataset fields.*

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| PyTorch | Deep learning framework |
| Sentence Transformers | Semantic question understanding |
| Hugging Face Transformers | Conversational AI model integration |
| DialoGPT-small | Conversational response generation |
| MiniLM-L6-v2 | Text embedding generation |
| Scikit-learn | Cosine similarity calculations |
| NumPy | Numerical processing |
| Pandas | CSV dataset management |
| HTML5 | Web interface |
| CSS3 | Interface styling and themes |
| JavaScript | Frontend interactions |
| JSON | Chat history storage |

---

## 🧠 AI Models

The chatbot uses two pretrained AI models for semantic question understanding and conversational response generation.

### 1. Sentence Transformer

**Model:** `sentence-transformers/paraphrase-MiniLM-L6-v2`

Used to convert user questions into numerical embeddings and identify semantically similar questions from the travel and tourism dataset.

The chatbot uses semantic similarity to retrieve the most relevant dataset answer.

### 2. DialoGPT

**Model:** `microsoft/DialoGPT-small`

Used to generate conversational responses when a suitable answer cannot be retrieved from the dataset.

This provides an additional response-generation mechanism for general conversation.

---

## 📁 Project Structure

```text
chatbot/
│
├── __pycache__/
│
├── data/
│   ├── chat_history.json
│   └── dataset.csv
│
├── static/
│   ├── script.js
│   └── styles.css
│
├── templates/
│   └── index.html
│
├── app.py
├── ml_model.py
├── README.md
├── requirements.txt
├── run.py
├── run_server.py
├── start.py
├── start_chatbot.bat
├── start_chatbot_debug.bat
└── start_debug.py
```

### File Descriptions

| File / Folder | Description |
|---|---|
| `app.py` | Main Flask application and backend routes. |
| `ml_model.py` | Machine Learning model initialization and chatbot response processing. |
| `run.py` | Application execution script. |
| `run_server.py` | Server startup script. |
| `start.py` | Chatbot startup helper. |
| `start_debug.py` | Debug startup script. |
| `requirements.txt` | Required Python dependencies. |
| `start_chatbot.bat` | Starts the chatbot on Windows. |
| `start_chatbot_debug.bat` | Starts the chatbot in debug mode. |
| `data/dataset.csv` | Travel and tourism question-and-answer dataset. |
| `data/chat_history.json` | Stores chatbot conversation history. |
| `static/script.js` | Frontend chatbot functionality. |
| `static/styles.css` | Chat interface styling and themes. |
| `templates/index.html` | Main chatbot webpage. |

*Note: `__pycache__` and `chat_history.json` may be generated automatically. They do not necessarily need to be included when sharing the project.*

---

## 📊 Dataset

The project includes a custom CSV dataset containing **50 travel and tourism question-and-answer entries**.

**Dataset location:**

```text
data/dataset.csv
```

The dataset is used to retrieve relevant answers through semantic similarity matching.

### Dataset Format

The CSV file contains two main columns:

- `question` – Travel-related questions.
- `answer` – Corresponding answers.

Example:

```csv
question,answer
"What are popular tourist destinations?","Popular destinations include beaches, mountains, and historical cities."
"What is ecotourism?","Ecotourism involves responsible travel to natural environments."
"What is the best time to travel?","The best travel time depends on the destination and weather."
```

### How Dataset Matching Works

1. The user enters a question.
2. The Sentence Transformer converts the question into an embedding.
3. The chatbot compares the embedding with dataset question embeddings.
4. Cosine similarity is used to identify the most relevant question.
5. If a suitable match is found, the corresponding dataset answer is returned.
6. Otherwise, DialoGPT is used as the conversational response-generation fallback, if available.

---

## ⚙️ System Requirements

Before installing the project, ensure that your computer has:

- Windows 10 or Windows 11.
- Python 3.13.
- pip (Python package installer).
- Visual Studio Code or another code editor (optional).
- An active internet connection for downloading dependencies and pretrained AI models.

---

## 🚀 Installation and Setup

Follow these steps to install and run the Travel and Tourism AI Chatbot on a new Windows computer.

### Step 1: Install Python

Download Python from the official website:

https://www.python.org/downloads/

Install Python and make sure to select **Add Python to PATH** during installation.

Verify the installation:

```powershell
python --version
```

Check pip:

```powershell
python -m pip --version
```

### Step 2: Download the Project

Download the project ZIP file and extract it to your preferred location.

Alternatively, clone the project from GitHub:

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```powershell
cd chatbot
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### Step 3: Create a Virtual Environment

Creating a virtual environment is recommended to keep project dependencies separate from other Python projects.

```powershell
python -m venv venv
```

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use Command Prompt instead:

```cmd
venv\Scripts\activate.bat
```

### Step 4: Upgrade pip

Run:

```powershell
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

Install all required libraries from `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

This installs the Python packages required by the chatbot, including Flask, Pandas, Sentence Transformers, PyTorch, and other supporting dependencies.

**Important:** Ensure that `sentence-transformers` and `transformers` are included in `requirements.txt` if they are imported by your machine learning module.

### Step 6: Verify the Installation

Run:

```powershell
python -c "import flask, pandas, torch, transformers; from sentence_transformers import SentenceTransformer; print('All required libraries installed successfully!')"
```

Expected output:

```text
All required libraries installed successfully!
```

### Step 7: Check the Dataset

Make sure the dataset exists in:

```text
data/dataset.csv
```

Verify that the CSV contains the required `question` and `answer` columns.

---

## ▶️ Running the Chatbot

After completing the installation, ensure that the virtual environment is activated and that your terminal is in the project directory.

### Option 1: Run Using Python

Execute:

```powershell
python app.py
```

### Option 2: Run Using the Startup Script

If the project startup script is configured correctly, you can also use:

```powershell
python start.py
```

Alternatively, double-click:

```text
start_chatbot.bat
```

*Note: The available startup scripts may have different configurations. Use the startup method supported by your project.*

### Access the Chatbot

When the Flask server starts successfully, the terminal displays a local address similar to:

```text
* Running on http://127.0.0.1:5000
```

Open your web browser and visit:

**http://127.0.0.1:5000**

The Travel and Tourism AI Chatbot interface will appear.

To stop the application, press:

```text
CTRL + C
```

in the terminal.

---

## 🔧 Troubleshooting

### 1. ModuleNotFoundError

**Example:**

```text
ModuleNotFoundError: No module named 'sentence_transformers'
```

**Solution:**

```powershell
python -m pip install sentence-transformers
```

If other modules are missing, reinstall the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

### 2. Dataset Not Found

**Example:**

```text
FileNotFoundError: data/dataset.csv
```

**Solution:**

- Ensure that the `data` folder exists.
- Check that `dataset.csv` is inside the folder.
- Verify the CSV filename and column names.

### 3. Template Not Found

**Example:**

```text
jinja2.exceptions.TemplateNotFound: index.html
```

**Solution:**

Ensure that the HTML file is located at:

```text
templates/index.html
```

### 4. AI Model Download Error

The pretrained Sentence Transformer and DialoGPT models may need to download their model files during the first execution.

**Solution:**

- Check your internet connection.
- Ensure that Hugging Face model downloads are accessible.
- Run the application again after resolving the download issue.

### 5. Port Already in Use

If port `5000` is already occupied, stop the other application using the port or configure another available port in the Flask application.

### 6. Application Runs in Basic Mode

If the machine learning model cannot initialize, the chatbot may use its basic response mode if fallback functionality is implemented.

Check the terminal output for model-loading errors and verify that all required ML dependencies are installed.

---

## 📝 Important Notes

- Run commands from the project root directory.
- Activate the virtual environment before installing dependencies and running the application.
- Keep `data/dataset.csv` in the correct location.
- An internet connection may be required during the initial AI model download.
- The chatbot may require additional disk space for pretrained model files.
- Do not upload personal chat histories, passwords, secret keys, or other sensitive information to a public repository.
- Do not expose Flask's development server directly to the public internet.
- The project should be tested using its actual startup scripts and dependencies before distribution.

---

## 👨‍💻 Author and Project Information

**Project Name:** Travel and Tourism AI Chatbot

**Programming Language:** Python

**Backend Framework:** Flask

**Machine Learning:** Sentence Transformers and Hugging Face Transformers

**Conversational AI Model:** Microsoft DialoGPT-small

**Purpose:** To provide an intelligent conversational platform for travel and tourism-related information.
