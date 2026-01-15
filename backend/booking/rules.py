"""
Business rules for Hair & Spa booking system
Timezone: IST (Asia/Kolkata)
"""
from dataclasses import dataclass, field
from typing import Set

@dataclass
class BookingRules:
    """Configuration for spa booking business rules"""
    timezone: str = "Asia/Kolkata"  # IST timezone
    work_days: Set[int] = field(default_factory=lambda: {0, 1, 2, 3, 4, 5, 6})  # Mon-Sun (0-6)
    day_start: str = "09:00"  # 9 AM
    day_end: str = "20:00"  # 8 PM
    lunch_start: str = "13:00"  # 1 PM
    lunch_end: str = "14:00"  # 2 PM
    
    # Service durations in minutes
    service_durations: dict = field(default_factory=lambda: {
        "haircut": 45,
        "hair_coloring": 120,
        "facial": 60,
        "body_massage": 90,
        "manicure": 45,
        "pedicure": 60,
        "hair_spa": 90,
        "beard_trim": 30,
        "head_massage": 30,
        "bridal_makeup": 180,
    })
    
    buffer_minutes: int = 10  # Buffer between appointments

def get_rules() -> BookingRules:
    """Get booking rules instance"""
    return BookingRules()

def get_available_services() -> list:
    """Get list of available services"""
    rules = get_rules()
    return list(rules.service_durations.keys())

def get_service_duration(service: str) -> int:
    """Get duration for a specific service"""
    rules = get_rules()
    service_lower = service.lower().replace(" ", "_")
    return rules.service_durations.get(service_lower, 60)  # Default 60 minutes