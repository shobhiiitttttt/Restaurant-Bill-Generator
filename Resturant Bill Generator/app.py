"""
CodeBite Restaurant - Streamlit UI (Isometric 2.5D)

This file ONLY adds a visual layer on top of `Resteraunt_Bill_Generatorr.py`.
The original script is shipped untouched next to this file. The flow, menu,
prices, messages and receipt fields below mirror the original program 1:1.
No new features have been added and none removed.

Run:  streamlit run app.py
"""

import streamlit as st

st.set_page_config(page_title="CodeBite Restaurant", page_icon="🍔", layout="centered")

# ----------------------------------------------------------------------------
# Data (same items and prices as the original script)
# ----------------------------------------------------------------------------
MENU = [
    ("1", "Burger", 120, "🍔", "#FF7A3D"),
    ("2", "Pizza", 250, "🍕", "#FF5D8F"),
    ("3", "Sandwich", 100, "🥪", "#FFC93C"),
    ("4", "Pasta", 180, "🍝", "#7B5CFF"),
    ("5", "French Fries", 90, "🍟", "#2EC4B6"),
    ("6", "Cold Coffee", 110, "🧋", "#4D96FF"),
    ("7", "Noodles", 150, "🍜", "#FF7A3D"),
    ("8", "Momos", 100, "🥟", "#FF5D8F"),
    ("9", "Paneer Roll", 130, "🌯", "#FFC93C"),
    ("10", "Ice Cream", 80, "🍨", "#7B5CFF"),
]
PRICES = {num: price for num, _, price, _, _ in MENU}

# ----------------------------------------------------------------------------
# Isometric 2.5D styling
# ----------------------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=JetBrains+Mono:wght@500;700&display=swap');

:root{
  --ink:#2B2D42; --cream:#FFF4E0; --orange:#FF7A3D; --pink:#FF5D8F;
  --yellow:#FFC93C; --teal:#2EC4B6; --purple:#7B5CFF; --blue:#4D96FF;
}

.stApp{
  background-color:var(--cream);
  background-image:
    linear-gradient(30deg, rgba(43,45,66,.07) 1px, transparent 1px),
    linear-gradient(150deg, rgba(43,45,66,.07) 1px, transparent 1px);
  background-size:56px 32px;
  font-family:'Fredoka',sans-serif;
}
header[data-testid="stHeader"]{background:transparent;}
.block-container{padding-top:2rem; max-width:860px;}
html, body, [class*="css"], .stMarkdown, label, p, span, div{font-family:'Fredoka',sans-serif;}
h1,h2,h3,h4,label,p{color:var(--ink);}

