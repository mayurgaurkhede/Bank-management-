
import html
import json
import random
import string
from pathlib import Path
 
import streamlit as st
 
 
# ---------------------------------------------------------------
# Banking logic
# ---------------------------------------------------------------
class Bank:
    database = Path(__file__).with_name("data.json")
    max_deposit = 10000
 
    def __init__(self):
        self.data = self._load()
 
    def _load(self):
        if not self.database.exists() or self.database.stat().st_size == 0:
            return []
        return json.loads(self.database.read_text())
 
    def _save(self):
        self.database.write_text(json.dumps(self.data, indent=2))
 
    def _generate_account(self):
        while True:
            chars = (random.choices(string.digits, k=3)
                     + random.choices(string.ascii_letters, k=2)
                     + random.choices("!@#$%^&*()_", k=1))
            random.shuffle(chars)
            number = "".join(chars)
            if not any(u["accountNo"] == number for u in self.data):
                return number
 
    @staticmethod
    def _is_digits(text, length):
        return len(text) == length and all(c in string.digits for c in text)
 
    def _validate(self, name, age, phone, email, pin):
        if not name.strip():
            return "Please enter your name."
        if age < 18:
            return "You must be at least 18 years old."
        if not self._is_digits(phone, 10):
            return "Contact number must be exactly 10 digits."
        if "@" not in email or "." not in email.split("@")[-1]:
            return "Please enter a valid email address."
        if not self._is_digits(pin, 4):
            return "PIN must be exactly 4 digits."
        return None
 
    def find(self, account_no):
        return next((u for u in self.data if u["accountNo"] == account_no), None)
 
    def login(self, account_no, pin):
        user = self.find(account_no)
        if user and self._is_digits(pin, 4) and user["pin"] == int(pin):
            return user
        return None
 
    def create_account(self, name, age, phone, email, pin):
        error = self._validate(name, age, phone, email, pin)
        if error:
            return False, error
        number = self._generate_account()
        self.data.append({
            "name": name.strip(), "age": age, "Phone": int(phone),
            "email": email.strip(), "pin": int(pin),
            "accountNo": number, "balance": 0,
        })
        self._save()
        return True, number
 
    def deposit(self, account_no, amount):
        if amount <= 0 or amount > self.max_deposit:
            return False, f"Enter an amount from ₹1 to ₹{self.max_deposit:,}."
        self.find(account_no)["balance"] += amount
        self._save()
        return True, f"₹{amount:,} deposited successfully."
 
    def withdraw(self, account_no, amount):
        user = self.find(account_no)
        if amount <= 0:
            return False, "Enter an amount greater than zero."
        if amount > user["balance"]:
            return False, "Insufficient funds."
        user["balance"] -= amount
        self._save()
        return True, f"₹{amount:,} withdrawn successfully."
 
    def update(self, account_no, name, age, phone, email, new_pin):
        user = self.find(account_no)
        pin = new_pin or f"{user['pin']:04d}"
        error = self._validate(name, age, phone, email, pin)
        if error:
            return False, error
        user.update({"name": name.strip(), "age": age, "Phone": int(phone),
                     "email": email.strip(), "pin": int(pin)})
        self._save()
        return True, "Details updated successfully."
 
    def delete(self, account_no):
        self.data.remove(self.find(account_no))
        self._save()
 
 
# ---------------------------------------------------------------
# Page setup and styling
# ---------------------------------------------------------------
st.set_page_config(page_title="NovaBank", page_icon="🏦", layout="centered")
 
st.markdown("""
<style>
.hero, .card {
    border-radius: 20px; color: #fff; margin-bottom: 1.2rem;
    box-shadow: 0 10px 30px rgba(49, 46, 129, .28);
}
.hero {
    padding: 2rem; text-align: center;
    background: linear-gradient(135deg, #312e81, #6d28d9, #db2777);
}
.hero h1 { color: #fff; margin: 0; padding: 0; }
.hero p { margin: .4rem 0 0; opacity: .9; }
.card {
    padding: 1.6rem 1.8rem;
    background: linear-gradient(135deg, #0f172a, #1e3a8a, #0e7490);
}
.card .label { font-size: .85rem; opacity: .75; }
.card .balance { font-size: 2.5rem; font-weight: 700; margin: .2rem 0 1rem; }
.card .row { display: flex; justify-content: space-between; flex-wrap: wrap; gap: .5rem; }
.card .mono { font-family: monospace; font-size: 1.1rem; letter-spacing: 2px; }
.stButton button, .stFormSubmitButton button {
    border-radius: 12px; font-weight: 600;
}
</style>
<div class="hero">
    <h1>🏦 NovaBank</h1>
    <p>Simple, friendly banking</p>
</div>
""", unsafe_allow_html=True)
 
bank = Bank()
st.session_state.setdefault("account", None)
 
 
def finish(message):
    """Save a success message, then refresh so the balance is up to date."""
    st.session_state.flash = message
    st.rerun()
 
 
if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"), icon="✅")
 
