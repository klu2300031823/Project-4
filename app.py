import streamlit as st

st.set_page_config(page_title="AI Call Center Assistant", layout="wide")

st.title("📞 AI Call Center Supervisor Assistant")

# --------------------
# FUNCTIONS
# --------------------

def detect_department(text):
    t = text.lower()

    if any(x in t for x in ["admission", "college", "course", "scholarship"]):
        return "University Admissions"

    if any(x in t for x in ["loan", "emi", "credit", "salary"]):
        return "Loan Services"

    if any(x in t for x in ["survey", "feedback", "rating"]):
        return "Survey & Feedback"

    if any(x in t for x in ["election", "vote", "party", "poll"]):
        return "Election Information"

    if any(x in t for x in ["fever", "cough", "health", "doctor"]):
        return "Healthcare Support"

    return "General"

def get_sentiment(text):
    t = text.lower()

    if any(x in t for x in ["urgent", "problem", "delay", "issue", "worried"]):
        return "Negative"

    if any(x in t for x in ["thank", "good", "great", "happy"]):
        return "Positive"

    return "Neutral"

def get_priority(text):
    t = text.lower()

    if any(x in t for x in ["urgent", "deadline", "emergency", "critical"]):
        return "High"

    if any(x in t for x in ["delay", "issue", "problem"]):
        return "Medium"

    return "Low"

def get_prediction(dept, text):
    if dept == "Loan Services":
        return "Moderate to High approval probability."

    if dept == "University Admissions":
        return "Good admission chances if eligibility requirements are met."

    if dept == "Election Information":
        return "Leading party may have an advantage but outcome is uncertain."

    if dept == "Healthcare Support":
        return "Symptoms may require medical evaluation."

    if dept == "Survey & Feedback":
        return "Survey suggests overall trend based on responses."

    return "Insufficient data."

def get_next_action(dept):
    actions = {
        "University Admissions":
        "Verify eligibility and submit required documents.",

        "Loan Services":
        "Review documents and continue application processing.",

        "Survey & Feedback":
        "Analyze feedback and identify improvements.",

        "Election Information":
        "Monitor updated polling information.",

        "Healthcare Support":
        "Consult a healthcare professional."
    }

    return actions.get(dept, "Review customer request.")

def analyze(text):
    dept = detect_department(text)

    report = f"""
### Executive Summary
Customer contacted support regarding {dept}.

### Department
{dept}

### Customer Intent
Seeking assistance and information.

### Sentiment
{get_sentiment(text)}

### Priority
{get_priority(text)}

### Resolution Status
Partially Resolved

### Risk Assessment
Low to Medium

### Predicted Outcome
{get_prediction(dept, text)}

### Next Best Actions
{get_next_action(dept)}

### Supervisor Recommendation
Follow up with customer if issue remains unresolved.

### Agent Performance
85/100
"""

    return report

# --------------------
# MODE
# --------------------

mode = st.sidebar.radio(
    "Select Mode",
    ["Transcript Analysis", "Live Interaction"]
)

# --------------------
# TRANSCRIPT
# --------------------

if mode == "Transcript Analysis":

    transcript = st.text_area(
        "Paste Transcript",
        height=300
    )

    if st.button("Analyze"):

        if transcript.strip():
            st.markdown(analyze(transcript))
        else:
            st.warning("Enter transcript.")

# --------------------
# LIVE INTERACTION
# --------------------

else:

    domain = st.selectbox(
        "Select Department",
        [
            "University Admissions",
            "Loan Services",
            "Survey & Feedback",
            "Election Information",
            "Healthcare Support"
        ]
    )

    if "chat" not in st.session_state:
        st.session_state.chat = ""

    msg = st.text_input("Customer Message")

    if st.button("Send"):

        if msg:

            st.session_state.chat += f"\nCustomer: {msg}"

            if domain == "University Admissions":
                reply = "Please provide your marks and desired course."

            elif domain == "Loan Services":
                reply = "Please provide salary, loan amount and credit score."

            elif domain == "Survey & Feedback":
                reply = "Please share survey results or feedback."

            elif domain == "Election Information":
                reply = "Please provide polling or election data."

            else:
                reply = "Please describe your symptoms in detail."

            st.session_state.chat += f"\nAgent: {reply}"

    st.text_area(
        "Conversation",
        value=st.session_state.chat,
        height=250
    )

    if st.button("Generate Supervisor Report"):

        if st.session_state.chat.strip():
            st.markdown(analyze(st.session_state.chat))
        else:
            st.warning("No conversation available.")

    if st.button("Start New Call"):
        st.session_state.chat = ""
        st.rerun()
