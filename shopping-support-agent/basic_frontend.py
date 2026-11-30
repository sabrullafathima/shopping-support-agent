# import streamlit as st
# from customer_agent import custom_support

# st.set_page_config(page_title="Customer Support", page_icon="🛒")
# st.title("🛒 Customer Support Assistant")
# st.caption("Ask about your order status or request a cancellation.")


# def extract_text(response) -> str:
#     """Turn whatever the agent returns (str or AIMessage, incl. Responses-API
#     content blocks) into plain text for display."""
#     if isinstance(response, str):
#         return response

#     content = getattr(response, "content", response)

#     if isinstance(content, str):
#         return content

#     if isinstance(content, list):
#         parts = []
#         for block in content:
#             if isinstance(block, str):
#                 parts.append(block)
#             elif isinstance(block, dict) and block.get("type") == "text":
#                 parts.append(block.get("text", ""))
#         return "\n".join(p for p in parts if p)

#     return str(content)


# # ---------- Sidebar ----------
# with st.sidebar:
#     st.header("Options")
#     if st.button("🗑️ Clear chat", use_container_width=True):
#         st.session_state.messages = []
#         st.rerun()

# # ---------- Chat history ----------
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# for msg in st.session_state.messages:
#     with st.chat_message(msg["role"]):
#         st.markdown(msg["content"])

# # ---------- Input ----------
# if question := st.chat_input("e.g. Where is order ORD-1002?"):
#     st.session_state.messages.append({"role": "user", "content": question})
#     with st.chat_message("user"):
#         st.markdown(question)

#     with st.chat_message("assistant"):
#         try:
#             with st.spinner("Looking into that for you..."):
#                 response = custom_support(question)
#             answer = extract_text(response)
#         except Exception as e:
#             answer = f"Sorry, something went wrong: {e}"

#         st.markdown(answer)

#     st.session_state.messages.append({"role": "assistant", "content": answer})
