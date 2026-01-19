# 🖋️ Inkwell - AI Storytelling Studio

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

**Inkwell** is a modern, AI-powered SaaS application designed to empower writers, screenwriters, and content creators. It combines advanced text generation with real-time trend analytics and a smart library system to manage your creative portfolio.

## ✨ Features

### 🏠 Modern SaaS UI
- **Glassmorphism Design**: Sleek dark mode with translucent cards and neon accents.
- **Seamless Navigation**: Custom navigation bar for a fluid single-page application experience.

### ✍️ AI Studio
- **Multi-Model Support**: Generate scripts and stories using Mistral and Llama models.
- **Customizable Output**: Adjust creativity (temperature), length, and style.
- **Instant Export**: Download your creations as PDF or save them to your library.

### 📈 Trend Analysis
- **Live Data Streams**: Fetch real-time writing prompts and trends from Reddit (`r/WritingPrompts`).
- **Visual Analytics**: Interactive charts showing engagement and genre popularity.
- **AI Insights**: Automated analysis of emerging creative themes.

### 📚 Smart Library
- **Portfolio Management**: View, edit, and delete your saved stories.
- **PDF Generation**: standard export format for all your documents.
- **History Tracking**: Never lose a great idea.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- A [Hugging Face](https://huggingface.co/) API Token (free)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/khizer-flow/Inkwell.git
   cd Inkwell
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**
   Create a `.env` file in the root directory and add your API key:
   ```env
   HUGGINGFACE_TOKEN=your_token_here
   ```

4. **Run the Application**
   ```bash
   streamlit run streamlit_app.py
   ```

## 🛠️ Tech Stack
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Styling**: Custom CSS & Bootstrap Icons
- **AI**: Hugging Face Inference API
- **Data**: Reddit API (Trends), SQLite (Library)

## 📄 License
This project is open source and available under the [MIT License](LICENSE).

---
*Built with ❤️ by Khizer*
