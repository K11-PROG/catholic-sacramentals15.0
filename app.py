import streamlit as st
import json
from pathlib import Path

# Load sacramentals data
DATA_PATH = Path(__file__).parent / "data" / "sacramentals.json"

def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    st.title("Catholic Sacramentals")

    # Access query params with new syntax
    params = st.query_params
    selected_category = params.get("category", ["All"])[0]

    sacramentals = load_data()

    categories = ["All"] + sorted({item["category"] for item in sacramentals})

    # Sidebar filter
    choice = st.sidebar.selectbox("Filter by category", categories, index=categories.index(selected_category) if selected_category in categories else 0)

    if choice == "All":
        filtered = sacramentals
    else:
        filtered = [s for s in sacramentals if s["category"] == choice]

    st.write(f"Showing {len(filtered)} sacramentals")

    for item in filtered:
        st.subheader(item["name"])
        st.write(item["description"])

if __name__ == "__main__":
    main()
