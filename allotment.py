import streamlit as st
import pandas as pd

# Load allocation results
allocation_results = pd.read_csv("allocation_results.csv")

st.title("🎓 College Allotment Portal")

st.write("Enter your **Unique Student ID** to check your college allotment:")

# Input field
student_id = st.text_input("Unique Student ID")

if st.button("Check Allotment"):
    if student_id.strip() == "":
        st.warning("⚠️ Please enter a valid Student ID.")
    else:
        # Search by ID
        record = allocation_results[allocation_results["UniqueID"].astype(str) == student_id.strip()]
        
        if not record.empty:
            student_name = record.iloc[0]["Name"]
            college_id = record.iloc[0]["Allocated CollegeID"]
            caste = record.iloc[0]["Caste"]
            pref_number = record.iloc[0]["PrefNumber"]

            st.success(f"✅ Student Name: **{student_name}**")
            st.info(f"🏫 Allocated College ID: **{college_id}**")
            st.write(f"📌 Caste: **{caste}**")
            st.write(f"🔢 Preference Number: **{pref_number}**")
        else:
            st.error("❌ Student ID not found in allocation results.")

