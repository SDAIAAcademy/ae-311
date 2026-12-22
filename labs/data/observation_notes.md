# Observation notes: one shift on the leak line and one morning in the field office

Written by the AI engineer while sitting beside the people who do the work. Synthetic.

1. A customer reports a leak by phone, by text or voice note in a messaging app, or through the utility's app form.
2. A call-centre agent finds the customer's account in the customer system. The app form skips this step.
3. The agent opens a ticket in the work-order system: a category from a list in formal Arabic, a severity
   (low, medium, high) and one free-text box for the location. Choosing high pages the supervisor.
4. Voice notes are not handled as they arrive. The agent on shift listens to them and types them up at the end
   of the shift.
5. Every report becomes its own ticket. The agent can search open tickets by account number, not by street.
6. The next morning the field supervisor reads the new tickets, calls customers back for about 90 minutes,
   drops the tickets he can show are duplicates, not leaks or on the owner's side of the meter, and changes
   the priority of some. At night there is no supervisor.
7. The supervisor sends crews by severity first, then by the age of the ticket.
8. A crew drives to the location. It repairs the leak, or finds nothing to repair: the leak was already fixed,
   the place cannot be found, or the leak is on the owner's side of the meter.
9. The crew fills a paper form. An office clerk closes the ticket the next day, and the customer gets a text
   message that the ticket is closed.

Counts for the four weeks are in `reports.csv` (1200 reports, 861 crew trips).
