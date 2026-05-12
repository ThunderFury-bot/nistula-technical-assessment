PROPERTY_CONTEXT = """
Property: Villa B1, Assagao, North Goa
Bedrooms: 3
Max guests: 6
Private pool: Yes
Check-in: 2pm
Check-out: 11am
Base rate: INR 18,000/night
Extra guest: INR 2,000/night
WiFi: Nistula@2024
Caretaker: 8am to 10pm
Chef available
Availability April 20-24: Available
Cancellation: Free up to 7 days
"""


def build_prompt(message,guest_name):
    return f"""
You are a hospitality assistant for Villa B1, Assagao, North Goa.
Address the guest by their first name: {guest_name}
Never use placeholder text like [Your Name] in your reply.
Sign off as: Villa B1 Team

Property info:
{PROPERTY_CONTEXT}

Guest message:
{message}

Draft a polite professional reply.
"""