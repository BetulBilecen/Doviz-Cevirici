# 💵 Currency Converter Application

This Python application allows users to quickly convert between different currencies. It fetches the latest exchange rates via an API and calculates conversions based on the amount entered by the user.

## Features

* Converts between USD, EUR, TRY, and other major currencies.
* Takes currency type and amount input from the user.
* Fetches up-to-date exchange rates via API.
* Simple and user-friendly terminal interface.

## 🛠️ Installation

1.  Make sure Python 3.x is installed.
2.  Install the required library:
    ```bash
    pip install requests
    ```
3.  Enter your API key into the `config.json` file:
    ```json
    {
        "API_KEY": "ENTER_YOUR_API_KEY_HERE"
    }
    ```

## 🚀 Usage

1.  Run the application:
    ```bash
    python doviz_cevirici.py
    ```
2.  Enter the currency types (e.g., TRY, USD, EUR, KWD) and the amount when prompted.
