# Hair & Spa AI Booking System 💇‍♀️✨

A complete AI-powered appointment booking system for hair salons and spa businesses, built with **FastAPI**, **React**, and **OpenAI**.

## 🎯 Features

- ✅ **Natural Language Booking** - Customers can book using conversational language
- ✅ **IST Timezone Support** - Configured for Indian Standard Time
- ✅ **Smart Availability** - Automatically suggests available time slots
- ✅ **Multiple Services** - Supports 10+ hair and spa services
- ✅ **Easy Rescheduling** - Change appointments with simple commands
- ✅ **Quick Cancellation** - Cancel appointments using confirmation ID
- ✅ **Beautiful UI** - Modern, responsive chat widget interface
- ✅ **Real-time Updates** - Instant booking confirmations

## 📋 Services Available

| Service | Duration |
|---------|----------|
| Haircut | 45 minutes |
| Hair Coloring | 2 hours |
| Facial | 1 hour |
| Body Massage | 1.5 hours |
| Manicure | 45 minutes |
| Pedicure | 1 hour |
| Hair Spa | 1.5 hours |
| Beard Trim | 30 minutes |
| Head Massage | 30 minutes |
| Bridal Makeup | 3 hours |

## 🏢 Business Hours

- **Days**: Monday - Sunday
- **Hours**: 9:00 AM - 8:00 PM IST
- **Lunch Break**: 1:00 PM - 2:00 PM

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLite** - Lightweight database
- **OpenAI GPT-4** - AI conversation engine
- **Python-dateutil** - Timezone handling

### Frontend
- **React** - UI library
- **Vite** - Fast build tool
- **Modern CSS** - Beautiful gradient designs

## 📦 Installation

### Prerequisites

- Python 3.8+
- Node.js 16+
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))

### Step 1: Clone/Navigate to Project

```bash
cd hair-spa-booking
```

### Step 2: Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your OpenAI API key
```

**Important**: Edit the `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### Step 3: Run Backend

```bash
# Make sure you're in the backend folder with venv activated
python -m uvicorn main:app --reload --port 8000
```

Backend will start at: **http://localhost:8000**

### Step 4: Frontend Setup

Open a **new terminal** and:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will start at: **http://localhost:3000**

## 🚀 Usage

### For Customers

1. Visit **http://localhost:3000**
2. Click the chat button (💬) in the bottom-right
3. Start chatting naturally:
   - "I want a haircut tomorrow"
   - "Book me for a body massage on Friday evening"
   - "What times are available for facial this weekend?"

### Example Conversations

**Booking:**
```
Customer: Hi, I need a haircut tomorrow afternoon
Bot: Great! Let me check available slots for tomorrow afternoon.
     Here are the available times:
     1. January 14, 2026 at 02:00 PM
     2. January 14, 2026 at 03:00 PM
     3. January 14, 2026 at 04:00 PM
     Which time works best for you?

Customer: 3 PM sounds good
Bot: Perfect! To confirm your booking, I need:
     - Your full name
     - Phone number

Customer: My name is Rahul Sharma, phone is 9876543210
Bot: Excellent! Your haircut is booked for January 14, 2026 at 03:00 PM.
     Confirmation ID: abc123ef
     Duration: 45 minutes
     Please arrive 5 minutes early!
```

**Rescheduling:**
```
Customer: I need to reschedule appointment abc123ef
Bot: I can help with that! What new date and time would you prefer?

Customer: Can you do Friday morning instead?
Bot: Let me check Friday morning slots...
     [Shows available times]
```

**Canceling:**
```
Customer: Cancel my appointment abc123ef
Bot: I've cancelled your appointment. Confirmation ID: abc123ef
     If you'd like to book again, just let me know!
```

## 📊 API Endpoints

### Check Availability
```bash
POST http://localhost:8000/availability
{
  "date_text": "tomorrow",
  "service": "haircut",
  "count": 4
}
```

### Create Booking
```bash
POST http://localhost:8000/book
{
  "name": "Priya Singh",
  "contact": "9876543210",
  "service": "facial",
  "start_iso": "2026-01-14T14:00:00+05:30",
  "notes": "First time customer"
}
```

### Chat with AI
```bash
POST http://localhost:8000/chat
{
  "message": "I want a massage tomorrow",
  "conversation_history": []
}
```

