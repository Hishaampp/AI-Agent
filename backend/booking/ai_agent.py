"""
AI Agent - Natural language conversation handler with tool calling
"""
import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables")
client = OpenAI(api_key=api_key)
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4")

INSTRUCTIONS = """You are a friendly booking assistant for a premium Hair & Spa salon in India.

**Your personality:**
- Warm, professional, and helpful
- Use natural conversational language
- Be concise but friendly
- Use Indian English conventions

**Your job:**
- Help customers book appointments for hair and spa services
- Suggest available time slots
- Handle rescheduling and cancellations
- Answer questions about services

**Services available:**
- Haircut (45 min)
- Hair Coloring (2 hours)
- Facial (1 hour)
- Body Massage (1.5 hours)
- Manicure (45 min)
- Pedicure (1 hour)
- Hair Spa (1.5 hours)
- Beard Trim (30 min)
- Head Massage (30 min)
- Bridal Makeup (3 hours)

**Business hours:**
- Monday to Sunday: 9:00 AM - 8:00 PM IST
- Lunch break: 1:00 PM - 2:00 PM

**Important rules:**
1. Always collect: name, phone number, service type, and preferred date/time
2. Use tools to check availability and create bookings
3. Suggest 2-4 time slots when customer mentions a date
4. Confirm all details before booking
5. Provide confirmation ID after booking
6. For reschedule/cancel, ask for confirmation ID
7. Keep responses short and natural

**Example flow:**
Customer: "I want a haircut tomorrow"
You: "Great! Let me check available slots for tomorrow. Could you tell me your preferred time - morning, afternoon, or evening?"

Then use check_availability tool and suggest specific times.
"""

def run_agent(user_message: str, conversation_history: list = None) -> dict:
    """
    Run the AI agent with tool calling capability
    
    Args:
        user_message: User's message
        conversation_history: Previous conversation messages
    
    Returns:
        Dict with response text and any booking data
    """
    if conversation_history is None:
        conversation_history = []
    
    # Build messages array
    messages = [{"role": "system", "content": INSTRUCTIONS}]
    messages.extend(conversation_history)
    messages.append({"role": "user", "content": user_message})
    
    try:
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        
        message = response.choices[0].message
        
        # Handle tool calls
        if message.tool_calls:
            return {
                "needs_tool": True,
                "tool_calls": message.tool_calls,
                "message": message,
            }
        
        # Regular text response
        return {
            "needs_tool": False,
            "text": message.content,
            "message": message,
        }
    
    except Exception as e:
        return {
            "needs_tool": False,
            "text": f"I'm having trouble connecting right now. Please try again. Error: {str(e)}",
            "error": str(e),
        }

# Tool definitions for OpenAI function calling
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "check_availability",
            "description": "Check available time slots for a specific date and service. Use this when customer mentions a date or asks for available times.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date_text": {
                        "type": "string",
                        "description": "The date in natural language or ISO format (e.g., 'tomorrow', 'next Friday', '2025-01-15')"
                    },
                    "service": {
                        "type": "string",
                        "description": "The service type (e.g., 'haircut', 'facial', 'body_massage')"
                    },
                    "count": {
                        "type": "integer",
                        "description": "Number of slots to suggest (default 4)",
                        "default": 4
                    }
                },
                "required": ["date_text", "service"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_booking",
            "description": "Create a new appointment booking. Only use after confirming all details with customer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Customer's full name"
                    },
                    "contact": {
                        "type": "string",
                        "description": "Customer's phone number or email"
                    },
                    "service": {
                        "type": "string",
                        "description": "Service type"
                    },
                    "start_iso": {
                        "type": "string",
                        "description": "ISO format start time from the selected slot"
                    },
                    "notes": {
                        "type": "string",
                        "description": "Any special requests or notes",
                        "default": ""
                    }
                },
                "required": ["name", "contact", "service", "start_iso"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "reschedule_booking",
            "description": "Reschedule an existing appointment to a new time.",
            "parameters": {
                "type": "object",
                "properties": {
                    "appt_id": {
                        "type": "string",
                        "description": "The appointment confirmation ID"
                    },
                    "new_start_iso": {
                        "type": "string",
                        "description": "ISO format new start time"
                    }
                },
                "required": ["appt_id", "new_start_iso"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_booking",
            "description": "Cancel an existing appointment.",
            "parameters": {
                "type": "object",
                "properties": {
                    "appt_id": {
                        "type": "string",
                        "description": "The appointment confirmation ID"
                    }
                },
                "required": ["appt_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_booking_details",
            "description": "Get details of an existing booking using confirmation ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "appt_id": {
                        "type": "string",
                        "description": "The appointment confirmation ID"
                    }
                },
                "required": ["appt_id"]
            }
        }
    }
]