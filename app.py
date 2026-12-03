import json
import random
import string

import streamlit as st

DB_FILE = "data.json"

st.set_page_config(page_title="Bank Management System", page_icon="🏦", layout="centered")


# ---------- Data layer (same data.json format as the original script) ----------
def load_data():
    try:
        with open(DB_FILE, "r") as fs:
            return json.loads(fs.read())
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(data):
    with open(DB_FILE, "w") as fs:
        fs.write(json.dumps(data))


def generate_account_no(existing):
    while True:
        digits = random.choices(string.digits, k=3)
        alpha = random.choices(string.ascii_letters, k=2)
        special = random.choices("!@#$%^&*()", k=2)
        acc = digits + alpha + special
        random.shuffle(acc)
        acc = "".join(acc)
        if all(u["accountNo."] != acc for u in existing):
            return acc


def parse_pin(text):
    """Return int pin if text is exactly 4 digits, else None."""
    text = text.strip()
    if len(text) == 4 and text.isdigit():
        return int(text)
    return None


def find_user(data, account_no, pin_text):
    pin = parse_pin(pin_text)
    if pin is None:
        return None
    for u in data:
        if u["accountNo."] == account_no.strip() and u["pin"] == pin:
            return u
    return None


def login_fields(key):
    c1, c2 = st.columns(2)
    acc = c1.text_input("Account number", key=f"{key}_acc")
    pin = c2.text_input("4-digit PIN", type="password", max_chars=4, key=f"{key}_pin")
    return acc, pin


# ---------- Pages ----------
def page_create():
    st.subheader("Create Account")
    with st.form("create_form", clear_on_submit=False):
        name = st.text_input("Name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, step=1, value=18)
        contact = c2.text_input("Contact number")
        email = st.text_input("Email ID")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create Account", type="primary")

    if submitted:
        data = load_data()
        if not name.strip():
            st.error("Name is required.")
        elif age < 18:
            st.error("You must be at least 18 years old.")
        elif not contact.strip().isdigit():
            st.error("Contact must contain digits only.")
        elif "@" not in email:
            st.error("Enter a valid email address.")
        elif parse_pin(pin) is None:
            st.error("PIN must be exactly 4 digits.")
        else:
            info = {
                "name": name.strip(),
                "age": int(age),
                "contact": int(contact),
                "email": email.strip(),
                "pin": parse_pin(pin),
                "accountNo.": generate_account_no(data),
                "balance": 0,
            }
            data.append(info)
            save_data(data)
            st.success("Bank account created successfully!")
            st.warning("Save your account number — you need it to log in.")
            st.code(info["accountNo."], language=None)
            st.json({k: v for k, v in info.items() if k != "pin"})


def page_deposit():
    st.subheader("Deposit Money")
    with st.form("deposit_form"):
        acc, pin = login_fields("dep")
        amount = st.number_input("Amount to deposit", min_value=0, step=100, value=0)
        submitted = st.form_submit_button("Deposit", type="primary")

    if submitted:
        data = load_data()
        user = find_user(data, acc, pin)
        if user is None:
            st.error("No such user exists (check account number and PIN).")
        elif amount <= 0:
            st.error("Enter an amount greater than 0.")
        elif amount > 10000:
            st.error("Sorry, you can deposit at most 10,000 at a time.")
        else:
            user["balance"] += int(amount)
            save_data(data)
            st.success("Money deposited successfully!")
            st.metric("New balance", user["balance"])


def page_withdraw():
    st.subheader("Withdraw Money")
    with st.form("withdraw_form"):
        acc, pin = login_fields("wd")
        amount = st.number_input("Amount to withdraw", min_value=0, step=100, value=0)
        submitted = st.form_submit_button("Withdraw", type="primary")

    if submitted:
        data = load_data()
        user = find_user(data, acc, pin)
        if user is None:
            st.error("No such user exists (check account number and PIN).")
        elif amount <= 0:
            st.error("Enter an amount greater than 0.")
        elif user["balance"] < amount:
            st.error("Insufficient funds.")
        else:
            user["balance"] -= int(amount)
            save_data(data)
            st.success("Money withdrawn successfully!")
            st.metric("New balance", user["balance"])


def page_details():
    st.subheader("Show Details")
    with st.form("details_form"):
        acc, pin = login_fields("det")
        submitted = st.form_submit_button("Show Details", type="primary")

    if submitted:
        user = find_user(load_data(), acc, pin)
        if user is None:
            st.error("No such user exists (check account number and PIN).")
        else:
            st.metric("Balance", user["balance"])
            c1, c2 = st.columns(2)
            c1.write(f"**Name:** {user['name']}")
            c1.write(f"**Age:** {user['age']}")
            c1.write(f"**Account No.:** `{user['accountNo.']}`")
            c2.write(f"**Email:** {user['email']}")
            c2.write(f"**Contact:** {user['contact']}")


def page_update():
    st.subheader("Update Details")
    st.caption("Account number and balance cannot be changed. Leave a field empty for no change.")
    with st.form("update_form"):
        acc, pin = login_fields("upd")
        st.divider()
        new_name = st.text_input("New name")
        new_pin = st.text_input("New PIN (4 digits)", type="password", max_chars=4)
        new_age = st.text_input("New age")
        new_email = st.text_input("New email")
        new_contact = st.text_input("New contact")
        submitted = st.form_submit_button("Update", type="primary")

    if submitted:
        data = load_data()
        user = find_user(data, acc, pin)
        if user is None:
            st.error("No such user exists (check account number and PIN).")
            return

        updates = {}
        if new_name.strip():
            updates["name"] = new_name.strip()
        if new_email.strip():
            if "@" not in new_email:
                st.error("Enter a valid email address.")
                return
            updates["email"] = new_email.strip()
        if new_pin.strip():
            p = parse_pin(new_pin)
            if p is None:
                st.error("New PIN must be exactly 4 digits.")
                return
            updates["pin"] = p
        if new_age.strip():
            if not new_age.strip().isdigit() or int(new_age) < 18:
                st.error("Age must be a number, 18 or above.")
                return
            updates["age"] = int(new_age)
        if new_contact.strip():
            if not new_contact.strip().isdigit():
                st.error("Contact must contain digits only.")
                return
            updates["contact"] = int(new_contact)

        if not updates:
            st.info("Nothing to update.")
            return

        user.update(updates)
        save_data(data)
        st.success("Details updated successfully!")


def page_delete():
    st.subheader("Delete Account")
    with st.form("delete_form"):
        acc, pin = login_fields("del")
        confirm = st.checkbox("I really want to delete my account")
        submitted = st.form_submit_button("Delete Account", type="primary")

    if submitted:
        data = load_data()
        user = find_user(data, acc, pin)
        if user is None:
            st.error("No such user exists (check account number and PIN).")
        elif not confirm:
            st.info("Deletion cancelled — tick the confirmation box to proceed.")
        else:
            data.remove(user)
            save_data(data)
            st.success("User deleted successfully.")


# ---------- Navigation ----------
PAGES = {
    "🆕 Create Account": page_create,
    "💰 Deposit Money": page_deposit,
    "🏧 Withdraw Money": page_withdraw,
    "📄 Show Details": page_details,
    "✏️ Update Details": page_update,
    "🗑️ Delete Account": page_delete,
}

st.title("🏦 Bank Management System")
choice = st.sidebar.radio("Menu", list(PAGES.keys()))
PAGES[choice]()