### Get All Appointments (Admin)
```bash
GET http://localhost:8000/appointments
```

## 🔧 Configuration

### Change Business Hours

Edit `backend/booking/rules.py`:

```python
day_start: str = "09:00"  # Change opening time
day_end: str = "20:00"    # Change closing time
lunch_start: str = "13:00"
lunch_end: str = "14:00"
```

### Add New Services

Edit the `service_durations` dict in `backend/booking/rules.py`:

```python
service_durations: dict = field(default_factory=lambda: {
    "haircut": 45,
    "your_new_service": 60,  # Add your service here
    # ...
})
```

### Change Timezone

To use a different timezone, edit `backend/booking/rules.py`:

```python
timezone: str = "Asia/Kolkata"  # Change to your timezone
# Examples: "America/New_York", "Europe/London", "Asia/Dubai"
```

## 📁 Project Structure

```
hair-spa-booking/
├── backend/
│   ├── booking/
│   │   ├── __init__.py
│   │   ├── rules.py           # Business rules and services
│   │   ├── db.py              # Database operations
│   │   ├── availability.py    # Slot calculation
│   │   ├── agent.py           # Booking operations
│   │   └── ai_agent.py        # OpenAI integration
│   ├── data/
│   │   └── bookings.db        # SQLite database (auto-created)
│   ├── main.py                # FastAPI app
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main app component
│   │   ├── App.css            # Landing page styles
│   │   ├── ChatWidget.jsx     # Chat interface
│   │   ├── ChatWidget.css     # Chat styles
│   │   └── main.jsx           # React entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🎨 Customization

### Frontend Colors

Edit `frontend/src/ChatWidget.css` and `frontend/src/App.css` to change the gradient colors:

```css
/* Primary gradient */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Secondary gradient */
background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
```

### AI Personality

Edit the `INSTRUCTIONS` in `backend/booking/ai_agent.py` to change how the AI assistant talks.

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8000 is already in use
- Ensure virtual environment is activated
- Verify OpenAI API key in `.env` file

### Frontend connection error
- Make sure backend is running on port 8000
- Check CORS settings in `backend/main.py`
- Verify fetch URL in `ChatWidget.jsx`

### OpenAI API errors
- Verify your API key is valid
- Check your OpenAI account has credits
- Ensure you have access to GPT-4 model

### Database errors
- Delete `backend/data/bookings.db` to reset
- Restart backend server
- Check file permissions

## 📝 Database Schema

**appointments** table:
```sql
CREATE TABLE appointments (
    id TEXT PRIMARY KEY,           -- Confirmation ID (8 chars)
    name TEXT NOT NULL,            -- Customer name
    contact TEXT NOT NULL,         -- Phone/email
    service TEXT NOT NULL,         -- Service type
    start_iso TEXT NOT NULL,       -- Start time (ISO format)
    end_iso TEXT NOT NULL,         -- End time (ISO format)
    status TEXT NOT NULL,          -- 'booked' or 'cancelled'
    created_at TEXT NOT NULL,      -- Creation timestamp
    notes TEXT                     -- Optional notes
)
```

## 🚀 Production Deployment

### Backend (Railway/Render/Heroku)

1. Add environment variables:
   - `OPENAI_API_KEY`
   - `CHAT_MODEL` (optional)

2. Update CORS origins in `main.py`:
```python
allow_origins=["https://your-frontend-domain.com"]
```

### Frontend (Vercel/Netlify)

1. Update API URL in `ChatWidget.jsx`:
```javascript
const response = await fetch("https://your-backend-api.com/chat", {
  // ...
})
```

2. Build and deploy:
```bash
npm run build
```

## 📞 Support

For issues or questions:
- Check the troubleshooting section
- Review OpenAI API documentation
- Ensure all dependencies are installed correctly

## 🎉 Features to Add

Future enhancements you can implement:
- [ ] SMS/Email confirmations
- [ ] Multiple staff members
- [ ] Payment integration
- [ ] Google Calendar sync
- [ ] Customer accounts
- [ ] Loyalty program
- [ ] Review system
- [ ] Admin dashboard

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Built By

Created following the guide from [AllThingsAI by Sri Nithya Thimmaraju](https://srinithyathimmaraju.substack.com/)

---

**Happy Booking! 🎊**