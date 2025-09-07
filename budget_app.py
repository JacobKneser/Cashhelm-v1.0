import streamlit as st
import pandas as pd
import plotly.express as px

# --- INITIALIZE SESSION STATE ---
if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None

# --- STORES DATABASE ---
STORES = [
    {"name": "Walmart", "category": "Grocery"},
    {"name": "Publix", "category": "Grocery"},
    {"name": "Aldi", "category": "Grocery"},
    {"name": "Kroger", "category": "Grocery"},
    {"name": "Safeway", "category": "Grocery"},
    {"name": "Costco", "category": "Grocery"},
    {"name": "Trader Joe's", "category": "Grocery"},
    {"name": "Whole Foods", "category": "Grocery"},
    {"name": "Winn-Dixie", "category": "Grocery"},
    {"name": "Food Lion", "category": "Grocery"},
    {"name": "BP", "category": "Gas"},
    {"name": "Chevron", "category": "Gas"},
    {"name": "Exxon", "category": "Gas"},
    {"name": "Shell", "category": "Gas"},
    {"name": "Circle K", "category": "Gas"},
    {"name": "Marathon", "category": "Gas"},
    {"name": "Speedway", "category": "Gas"},
    {"name": "Sunoco", "category": "Gas"},
    {"name": "7-Eleven", "category": "Gas"},
    {"name": "Chipotle", "category": "Restaurant"},
    {"name": "Chick-fil-A", "category": "Restaurant"},
    {"name": "Domino's", "category": "Restaurant"},
    {"name": "Pizza Hut", "category": "Restaurant"},
    {"name": "Olive Garden", "category": "Restaurant"},
    {"name": "Panera Bread", "category": "Restaurant"},
    {"name": "Taco Bell", "category": "Restaurant"},
    {"name": "Subway", "category": "Restaurant"},
    {"name": "Starbucks", "category": "Restaurant"},
    {"name": "McDonald's", "category": "Restaurant"},
    {"name": "Home Depot", "category": "Retail"},
    {"name": "Lowe's", "category": "Retail"},
    {"name": "Macy's", "category": "Retail"},
    {"name": "TJ Maxx", "category": "Retail"},
    {"name": "Target", "category": "Retail"},
    {"name": "Ross", "category": "Retail"},
    {"name": "Best Buy", "category": "Retail"},
    {"name": "Nordstrom", "category": "Retail"},
    {"name": "Costco.com", "category": "Retail"},
    {"name": "Walmart.com", "category": "Retail"},
    {"name": "Apple.com", "category": "Online"},
    {"name": "Amazon", "category": "Online"},
    {"name": "eBay", "category": "Online"},
    {"name": "Etsy", "category": "Online"},
    {"name": "Adidas.com", "category": "Online"},
    {"name": "Nike.com", "category": "Online"},
    {"name": "Shein", "category": "Online"},
    {"name": "Temu", "category": "Online"},
    {"name": "Costco Pharmacy", "category": "Pharmacy"},
    {"name": "CVS", "category": "Pharmacy"},
    {"name": "Rite Aid", "category": "Pharmacy"},
    {"name": "Walgreens", "category": "Pharmacy"},
    {"name": "Walmart Pharmacy", "category": "Pharmacy"},
    {"name": "Disney+", "category": "Entertainment"},
    {"name": "Netflix", "category": "Entertainment"},
    {"name": "Hulu", "category": "Entertainment"},
    {"name": "Apple Music", "category": "Entertainment"},
    {"name": "Spotify", "category": "Entertainment"},
    {"name": "AMC Theatres", "category": "Entertainment"},
    {"name": "Regal Cinemas", "category": "Entertainment"},
    {"name": "Delta Airlines", "category": "Travel"},
    {"name": "American Airlines", "category": "Travel"},
    {"name": "United Airlines", "category": "Travel"},
    {"name": "Southwest Airlines", "category": "Travel"},
    {"name": "Hilton", "category": "Travel"},
    {"name": "Hyatt", "category": "Travel"},
    {"name": "Marriott", "category": "Travel"},
    {"name": "Lyft", "category": "Travel"},
    {"name": "Uber", "category": "Travel"},
    {"name": "Booking.com", "category": "Travel"},
]

# --- AUTO-BUDGET RULES ---
def generate_default_categories(household_size, drivers, age, income):
    categories = {}

    categories["Groceries"] = {"budget": household_size * 300, "importance": 5}
    categories["Gas"] = {"budget": drivers * 150, "importance": 4}
    categories["Entertainment"] = {"budget": max(100, income * 0.05), "importance": 2}
    categories["Restaurants"] = {"budget": max(150, income * 0.07), "importance": 3}
    categories["Travel"] = {"budget": max(200, income * 0.1), "importance": 2}
    categories["Savings"] = {"budget": income * 0.2, "importance": 5}

    return categories

