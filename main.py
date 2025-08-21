import phonenumbers
from phonenumbers import geocoder,carrier,timezone
import time,random

def start_phone_trace(target):
    print(f"[+] PhoneTracer v2.1 - OSINT")
    print(f"[*] Target:{target}")
    print(f"[*] Initiating trace...")

    delay = random.uniform(1,3)
    print(f"[*] Please wait {delay:.1f} seconds...")
    try:
        p = phonenumbers.parse(target, "BD")
        location = geocoder.description_for_number(p, "en")
        sim_carrier = carrier.name_for_number(p, "en")
        tz = timezone.time_zones_for_number(p)

        print(f"[+] Location: {location}")
        print(f"[+] Carrier: {sim_carrier if sim_carrier else 'Unknown'}")
        print(f"[+] Timezones:{','.join(tz) if tz else 'N/A'} ")
        print(f"[+] Trace complete")
    except Exception as e:
        print(f"[!] Error:{e}")

phonenum = input("Enter a phone number with country code: ")
start_phone_trace(phonenum)