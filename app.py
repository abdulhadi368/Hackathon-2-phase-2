import streamlit as st
from storage import add_item, get_items, update_item, delete_item, search_item

st.title("Phase-2: In-Memory Python Console App")

menu = ["Add Item", "View Items", "Update Item", "Delete Item", "Search Item"]
choice = st.selectbox("Choose Action", menu)

if choice == "Add Item":
    name = st.text_input("Enter item name")
    if st.button("Add"):
        add_item(name)
        st.success("Item added ✅")

elif choice == "View Items":
    items = get_items()
    if items:
        for item in items:
            st.write(f"{item['id']}. {item['name']}")
    else:
        st.info("No items found")

elif choice == "Update Item":
    try:
        item_id = st.number_input("Enter ID to update", min_value=1, step=1)
        new_name = st.text_input("Enter new name")
        if st.button("Update"):
            if update_item(item_id, new_name):
                st.success("Item updated ✅")
            else:
                st.error("ID not found ❌")
    except:
        st.error("Invalid input")

elif choice == "Delete Item":
    try:
        item_id = st.number_input("Enter ID to delete", min_value=1, step=1)
        if st.button("Delete"):
            delete_item(item_id)
            st.success("Item deleted ✅")
    except:
        st.error("Invalid input")

elif choice == "Search Item":
    name = st.text_input("Enter name to search")
    if st.button("Search"):
        results = search_item(name)
        if results:
            for item in results:
                st.write(f"{item['id']}. {item['name']}")
        else:
            st.info("No items found")
