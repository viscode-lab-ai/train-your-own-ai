import json
import streamlit as st
from bill import line
from check import read
from shop import ask

st.title("Shop orders")
text = st.text_input("Customer message")
if st.button("Read the order") and text:
    rows = read(ask(text)) or []
    st.session_state.rows = [
        dict(item=r[0], quantity=r[1],
             unit=r[2]) for r in rows]

rows = st.session_state.get("rows")
if rows == []:
    st.info("This is not an order.")
if rows:
    rows = st.data_editor(rows)
    total, good = 0, True
    for r in rows:
        price, problem = line(**r)
        total += price
        if problem:
            st.warning(
                f"{r['item']}: {problem}")
            good = False
    st.subheader(f"Total: {total:.0f} rupees")
    ok = st.button("Yes, save this order",
                   disabled=not good)
    if ok:
        with open("orders.jsonl", "a") as f:
            f.write(json.dumps(rows) + "\n")
        st.session_state.rows = None
        st.success("Saved.")
