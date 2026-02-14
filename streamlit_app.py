import streamlit as st
from intents import detect_intent
from chains import generate_response

QUESTION_BANK = {
    "DAMP_ISSUE": [
        "Is the affected wall external or internal?",
        "Does the dampness appear only after rains?"
    ],
    "CRACK_ISSUE": [
        "How wide is the crack?",
        "Is water entering through it?"
    ],
    "LEAKAGE": [
        "Do you see active dripping or seepage?",
        "Is this near a bathroom or roof area?"
    ],
    "GENERAL": [
        "Could you share more details about the issue?"
    ]
}

st.title("💬 Lead Response Assistant (LangChain)")

query = st.text_area("Customer Enquiry")

if st.button("Generate Reply"):
    intent = detect_intent(query)
    questions = "\n".join(f"- {q}" for q in QUESTION_BANK[intent])

    with st.spinner("Generating..."):
        response = generate_response(questions)
        st.text_area("AI Draft Reply", response, height=250)
