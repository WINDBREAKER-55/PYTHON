#Use datetime module to print current date and time.
from datetime import datetime

# Get current date and time
now = datetime.now()

# Print in default format
print("Current date and time:", now)

# Print in formatted style: day/month/year hour:minute:second
formatted_now = now.strftime("%d/%m/%Y %H:%M:%S")
print("Formatted date and time:", formatted_now)
