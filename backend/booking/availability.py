"""
Availability checking engine
Generates available time slots based on business rules and existing bookings
"""
from datetime import datetime, timedelta
from dateutil import tz
from dateutil.parser import isoparse

from .rules import get_rules, get_service_duration
from .db import get_appointments_between

def _hm_to_time(hm: str) -> tuple[int, int]:
    """Convert HH:MM string to hour and minute integers"""
    h, m = hm.split(":")
    return int(h), int(m)

def get_open_slots(day_iso: str, service: str = "haircut", count: int = 4) -> list[dict]:
    """
    Get available time slots for a specific day and service
    
    Args:
        day_iso: ISO format date string
        service: Service type to check duration
        count: Maximum number of slots to return
    
    Returns:
        List of available slot dictionaries with start time and formatted time
    """
    rules = get_rules()
    zone = tz.gettz(rules.timezone)
    
    # Parse the day and set timezone
    day = isoparse(day_iso).astimezone(zone)
    
    # Check if day is a working day
    if day.weekday() not in rules.work_days:
        return []
    
    # Don't show slots for past dates
    now = datetime.now(zone)
    if day.date() < now.date():
        return []
    
    # Get service duration
    duration_minutes = get_service_duration(service)
    
    # Parse business hours
    sh, sm = _hm_to_time(rules.day_start)
    eh, em = _hm_to_time(rules.day_end)
    lh, lm = _hm_to_time(rules.lunch_start)
    leh, lem = _hm_to_time(rules.lunch_end)
    
    # Create datetime objects for business hours
    start_day = day.replace(hour=sh, minute=sm, second=0, microsecond=0)
    end_day = day.replace(hour=eh, minute=em, second=0, microsecond=0)
    
    lunch_start = day.replace(hour=lh, minute=lm, second=0, microsecond=0)
    lunch_end = day.replace(hour=leh, minute=lem, second=0, microsecond=0)
    
    # If checking today, start from current time + buffer
    if day.date() == now.date():
        start_day = max(start_day, now + timedelta(minutes=30))
    
    # Time increments
    step = timedelta(minutes=duration_minutes + rules.buffer_minutes)
    dur = timedelta(minutes=duration_minutes)
    
    # Get existing bookings for the day
    existing = get_appointments_between(start_day.isoformat(), end_day.isoformat())
    booked_ranges = [(isoparse(a["start_iso"]), isoparse(a["end_iso"])) for a in existing]
    
    # Generate available slots
    slots = []
    t = start_day
    
    while t + dur <= end_day and len(slots) < count:
        # Skip lunch break
        if lunch_start <= t < lunch_end:
            t = lunch_end
            continue
        
        end_t = t + dur
        
        # Check for overlaps with existing bookings
        overlaps = False
        for b0, b1 in booked_ranges:
            if t < b1 and end_t > b0:
                overlaps = True
                break
        
        if not overlaps:
            # Format time for display (12-hour format for India)
            formatted_time = t.strftime("%I:%M %p")
            formatted_date = t.strftime("%B %d, %Y")
            
            slots.append({
                "start_iso": t.isoformat(),
                "time": formatted_time,
                "date": formatted_date,
                "full_display": f"{formatted_date} at {formatted_time}"
            })
        
        t = t + step
    
    return slots

def check_slot_available(start_iso: str, service: str = "haircut") -> bool:
    """
    Check if a specific time slot is available
    
    Args:
        start_iso: ISO format start time
        service: Service type
    
    Returns:
        True if slot is available, False otherwise
    """
    rules = get_rules()
    zone = tz.gettz(rules.timezone)
    
    start = isoparse(start_iso).astimezone(zone)
    duration_minutes = get_service_duration(service)
    end = start + timedelta(minutes=duration_minutes)
    
    # Check if within business hours
    sh, sm = _hm_to_time(rules.day_start)
    eh, em = _hm_to_time(rules.day_end)
    
    day_start = start.replace(hour=sh, minute=sm, second=0, microsecond=0)
    day_end = start.replace(hour=eh, minute=em, second=0, microsecond=0)
    
    if start < day_start or end > day_end:
        return False
    
    # Check for conflicts
    existing = get_appointments_between(start.isoformat(), end.isoformat())
    return len(existing) == 0