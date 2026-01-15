"""
Booking agent - handles all booking operations
"""
import uuid
from datetime import timedelta
from dateutil import tz
from dateutil.parser import parse, isoparse
from typing import Optional

from .rules import get_rules, get_service_duration, get_available_services
from .availability import get_open_slots, check_slot_available
from .db import insert_appointment, get_appointment, update_appointment_time, cancel_appointment

def suggest_slots(preferred_date_text: str, service: str = "haircut", count: int = 4) -> list[dict]:
    """
    Suggest available time slots for a date
    
    Args:
        preferred_date_text: Natural language or ISO date
        service: Service type
        count: Number of slots to suggest
    
    Returns:
        List of available slots
    """
    rules = get_rules()
    zone = tz.gettz(rules.timezone)
    
    try:
        day = parse(preferred_date_text, fuzzy=True).replace(tzinfo=zone)
    except:
        # If parsing fails, try tomorrow
        from datetime import datetime
        day = datetime.now(zone) + timedelta(days=1)
    
    return get_open_slots(day.isoformat(), service=service, count=count)

def book(name: str, contact: str, service: str, start_iso: str, notes: str = "") -> dict:
    """
    Book an appointment
    
    Args:
        name: Customer name
        contact: Customer contact (phone/email)
        service: Service type
        start_iso: ISO format start time
        notes: Optional notes
    
    Returns:
        Appointment details with confirmation ID
    """
    rules = get_rules()
    zone = tz.gettz(rules.timezone)
    
    # Parse and localize start time
    start = isoparse(start_iso).astimezone(zone)
    
    # Calculate end time based on service duration
    duration_minutes = get_service_duration(service)
    end = start + timedelta(minutes=duration_minutes)
    
    # Check if slot is available
    if not check_slot_available(start_iso, service):
        raise ValueError("This time slot is no longer available")
    
    # Create appointment
    appt = {
        "id": str(uuid.uuid4())[:8],  # Short confirmation ID
        "name": name,
        "contact": contact,
        "service": service,
        "start_iso": start.isoformat(),
        "end_iso": end.isoformat(),
        "status": "booked",
        "notes": notes,
    }
    
    insert_appointment(appt)
    
    # Add formatted times for display
    appt["formatted_start"] = start.strftime("%B %d, %Y at %I:%M %p")
    appt["duration"] = duration_minutes
    
    return appt

def reschedule(appt_id: str, new_start_iso: str) -> Optional[dict]:
    """
    Reschedule an existing appointment
    
    Args:
        appt_id: Appointment confirmation ID
        new_start_iso: New ISO format start time
    
    Returns:
        Updated appointment details or None if not found
    """
    appt = get_appointment(appt_id)
    if not appt or appt["status"] != "booked":
        return None
    
    rules = get_rules()
    zone = tz.gettz(rules.timezone)
    
    new_start = isoparse(new_start_iso).astimezone(zone)
    duration_minutes = get_service_duration(appt["service"])
    new_end = new_start + timedelta(minutes=duration_minutes)
    
    # Check if new slot is available
    if not check_slot_available(new_start_iso, appt["service"]):
        raise ValueError("The new time slot is not available")
    
    update_appointment_time(appt_id, new_start.isoformat(), new_end.isoformat())
    
    appt["start_iso"] = new_start.isoformat()
    appt["end_iso"] = new_end.isoformat()
    appt["formatted_start"] = new_start.strftime("%B %d, %Y at %I:%M %p")
    
    return appt

def cancel(appt_id: str) -> bool:
    """
    Cancel an appointment
    
    Args:
        appt_id: Appointment confirmation ID
    
    Returns:
        True if cancelled successfully, False otherwise
    """
    appt = get_appointment(appt_id)
    if not appt or appt["status"] != "booked":
        return False
    
    cancel_appointment(appt_id)
    return True

def get_booking_summary(appt_id: str) -> Optional[dict]:
    """
    Get appointment summary for confirmation
    
    Args:
        appt_id: Appointment confirmation ID
    
    Returns:
        Formatted appointment details or None
    """
    appt = get_appointment(appt_id)
    if not appt:
        return None
    
    rules = get_rules()
    zone = tz.gettz(rules.timezone)
    
    start = isoparse(appt["start_iso"]).astimezone(zone)
    duration_minutes = get_service_duration(appt["service"])
    
    return {
        "id": appt["id"],
        "name": appt["name"],
        "contact": appt["contact"],
        "service": appt["service"],
        "formatted_start": start.strftime("%B %d, %Y at %I:%M %p"),
        "duration": duration_minutes,
        "status": appt["status"],
        "notes": appt["notes"],
    }