# --- LOGIN / SIGNUP ---
def login_signup():
    st.sidebar.title("Login / Sign Up")
    option = st.sidebar.radio("Choose", ["Login", "Sign Up"])
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")

    if option == "Login":
        if st.sidebar.button("Login"):
            if username in st.session_state.users and st.session_state.users[username]["password"] == password:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()
            else:
                st.sidebar.error("Invalid username or password.")
    else:
        st.sidebar.write("### Survey")
        household_size = st.sidebar.number_input("Household size (people)", min_value=1, value=1, step=1)
        drivers = st.sidebar.number_input("Number of drivers", min_value=0, value=1, step=1)
        age = st.sidebar.number_input("Age", min_value=0, value=18, step=1)
        income = st.sidebar.number_input("Household annual income ($)", min_value=0, value=50000, step=1000)

        if st.sidebar.button("Sign Up"):
            if username in st.session_state.users:
                st.sidebar.error("Username already exists. Please choose another.")
            else:
                st.session_state.users[username] = {
                    "password": password,
                    "household_size": household_size,
                    "drivers": drivers,
                    "age": age,
                    "income": income,
                    "categories": generate_default_categories(household_size, drivers, age, income),
                    "transactions": [],
                }
                st.sidebar.success("Account created successfully!")
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()

# --- MAIN APP ---
def main_app():
    username = st.session_state.username
    user_data = st.session_state.users[username]

    st.sidebar.write(f"Welcome, **{username}** 👋")
    if st.sidebar.button("Log Out"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.rerun()

    tab1, tab2, tab3, tab4 = st.tabs(
        ["📊 Budget Dashboard", "🛠 Manage Transactions", "⚙️ Manage Categories", "✏️ Edit Your Info"]
    )

    # --- TAB 1: Budget Dashboard ---
    with tab1:
        st.header("📊 Budget Dashboard")

        df = pd.DataFrame([
            {
                "Category": cat,
                "Budget": data["budget"],
                "Spent": sum(t["amount"] for t in user_data["transactions"] if t["category"] == cat),
            }
            for cat, data in user_data["categories"].items()
        ])

        if not df.empty:
            df["Remaining"] = df["Budget"] - df["Spent"]
            st.dataframe(df, hide_index=True)

            fig1 = px.bar(df, x="Category", y=["Spent", "Budget"], barmode="group", title="Spent vs Budget")
            st.plotly_chart(fig1)

            fig2 = px.pie(df, names="Category", values="Budget", title="Budget Allocation")
            st.plotly_chart(fig2)
        else:
            st.info("No categories yet. Please add some in 'Manage Categories'.")

    # --- TAB 2: Manage Transactions ---
    with tab2:
        st.header("🛠 Manage Transactions")
        store_names = [s["name"] for s in STORES]
        store = st.selectbox("Store", store_names)
        amount = st.number_input("Amount", min_value=0.0, format="%.2f")

        if st.button("Add Transaction"):
            category = next((s["category"] for s in STORES if s["name"] == store), "Other")
            user_data["transactions"].append({"store": store, "amount": amount, "category": category})
            st.success(f"Transaction added under {category}!")
            st.rerun()  # ensures dashboard updates instantly

        if user_data["transactions"]:
            df_tx = pd.DataFrame(user_data["transactions"])
            st.dataframe(df_tx, hide_index=True)
        else:
            st.info("No transactions yet.")

    # --- TAB 3: Manage Categories ---
    with tab3:
        st.header("⚙️ Manage Categories")
        cat_name = st.text_input("Category name")
        cat_budget = st.number_input("Category budget", min_value=0.0, format="%.2f")
        importance = st.slider("Importance level (1=Low, 5=High)", 1, 5, 3)

        if st.button("Add/Update Category"):
            if cat_name.lower() == "groceries":
                cat_budget = max(cat_budget, user_data["household_size"] * 300)
            if cat_name.lower() == "gas":
                cat_budget = max(cat_budget, user_data["drivers"] * 150)

            user_data["categories"][cat_name] = {"budget": cat_budget, "importance": importance}
            st.success(f"Category '{cat_name}' set with budget {cat_budget}.")
            st.rerun()

        if user_data["categories"]:
            df_cat = pd.DataFrame([
                {"Category": cat, "Budget": data["budget"], "Importance": data["importance"]}
                for cat, data in user_data["categories"].items()
            ])
            st.dataframe(df_cat, hide_index=True)
        else:
            st.info("No categories yet.")

    # --- TAB 4: Edit Your Info ---
    with tab4:
        st.header("✏️ Edit Your Info")
        st.write("Update your household info and auto-budgeting will adjust accordingly.")

        household_size = st.number_input("Household size (people)", min_value=1, value=int(user_data["household_size"]), step=1)
        drivers = st.number_input("Number of drivers", min_value=0, value=int(user_data["drivers"]), step=1)
        age = st.number_input("Age", min_value=0, value=int(user_data["age"]), step=1)
        income = st.number_input("Household annual income ($)", min_value=0, value=int(user_data["income"]), step=1000)

        if st.button("Save Info"):
            user_data["household_size"] = household_size
            user_data["drivers"] = drivers
            user_data["age"] = age
            user_data["income"] = income
            user_data["categories"] = generate_default_categories(household_size, drivers, age, income)
            st.success("Info updated and budgets recalculated!")
            st.rerun()

# --- ENTRY POINT ---
if st.session_state.logged_in and st.session_state.username is not None:
    main_app()
else:
    login_signup()