/* ---------- Hero ---------- */
.hero{
  position:relative; background:var(--orange); color:#fff; border-radius:18px;
  padding:26px 28px 30px; margin:6px 14px 34px 0;
  box-shadow: 6px 6px 0 #D95F27, 12px 12px 0 #B24A1B, 18px 18px 0 #8E3A15, 24px 24px 30px rgba(43,45,66,.25);
  transform: perspective(900px) rotateX(4deg) rotateY(-4deg);
}
.hero h1{color:#fff; margin:0; font-size:2.3rem; letter-spacing:1px; text-shadow:3px 3px 0 #B24A1B;}
.hero p{color:#FFE9D9; margin:6px 0 0; font-size:1.05rem;}
.hero .cubes{position:absolute; right:22px; top:14px; font-size:3.2rem; filter:drop-shadow(5px 6px 0 rgba(0,0,0,.18));}

/* ---------- Generic isometric card ---------- */
.iso{
  background:#fff; border-radius:14px; padding:16px 18px; color:var(--ink);
  border:2px solid var(--ink);
  box-shadow: 5px 5px 0 var(--ink), 10px 10px 0 rgba(43,45,66,.18);
  margin:0 12px 22px 0;
}
.iso h3{margin:0 0 6px; font-size:1.25rem;}

/* ---------- Menu tiles ---------- */
.tile{
  position:relative; background:#fff; border:2px solid var(--ink); border-radius:12px;
  padding:14px 12px 12px; margin:0 12px 24px 0; text-align:center; color:var(--ink);
  box-shadow: 4px 4px 0 var(--c), 8px 8px 0 var(--ink);
  transition: transform .18s ease, box-shadow .18s ease;
  transform: perspective(600px) rotateX(6deg) rotateY(-6deg);
}
.tile:hover{
  transform: perspective(600px) rotateX(0) rotateY(0) translate(-3px,-3px);
  box-shadow: 7px 7px 0 var(--c), 13px 13px 0 var(--ink);
}
.tile .num{
  position:absolute; top:-12px; left:-12px; background:var(--c); color:#fff; border:2px solid var(--ink);
  width:30px; height:30px; border-radius:8px; font-weight:700; line-height:26px; font-size:.95rem;
  box-shadow:2px 2px 0 var(--ink);
}
.tile .emoji{font-size:2.4rem; filter:drop-shadow(3px 4px 0 rgba(43,45,66,.2));}
.tile .name{font-weight:600; font-size:1.02rem; margin-top:2px;}
.tile .price{font-family:'JetBrains Mono',monospace; font-weight:700; color:var(--c); font-size:.95rem;}

/* ---------- Message banners ---------- */
.msg{
  border:2px solid var(--ink); border-radius:12px; padding:12px 16px; margin:8px 12px 16px 0;
  font-weight:600; color:var(--ink); background:#fff;
  box-shadow: 4px 4px 0 var(--ink);
}
.msg.ok{background:#D9F7EF; box-shadow:4px 4px 0 var(--teal);}
.msg.bad{background:#FFE0E8; box-shadow:4px 4px 0 var(--pink);}
.msg.info{background:#FFF3C4; box-shadow:4px 4px 0 var(--yellow);}

/* ---------- Receipt ---------- */
.receipt{
  background:#fff; border:2px solid var(--ink); border-radius:6px; padding:22px 26px; margin:8px 14px 24px 0;
  font-family:'JetBrains Mono',monospace; color:var(--ink);
  box-shadow: 6px 6px 0 var(--yellow), 12px 12px 0 var(--ink);
  transform: perspective(900px) rotateX(3deg) rotateY(-3deg);
}
.receipt .title{text-align:center; font-weight:700; letter-spacing:2px; border-bottom:2px dashed var(--ink); padding-bottom:10px; margin-bottom:12px;}
.receipt .row{display:flex; justify-content:space-between; padding:4px 0; font-size:.95rem;}
.receipt .foot{text-align:center; font-weight:700; border-top:2px dashed var(--ink); margin-top:12px; padding-top:10px; letter-spacing:1px;}

/* ---------- Streamlit widgets in isometric style ---------- */
.stButton>button, .stFormSubmitButton>button{
  background:var(--purple); color:#fff; border:2px solid var(--ink); border-radius:12px;
  font-family:'Fredoka',sans-serif; font-weight:600; font-size:1.05rem; padding:.6rem 1rem; width:100%;
  box-shadow: 4px 4px 0 var(--ink), 8px 8px 0 rgba(43,45,66,.25);
  transition: transform .12s ease, box-shadow .12s ease;
}
.stButton>button:hover, .stFormSubmitButton>button:hover{
  background:#8E74FF; color:#fff; border-color:var(--ink);
  transform: translate(-2px,-2px); box-shadow: 6px 6px 0 var(--ink), 11px 11px 0 rgba(43,45,66,.25);
}
.stButton>button:active, .stFormSubmitButton>button:active{
  transform: translate(4px,4px); box-shadow: 0 0 0 var(--ink);
}
.stTextInput input, .stNumberInput input{
  border:2px solid var(--ink)!important; border-radius:10px!important; background:#fff!important; color:var(--ink)!important;
  box-shadow:3px 3px 0 var(--ink); font-family:'JetBrains Mono',monospace;
}
[data-testid="stForm"]{
  border:2px solid var(--ink); border-radius:14px; background:rgba(255,255,255,.75);
  box-shadow:5px 5px 0 var(--ink), 10px 10px 0 rgba(43,45,66,.18); margin-right:12px;
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# UI helpers
# ----------------------------------------------------------------------------
def hero():
    st.markdown(
        """
        <div class="hero">
          <div class="cubes">🧊🍔</div>
          <h1>CODEBITE RESTAURANT</h1>
          <p>Welcome Sir/Ma'am, Happy Ordering</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def msg(text, kind=""):
    st.markdown(f'<div class="msg {kind}">{text}</div>', unsafe_allow_html=True)


def menu_grid():
    st.markdown('<div class="iso"><h3>=====CODEBITE RESTAURANT=====</h3></div>', unsafe_allow_html=True)
    for start in range(0, len(MENU), 2):
        cols = st.columns(2)
        for col, (num, name, price, emoji, color) in zip(cols, MENU[start:start + 2]):
            col.markdown(
                f"""
                <div class="tile" style="--c:{color}">
                  <div class="num">{num}</div>
                  <div class="emoji">{emoji}</div>
                  <div class="name">{name}</div>
                  <div class="price">Rs. {price}/-</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def go(step):
    st.session_state.step = step


def start_over():
    for key in ("item", "quantity", "price", "total_price", "payment"):
        st.session_state.pop(key, None)
    go("home")


def back_button():
    st.button("↩ Start Over", on_click=start_over, key="start_over")


# ----------------------------------------------------------------------------
# Flow (mirrors the original script)
# ----------------------------------------------------------------------------
if "step" not in st.session_state:
    st.session_state.step = "home"

step = st.session_state.step
hero()

# --- Main menu: 1. View Food Menu / 2. Place Order / 3. Exit -----------------
if step == "home":
    st.markdown('<div class="iso"><h3>Enter Your Choice</h3></div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.button("1. View Food Menu", on_click=go, args=("menu",), key="c1")
    c2.button("2. Place Order", on_click=go, args=("place",), key="c2")
    c3.button("3. Exit", on_click=go, args=("exit",), key="c3")

elif step == "place":
    msg("Lets Place Your Order", "info")
    back_button()

elif step == "exit":
    msg("Thankyou for visiting!", "ok")
    back_button()

# --- Choice 1: menu, item number and quantity --------------------------------
elif step == "menu":
    menu_grid()
    with st.form("order_form"):
        item = st.text_input("Enter the food item number :")
        quantity = st.number_input("Enter Quantity :", value=1, step=1)
        submitted = st.form_submit_button("Continue ➜")
    if submitted:
        st.session_state.item = item
        st.session_state.quantity = int(quantity)
        st.session_state.price = PRICES.get(item, 0)
        go("selected" if st.session_state.price > 0 else "invalid_item")
        st.rerun()
    back_button()

elif step in ("invalid_item", "selected", "confirm_no", "payment", "receipt"):
    item = st.session_state.item
    quantity = st.session_state.quantity
    price = st.session_state.price
    msg(f"Your selected item number {item}")
    msg(f"Your selected item quantity is {quantity}")

    if step == "invalid_item":
        msg("Invalid Food Item", "bad")
        back_button()
    else:
        total_price = price * quantity
        st.session_state.total_price = total_price
        msg(f"Your Total Price is Rs.{total_price}", "info")

        if step == "selected":
            st.markdown('<div class="iso"><h3>Do you want to confirm this order? (yes/no)</h3></div>', unsafe_allow_html=True)
            y, n = st.columns(2)
            y.button("✅ yes", on_click=go, args=("payment",), key="yes")
            n.button("❌ no", on_click=go, args=("confirm_no",), key="no")

        elif step == "confirm_no":
            msg("Your order has been cancelled", "bad")
            back_button()

        else:  # payment / receipt
            msg("Your order has been confirmed", "ok")
            msg("Thankyou for ordering with CodeBite Resteraunt", "ok")

            if step == "payment":
                st.markdown('<div class="iso"><h3>Select a payment method (1.Cash/2.UPI)</h3></div>', unsafe_allow_html=True)
                p1, p2 = st.columns(2)

                def pay(choice):
                    st.session_state.payment = choice
                    go("receipt")

                p1.button("💵 1. Cash", on_click=pay, args=("1",), key="cash")
                p2.button("📲 2. UPI", on_click=pay, args=("2",), key="upi")

            else:  # receipt
                payment = st.session_state.payment
                msg("You selected Cash Payment" if payment == "1" else "You selected UPI Payment", "info")
                st.markdown(
                    f"""
                    <div class="receipt">
                      <div class="title">======ORDER RECIPT======</div>
                      <div style="text-align:center;margin-bottom:10px;">Thankypu for choosing CODEBITE</div>
                      <div class="row"><span>Food Item Number</span><span>{item}</span></div>
                      <div class="row"><span>Quantity</span><span>{quantity}</span></div>
                      <div class="row"><span>Total Price</span><span>{total_price}</span></div>
                      <div class="row"><span>Payment method</span><span>{payment}</span></div>
                      <div class="foot">==========VISIT AGAIN==========</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                back_button()

