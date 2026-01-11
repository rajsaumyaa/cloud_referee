import streamlit as st

st.set_page_config(
    page_title="Cloud Referee",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ Cloud Referee")
st.subheader("EC2 vs Lambda – Decision Support Tool")

st.write(
    "This tool helps users choose between **AWS EC2** and **AWS Lambda** "
    "by comparing options and explaining trade-offs instead of giving "
    "a single generic answer."
)

st.header("🔍 Your Requirements")

traffic = st.selectbox(
    "Traffic pattern",
    ["Predictable", "Unpredictable"]
)

workload = st.selectbox(
    "Workload type",
    ["Short-lived tasks", "Long-running processes"]
)

team = st.selectbox(
    "Operations team size",
    ["Small / No DevOps team", "Dedicated DevOps team"]
)

budget = st.selectbox(
    "Cost sensitivity",
    ["High (minimize cost)", "Medium", "Low"]
)

if st.button("Compare Options"):
    ec2_score = 0
    lambda_score = 0

    ec2_reasons = []
    lambda_reasons = []

    if traffic == "Unpredictable":
        lambda_score += 2
        lambda_reasons.append("Automatically scales for unpredictable traffic")
    else:
        ec2_score += 2
        ec2_reasons.append("Stable performance for predictable traffic")

    if workload == "Long-running processes":
        ec2_score += 2
        ec2_reasons.append("Better for long-running workloads")
    else:
        lambda_score += 2
        lambda_reasons.append("Ideal for short-lived event-driven tasks")

    if team == "Small / No DevOps team":
        lambda_score += 2
        lambda_reasons.append("No server management required")
    else:
        ec2_score += 1
        ec2_reasons.append("Greater infrastructure control")

    if budget == "High (minimize cost)":
        lambda_score += 1
        lambda_reasons.append("Pay only for execution time")
    else:
        ec2_score += 1
        ec2_reasons.append("Cost-effective for steady workloads")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🖥️ AWS EC2")
        for r in ec2_reasons:
            st.write(f"- {r}")

    with col2:
        st.subheader("⚡ AWS Lambda")
        for r in lambda_reasons:
            st.write(f"- {r}")

    st.divider()

    if lambda_score > ec2_score:
        st.success("✅ Recommended: AWS Lambda")
        st.write("Lower operational overhead and better scalability for your needs.")
    else:
        st.success("✅ Recommended: AWS EC2")
        st.write("More control and stability for long-running workloads.")
