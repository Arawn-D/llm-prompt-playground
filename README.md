# 🧠 LLM Prompt Engineering Playground

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red?style=flat-square&logo=streamlit)
![LLM](https://img.shields.io/badge/LLM-Prompt_Engineering-purple?style=flat-square)
![Templates](https://img.shields.io/badge/Templates-7+-orange?style=flat-square)

An interactive **Prompt Engineering Playground** built with Streamlit. Explore 7 core prompting techniques, analyze token usage, estimate API costs, and export prompts - without needing an API key.

## 🚀 Features

- 📚 **7 Prompt Templates**: Zero-shot, Few-shot, Chain-of-Thought, Role-based, Summarization, Code Gen, RAG
- 🔢 **Token Counter**: Approximate token count estimation
- 💰 **Cost Estimator**: API cost preview for GPT-3.5, GPT-4, Claude-3
- 🔍 **Technique Analysis**: Pros/cons and best-use tips for each technique
- 📤 **Export Prompts**: Download any prompt as a .txt file
- 📄 **Prompt Library**: Browse all techniques in one view

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Language | Python 3.10+ |
| Prompting | Custom templates |
| Cost Estimation | Token math formulas |

## 📚 Prompt Techniques Covered

| Technique | Description |
|-----------|-------------|
| Zero-shot | No examples, direct instruction |
| Few-shot | Examples guide the model |
| Chain-of-Thought | Step-by-step reasoning |
| Role-based | Assigns expert persona |
| Summarization | Structured bullet point output |
| Code Generation | Function generation from description |
| RAG Context Injection | Simulates retrieval-augmented generation |

## 💻 Installation

```bash
git clone https://github.com/Arawn-D/llm-prompt-playground.git
cd llm-prompt-playground
pip install -r requirements.txt
streamlit run app.py
```

## 🏃 Usage

1. Select a prompt technique from the sidebar
2. Enter your input text
3. Customize system and user prompts
4. View token count and cost estimation
5. Read technique analysis (pros/cons/tips)
6. Download your prompt for use with any LLM API

## 💡 Key Concepts Demonstrated

- **Prompt Engineering**: All major prompting paradigms
- **Token Economics**: Understanding LLM API pricing
- **System vs User Prompts**: Dual-prompt architecture
- **RAG Pattern**: Context injection technique
- **Streamlit State Management**: Dynamic UI updates

## 👨‍💻 Author

**Vijay Dokka** - Python Developer | AI/ML Engineer
- GitHub: [@Arawn-D](https://github.com/Arawn-D)
- Email: helloaavijay@gmail.com

---

> Built with ❤️ to help developers master Prompt Engineering
