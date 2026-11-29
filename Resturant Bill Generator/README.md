<div align="center">

<img src="assets/banner.svg" alt="CodeBite Restaurant" width="100%"/>

# 🍔 CodeBite Restaurant — Bill Generator UI

**An Isometric 2.5D Streamlit interface for a Python restaurant billing app.**

![Python](https://img.shields.io/badge/Python-3.9%2B-4D96FF?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF5D8F?style=for-the-badge&logo=streamlit&logoColor=white)
![Style](https://img.shields.io/badge/Style-Isometric%202.5D-2EC4B6?style=for-the-badge)
![Original Code](https://img.shields.io/badge/Original%20Code-Untouched-FFC93C?style=for-the-badge&labelColor=2B2D42)

</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## 📖 Overview

**CodeBite Restaurant** started as a command-line billing program: view the menu, pick an item, choose a quantity, confirm, pay, and get a receipt.

This project adds a **visual layer only**. The original script is included **exactly as written**, and the Streamlit UI (`app.py`) reproduces its flow, menu, prices, messages and receipt fields one-to-one. No feature was added, none was removed.

> **Rule followed:** existing code is never edited, the UI is purely additive.

<img src="assets/divider.svg" width="100%" alt=""/>

## ✨ Features

<img src="assets/features.svg" alt="Features" width="100%"/>

| Feature | Description |
| --- | --- |
| 🧊 **Isometric 2.5D design** | Extruded cards, stacked hard shadows, 3D-tilted tiles and isometric grid background |
| 🍽️ **Menu view** | All 10 items with the original prices (`Rs. xx/-`) shown as coloured tiles |
| 🧾 **Order flow** | Item number → quantity → total → confirmation, same as the CLI |
| 💳 **Payment** | Cash (`1`) or UPI (`2`) |
| 🎫 **Receipt** | Ticket-style receipt with the same fields as the original output |
| 🔒 **Original code intact** | `Resteraunt_Bill_Generatorr.py` is not modified |

<img src="assets/divider.svg" width="100%" alt=""/>

## 🍕 Menu

<img src="assets/menu.svg" alt="Menu" width="100%"/>

<img src="assets/divider.svg" width="100%" alt=""/>

## 🔄 Order Flow

<img src="assets/flow.svg" alt="Order flow" width="100%"/>

1. **Home** — choose `1. View Food Menu`, `2. Place Order` or `3. Exit`.
2. **View Food Menu** — see the menu, enter the item number and quantity.
3. **Total** — the total price is calculated (`price × quantity`).
4. **Confirm** — `yes` continues, `no` cancels the order.
5. **Payment** — `1. Cash` or `2. UPI`.
6. **Receipt** — item number, quantity, total price and payment method.

<img src="assets/divider.svg" width="100%" alt=""/>

## 🛠️ Tech Stack

<img src="assets/stack.svg" alt="Tech stack" width="100%"/>

## 📁 Project Structure

```text
CodeBite-Restaurant/
├── Resteraunt_Bill_Generatorr.py   # Original CLI app (unchanged)
├── app.py                          # Streamlit isometric 2.5D UI (added)
├── requirements.txt                # Dependencies
├── README.md                       # You are here
└── assets/                         # Colourful SVGs used in this README
    ├── banner.svg
    ├── divider.svg
    ├── features.svg
    ├── flow.svg
    ├── menu.svg
    └── stack.svg
```

## 🚀 Getting Started

```bash
# 1. Go to the project folder
cd CodeBite-Restaurant

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the Streamlit UI
streamlit run app.py
```

The app opens at **http://localhost:8501**.

To run the original command-line version instead:

```bash
python Resteraunt_Bill_Generatorr.py
```

## 🎨 Design Notes

- **Palette:** orange `#FF7A3D`, pink `#FF5D8F`, yellow `#FFC93C`, purple `#7B5CFF`, teal `#2EC4B6`, blue `#4D96FF`, ink `#2B2D42` on cream `#FFF4E0`
- **Depth:** stacked solid box-shadows create the extruded "block" look; `perspective + rotateX/rotateY` tilts tiles and the receipt
- **Interaction:** tiles lift on hover, buttons press down on click
- **Fonts:** Fredoka (UI) and JetBrains Mono (numbers and receipt)

## ℹ️ Notes

- The UI keeps the original on-screen text as is (including its spellings such as `Resteraunt` and `RECIPT`) so that it matches the CLI output exactly.
- A **Start Over** button is provided on end screens because a web page cannot restart itself the way re-running a script does.

## 👤 Author

Built by **Harsh** as part of a Python learning journey.

---

<div align="center">

⭐ If you like this project, give it a star!

</div>
