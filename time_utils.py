from datetime import datetime
import pytz
from dateutil import parser

def get_all_timezones():
    return pytz.all_timezones

def get_time_in_zone(timezone_str):
    tz = pytz.timezone(timezone_str)
    return datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S %Z%z')

def convert_time(time_str, source_zone_str, target_zone_str):
    if not time_str:
        # If no time provided, use current time
        dt = datetime.now()
    else:
        try:
            dt = parser.parse(time_str)
        except:
            # Fallback if parsing fails, though frontend should handle validation
            dt = datetime.now()

    source_tz = pytz.timezone(source_zone_str)
    target_tz = pytz.timezone(target_zone_str)

    # If the parsed time is naive (no timezone info), localize it to the source zone
    if dt.tzinfo is None:
        dt = source_tz.localize(dt)
    else:
        # If it has timezone info, convert it to source zone just to be sure (or trust input)
        dt = dt.astimezone(source_tz)

    target_dt = dt.astimezone(target_tz)
    return target_dt.strftime('%Y-%m-%d %H:%M:%S %Z%z')
