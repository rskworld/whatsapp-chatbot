# WhatsApp Chatbot (Ultimate Edition v3.0)

**Project ID:** 8  
**Category:** Custom Chatbots  
**Difficulty:** Advanced  
**Author:** RSK World  
**Website:** [rskworld.in](https://rskworld.in)  
**Contact:** info@rskworld.com | +91 93305 39277

## Description
A feature-rich WhatsApp-integrated chatbot solution. Version 3.0 introduces Multilingual support, Broadcasting capabilities, and a full-fledged **Admin Dashboard**.

## 🚀 Key Features

### 🤖 Intelligent Chat Bot
*   **🌐 Multilingual Support**: Switches between **Hindi** and **English**. Type `hindi` or `english` to toggle.
*   **🧠 Sentiment & Urgency**: TextBlob-powered analysis to detect frustration or emergencies (e.g., "urgent support").
*   **🌫️ Fuzzy Matching**: Understands typos like "boking" or "servces".
*   **🔄 Contextual Memory**: Handles multi-step booking flows naturally.
*   **😆 Personality**: Includes a joke engine (`cmd: joke`).

### 📊 Admin Dashboard (New!)
*   **📢 Broadcast System**: Send messages to all users from the dashboard.
*   **📥 CSV Export**: One-click download of all consultation bookings.
*   **📈 Live Analytics**: Real-time sentiment charts.
*   **Booking Watchtower**: Approve/Reject bookings instantly.

## Technologies
- **Backend**: Python 3.10+ (Flask, Twilio SDK)
- **Data**: JSON Flat-file Database (Portable)
- **Frontend**: Bootstrap 5, Chart.js
- **NLP**: TextBlob, TheFuzz

## Setup & Running

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Download NLTK Corpora (Generic):**
    ```bash
    python -m textblob.download_corpora
    ```

3.  **Run the application:**
    ```bash
    python app.py
    ```

4.  **Access:**
    - **App**: `http://localhost:5000/`
    - **Dashboard**: `http://localhost:5000/admin`

## License
&copy; 2026 RSK World. All rights reserved.
For more projects, visit [rskworld.in](https://rskworld.in).
