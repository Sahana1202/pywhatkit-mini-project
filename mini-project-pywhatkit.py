import pywhatkit as pwk
import time

# Customer list
customers = [
    {
        "name": "ruba",
        "phone": "+917810092285",
        "product": "250gm Brownie Order"
    },
    {
        "name": "sowmi",
        "phone": "+916383244589",
        "product": "Brownie Birthday Cake Order"
    },
    {
        "name": "tani",
        "phone": "+919566055093",
        "product": "250gm Brownie Order"
    }
]

# Function to send follow-up
def send_followup(phone, name, product, hour, minute):
    message = "Hello " + name + ",\n\n" + \
              "Thank you for ordering " + product + " from us 😊\n" + \
              "Please share your feedback.\n\n" + \
              "- Nihaa Brownies"

    pwk.sendwhatmsg(phone, message, hour, minute)
    print("Follow-up scheduled for " + name)

# Main execution
if __name__ == "__main__":
    hour = int(input("Enter hour (24 format): "))
    minute = int(input("Enter starting minute: "))

    for customer in customers:
        send_followup(
            customer["phone"],
            customer["name"],
            customer["product"],
            hour,
            minute
        )
        minute += 1   # 1 minute gap
        time.sleep(5) # small delay

    print("\nAll follow-up messages scheduled successfully!")
    print("Make sure WhatsApp Web is logged in.")