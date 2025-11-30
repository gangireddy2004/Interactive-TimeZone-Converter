import re
from datetime import datetime
import pytz
from time_utils import get_time_in_zone, convert_time

def process_query(message):
    message = message.lower()
    
    # Pattern for "time in [City/Zone]"
    match_time_in = re.search(r'time in ([a-zA-Z/_ ]+)', message)
    if match_time_in:
        location = match_time_in.group(1).strip()
        # Try to find a matching timezone
        found_tz = find_timezone(location)
        if found_tz:
            return f"The current time in {found_tz} is {get_time_in_zone(found_tz)}."
        else:
            return f"I couldn't find a timezone for '{location}'. Please try a standard timezone name like 'Europe/London'."

    # Pattern for "convert [time] [zone] to [zone]" - simplified
    # This is a bit complex for regex alone, so we'll do a basic version
    # "convert 5pm est to pst"
    
    if "hello" in message or "hi" in message:
        return "Hello! I am your Time Zone Assistant. Ask me about current times around the world or to convert times for you."

    return "I'm not sure how to help with that yet. Try asking 'What is the time in Tokyo?' or use the converter tool on the left."

def find_timezone(query):
    # Simple fuzzy search
    query = query.replace(" ", "_")
    for tz in pytz.all_timezones:
        if query.lower() in tz.lower():
            return tz
    return None
