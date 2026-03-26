import streamlit as st
import time
import re

st.set_page_config(
    page_title="LLM Prompt Playground",
    page_icon="🧠",
    layout="wide"
)

# ---- Prompt Templates ----
PROMPT_TEMPLATES = {
    "Zero-shot Classification": {
        "system": "You are a helpful AI assistant.",
        "user": "Classify the following text as positive, negative, or neutral:\n\n'{text}'\n\nClassification:",
        "description": "Classify text sentiment without examples"
    },
    "Few-shot Learning": {
        "system": "You are an expert text classifier.",
        "user": "Examples:\nInput: 'Great product!' -> Positive\nInput: 'Terrible service' -> Negative\nInput: 'It is okay' -> Neutral\n\nClassify: '{text}' ->",
        "description": "Classification with examples provided"
    },
    "Chain-of-Thought": {
        "system": "Think step by step before answering.",
        "user": "Question: {text}\n\nLet me think through this step by step:\n1.",
        "description": "Encourages reasoning before answer"
    },
    "Role-based Prompting": {
        "system": "You are a senior Python developer with 10 years of experience.",
        "user": "As an expert developer, explain: {text}",
        "description": "Assigns expert persona to the model"
    },
    "Summarization": {
        "system": "You are a professional summarizer. Be concise and accurate.",
        "user": "Summarize the following in 3 bullet points:\n\n{text}",
        "description": "Extract key points from text"
    },
    "Code Generation": {
        "system": "You are an expert Python programmer. Write clean, documented code.",
        "user": "Write a Python function that: {text}\n\n```python",
        "description": "Generate code from description"
    },
    "RAG Context Injection": {
        "system": "Answer based ONLY on the provided context.",
        "user": "Context: [Retrieved document chunks go here]\n\nQuestion: {text}\n\nAnswer based on context:",
        "description": "Simulates RAG pattern with context"
    }
}

# ---- Token Counter ----
def count_tokens_approx(text):
    """Rough token estimation: ~4 chars per token"""
    return max(1, len(text) // 4)


def calculate_cost(tokens, model="gpt-3.5"):
    rates = {"gpt-3.5": 0.002, "gpt-4": 0.03, "claude-3": 0.015}
    return tokens * rates.get(model, 0.002) / 1000


# ---- UI ----
st.title("🧠 LLM Prompt Engineering Playground")
st.markdown("**Explore, design, and test prompts | Learn prompt engineering techniques**")

with st.sidebar:
    st.header("📚 Prompt Templates")
    selected_template = st.selectbox(
        "Choose a technique:",
        list(PROMPT_TEMPLATES.keys())
    )
    template = PROMPT_TEMPLATES[selected_template]
    st.info(f"**{selected_template}**: {template['description']}")
    st.markdown("---")
    st.header("⚙️ Settings")
    model_choice = st.selectbox("Cost estimation model", ["gpt-3.5", "gpt-4", "claude-3"])
    show_analysis = st.checkbox("Show prompt analysis", value=True)
    st.markdown("---")
    st.markdown("Built by **Vijay Dokka** | [GitHub](https://github.com/Arawn-D)")

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Prompt Builder")

    user_input = st.text_input(
        "Your input text (replaces {text} in template):",
        value="Artificial Intelligence is transforming healthcare",
        placeholder="Enter your input..."
    )

    system_prompt = st.text_area(
        "System Prompt:",
        value=template["system"],
        height=80
    )

    user_prompt_raw = template["user"]
    user_prompt = user_prompt_raw.replace("{text}", user_input)

    st.text_area(
        "User Prompt (generated):",
        value=user_prompt,
        height=150
    )

    full_prompt = f"System: {system_prompt}\n\nUser: {user_prompt}"

with col2:
    st.subheader("📊 Prompt Analysis")

    if show_analysis:
        total_tokens = count_tokens_approx(full_prompt)
        estimated_cost = calculate_cost(total_tokens, model_choice)

        col_m1, col_m2, col_m3 = st.columns(3)
        col_m1.metric("🔢 Tokens (est.)", total_tokens)
        col_m2.metric("💰 Cost (est.)", f"${estimated_cost:.5f}")
        col_m3.metric("📝 Characters", len(full_prompt))

        st.markdown("---")
        st.markdown("### 🔍 Technique Analysis")
        analysis_map = {
            "Zero-shot Classification": [
                ("✅", "No examples needed"),
                ("✅", "Fast and efficient"),
                ("⚠️", "Less accurate than few-shot"),
                ("💡", "Best for: simple classification tasks")
            ],
            "Few-shot Learning": [
                ("✅", "Examples guide the model"),
                ("✅", "More accurate responses"),
                ("⚠️", "Uses more tokens"),
                ("💡", "Best for: classification, formatting tasks")
            ],
            "Chain-of-Thought": [
                ("✅", "Encourages step-by-step reasoning"),
                ("✅", "Better for complex problems"),
                ("⚠️", "Longer outputs"),
                ("💡", "Best for: math, logic, analysis")
            ],
            "Role-based Prompting": [
                ("✅", "Activates domain expertise"),
                ("✅", "Consistent tone and style"),
                ("⚠️", "May hallucinate expertise"),
                ("💡", "Best for: technical explanations")
            ],
            "Summarization": [
                ("✅", "Structured output format"),
                ("✅", "Concise key points"),
                ("⚠️", "May miss nuance"),
                ("💡", "Best for: document processing")
            ],
            "Code Generation": [
                ("✅", "Structured code output"),
                ("✅", "Encourages documentation"),
                ("⚠️", "Needs review before use"),
                ("💡", "Best for: boilerplate, utilities")
            ],
            "RAG Context Injection": [
                ("✅", "Grounds model in real data"),
                ("✅", "Reduces hallucination"),
                ("⚠️", "Context quality matters"),
                ("💡", "Best for: document Q&A")
            ]
        }
        tips = analysis_map.get(selected_template, [])
        for icon, tip in tips:
            st.markdown(f"{icon} {tip}")

st.markdown("---")
st.subheader("📤 Export Prompt")
col_e1, col_e2 = st.columns([3, 1])
with col_e1:
    st.code(full_prompt, language="text")
with col_e2:
    st.download_button(
        "📥 Download Prompt",
        data=full_prompt,
        file_name=f"prompt_{selected_template.replace(' ', '_').lower()}.txt",
        mime="text/plain",
        use_container_width=True
    )

st.markdown("---")
st.subheader("📦 Prompt Library")
st.markdown("All available techniques in this playground:")
cols = st.columns(3)
for i, (name, info) in enumerate(PROMPT_TEMPLATES.items()):
    cols[i % 3].markdown(f"**{name}**\n\n_{info['description']}_\n")
