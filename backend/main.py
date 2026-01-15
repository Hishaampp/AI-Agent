"""
FastAPI Backend for Hair & Spa Booking System
"""
import json
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

# Load environment variables BEFORE importing booking modules
load_dotenv()

from booking.db import init_db, get_all_appointments
from booking.availability import get_open_slots
from booking.agent import book, reschedule, cancel, suggest_slots, get_booking_summary
from booking.rules import get_available_services
from booking.ai_agent import run_agent

app = FastAPI(title="Hair & Spa Booking API", version="1.0.0")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class AvailabilityRequest(BaseModel):
    date_text: str
    service: str = "haircut"
    count: int = 4

class BookingRequest(BaseModel):
    name: str
    contact: str
    service: str
    start_iso: str
    notes: str = ""

class RescheduleRequest(BaseModel):
    appt_id: str
    new_start_iso: str

class CancelRequest(BaseModel):
    appt_id: str

class ChatRequest(BaseModel):
    message: str
    conversation_history: list = []

class ToolCallRequest(BaseModel):
    tool_name: str
    arguments: dict

@app.on_event("startup")
def startup():
    """Initialize database on startup"""
    init_db()
    print("🚀 Server started successfully!")
    print("📍 IST Timezone configured")

@app.get("/")
def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Hair & Spa Booking System",
        "timezone": "Asia/Kolkata (IST)",
        "version": "1.0.0"
    }

@app.get("/services")
def list_services():
    """Get list of available services"""
    services = get_available_services()
    return {"services": services}

@app.post("/availability")
def check_availability(request: AvailabilityRequest):
    """Check available time slots"""
    try:
        slots = suggest_slots(
            request.date_text,
            service=request.service,
            count=request.count
        )
        return {
            "success": True,
            "slots": slots,
            "service": request.service
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/book")
def create_booking(request: BookingRequest):
    """Create a new booking"""
    try:
        appointment = book(
            name=request.name,
            contact=request.contact,
            service=request.service,
            start_iso=request.start_iso,
            notes=request.notes
        )
        return {
            "success": True,
            "appointment": appointment,
            "message": f"Booking confirmed! Your confirmation ID is {appointment['id']}"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reschedule")
def reschedule_booking(request: RescheduleRequest):
    """Reschedule an existing booking"""
    try:
        appointment = reschedule(request.appt_id, request.new_start_iso)
        if not appointment:
            raise HTTPException(status_code=404, detail="Appointment not found or already cancelled")
        return {
            "success": True,
            "appointment": appointment,
            "message": "Appointment rescheduled successfully"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/cancel")
def cancel_booking(request: CancelRequest):
    """Cancel a booking"""
    try:
        success = cancel(request.appt_id)
        if not success:
            raise HTTPException(status_code=404, detail="Appointment not found or already cancelled")
        return {
            "success": True,
            "message": "Appointment cancelled successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/booking/{appt_id}")
def get_booking(appt_id: str):
    """Get booking details"""
    summary = get_booking_summary(appt_id)
    if not summary:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return {"success": True, "appointment": summary}

@app.get("/appointments")
def list_appointments():
    """List all appointments (admin endpoint)"""
    appointments = get_all_appointments()
    return {"success": True, "appointments": appointments}

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    """
    AI-powered chat endpoint
    Handles natural language booking conversations
    """
    try:
        result = run_agent(request.message, request.conversation_history)
        
        # If AI wants to call tools
        if result.get("needs_tool"):
            tool_calls = result["tool_calls"]
            tool_results = []
            
            for tool_call in tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments)
                
                # Execute the tool
                tool_result = execute_tool(tool_name, tool_args)
                tool_results.append({
                    "tool_call_id": tool_call.id,
                    "result": tool_result
                })
            
            return {
                "success": True,
                "needs_tool": True,
                "tool_results": tool_results,
                "message": result["message"].model_dump()
            }
        
        # Regular text response
        return {
            "success": True,
            "needs_tool": False,
            "response": result["text"]
        }
    
    except Exception as e:
        return {
            "success": False,
            "response": f"I apologize, but I encountered an error. Please try again. ({str(e)})"
        }

def execute_tool(tool_name: str, arguments: dict) -> str:
    """Execute a tool call and return JSON result"""
    try:
        if tool_name == "check_availability":
            slots = suggest_slots(
                arguments.get("date_text", "tomorrow"),
                service=arguments.get("service", "haircut"),
                count=arguments.get("count", 4)
            )
            return json.dumps({"slots": slots})
        
        elif tool_name == "create_booking":
            appointment = book(
                name=arguments["name"],
                contact=arguments["contact"],
                service=arguments["service"],
                start_iso=arguments["start_iso"],
                notes=arguments.get("notes", "")
            )
            return json.dumps({"appointment": appointment})
        
        elif tool_name == "reschedule_booking":
            appointment = reschedule(
                appt_id=arguments["appt_id"],
                new_start_iso=arguments["new_start_iso"]
            )
            if not appointment:
                return json.dumps({"error": "Appointment not found"})
            return json.dumps({"appointment": appointment})
        
        elif tool_name == "cancel_booking":
            success = cancel(appt_id=arguments["appt_id"])
            return json.dumps({"success": success})
        
        elif tool_name == "get_booking_details":
            summary = get_booking_summary(appt_id=arguments["appt_id"])
            if not summary:
                return json.dumps({"error": "Appointment not found"})
            return json.dumps({"appointment": summary})
        
        else:
            return json.dumps({"error": "Unknown tool"})
    
    except Exception as e:
        return json.dumps({"error": str(e)})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)