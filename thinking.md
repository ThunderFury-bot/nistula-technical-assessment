
---

## `thinking.md`

```md
# Part 3 — Thinking Questions

## Question A — Immediate Response

**AI Reply:**

Hi, I’m very sorry you’re facing this issue, especially this late at night.  
I understand how urgent this is with guests arriving in 4 hours.  
I have immediately escalated this to our emergency support team and the caretaker has been alerted right now.  
Someone will contact you within 15 minutes with an update.  
We sincerely apologize for the inconvenience.

**Why this wording?**

This response acknowledges the guest’s frustration, shows empathy, communicates urgency, and reassures immediate action to rebuild trust.

---

## Question B — System Design

After sending the AI reply, the platform should:

1. Classify the message as **complaint**
2. Set action to **escalate**
3. Immediately notify:
   - caretaker
   - operations manager
   - emergency support team
4. Create an incident ticket with high priority
5. Log the complaint in the database
6. Start a 30-minute escalation timer
7. If no human responds within 30 minutes:
   - send automatic reminder
   - escalate to senior manager

This ensures no urgent guest issue is missed.

---

## Question C — Learning

Since this is the third hot-water complaint in two months:

1. Detect repeated issue pattern automatically
2. Flag Villa B1 as high-risk on internal dashboard
3. Trigger mandatory maintenance inspection
4. Alert operations team and property manager
5. Build predictive maintenance alerts using complaint history
6. Schedule proactive equipment servicing to prevent recurrence

This turns guest complaints into operational learning and helps prevent a fourth failure.