user = bank.find(st.session_state.account) if st.session_state.account else None
 
# ---------------------------------------------------------------
# Logged out: login and create account
# ---------------------------------------------------------------
if user is None:
    login_tab, create_tab = st.tabs(["🔐 Login", "✨ Create account"])
 
    with login_tab:
        with st.form("login"):
            account_no = st.text_input("Account number")
            pin = st.text_input("PIN", type="password", max_chars=4)
            if st.form_submit_button("Login", type="primary", use_container_width=True):
                found = bank.login(account_no.strip(), pin)
                if found:
                    st.session_state.account = found["accountNo"]
                    st.rerun()
                else:
                    st.error("Wrong account number or PIN.")
 
    with create_tab:
        if "new_account" in st.session_state:
            st.success("Account created! Save your account number, you need it to login.")
            st.code(st.session_state.new_account, language=None)
        with st.form("create"):
            name = st.text_input("Full name")
            left, right = st.columns(2)
            age = left.number_input("Age", min_value=1, max_value=120, value=18, step=1)
            phone = right.text_input("Contact number", max_chars=10)
            email = st.text_input("Email")
            new_pin = st.text_input("Choose a 4-digit PIN", type="password", max_chars=4)
            if st.form_submit_button("Create account", type="primary", use_container_width=True):
                ok, result = bank.create_account(name, int(age), phone, email, new_pin)
                if ok:
                    st.session_state.new_account = result
                    st.balloons()
                    st.success("Account created! Save your account number, you need it to login.")
                    st.code(result, language=None)
                else:
                    st.error(result)
 
# ---------------------------------------------------------------
# Logged in: dashboard
# ---------------------------------------------------------------
else:
    st.session_state.pop("new_account", None)
    account_no = user["accountNo"]
 
    st.markdown(f"""
<div class="card">
    <div class="label">Available balance</div>
    <div class="balance">₹{user['balance']:,}</div>
    <div class="row">
        <span>{html.escape(user['name'])}</span>
        <span class="mono">{html.escape(account_no)}</span>
    </div>
</div>
""", unsafe_allow_html=True)
 
    with st.sidebar:
        st.header("👤 My account")
        st.text(user["name"])
        if st.button("Logout", use_container_width=True):
            st.session_state.account = None
            st.rerun()
 
    deposit_tab, withdraw_tab, details_tab, update_tab, delete_tab = st.tabs(
        ["💰 Deposit", "💸 Withdraw", "📄 Details", "✏️ Update", "🗑️ Delete"])
 
    with deposit_tab:
        with st.form("deposit", clear_on_submit=True):
            amount = st.number_input("Amount (₹)", min_value=0, step=500,
                                     help="Maximum ₹10,000 at a time")
            if st.form_submit_button("Deposit", type="primary", use_container_width=True):
                ok, message = bank.deposit(account_no, int(amount))
                if ok:
                    finish(message)
                st.error(message)
 
    with withdraw_tab:
        with st.form("withdraw", clear_on_submit=True):
            amount = st.number_input("Amount (₹)", min_value=0, step=500)
            if st.form_submit_button("Withdraw", type="primary", use_container_width=True):
                ok, message = bank.withdraw(account_no, int(amount))
                if ok:
                    finish(message)
                st.error(message)
 
    with details_tab:
        left, right = st.columns(2)
        fields = [("Name", user["name"]), ("Age", user["age"]),
                  ("Contact", user["Phone"]), ("Email", user["email"]),
                  ("Account number", account_no), ("Balance", f"₹{user['balance']:,}")]
        for index, (label, value) in enumerate(fields):
            box = (left if index % 2 == 0 else right).container(border=True)
            box.caption(label)
            box.text(value)
 
    with update_tab:
        st.info("Account number and balance cannot be changed.")
        with st.form(f"update_{account_no}"):
            name = st.text_input("Name", value=user["name"])
            age = st.number_input("Age", min_value=1, max_value=120,
                                  value=min(max(int(user["age"]), 1), 120), step=1)
            phone = st.text_input("Contact number", value=str(user["Phone"]), max_chars=10)
            email = st.text_input("Email", value=user["email"])
            new_pin = st.text_input("New PIN (leave empty to keep current)",
                                    type="password", max_chars=4)
            if st.form_submit_button("Save changes", type="primary", use_container_width=True):
                ok, message = bank.update(account_no, name, int(age), phone, email, new_pin)
                if ok:
                    finish(message)
                st.error(message)
 
    with delete_tab:
        st.warning("This permanently deletes your account. It cannot be undone.")
        with st.form("delete", clear_on_submit=True):
            pin = st.text_input("Enter your PIN to confirm", type="password", max_chars=4)
            sure = st.checkbox("Yes, I want to delete my account")
            if st.form_submit_button("Delete account", use_container_width=True):
                if not sure:
                    st.error("Please tick the confirmation box.")
                elif not bank.login(account_no, pin):
                    st.error("Wrong PIN.")
                else:
                    bank.delete(account_no)
                    st.session_state.account = None
                    finish("Account deleted successfully.")