from dataclasses import dataclass
@dataclass
class BookingSummary:
    passenger_name: str
    age: int
    destination: str
    travel_class: str
    loyalty_member: bool
    checked_bags: int
    travel_insurance: bool
    original_ticket_price: float
    discount_amount: float
    discounted_ticket_price: float
    baggage_charges: float
    insurance_charge: float
    service_fee: float
    final_amount_payable: float
BASE_FARES = {
    "Vancouver": {"Economy": 350.00, "Business": 650.00, "First Class": 950.00},
    "Jamaica": {"Economy": 550.00, "Business": 950.00, "First Class": 1450.00},
    "London": {"Economy": 750.00, "Business": 1250.00, "First Class": 2000.00},
    "Dubai": {"Economy": 1100.00, "Business": 1800.00, "First Class": 2750.00},
}
BAG_FEE_PER_EXTRA = 45.00
INSURANCE_FEE = 75.00
SERVICE_FEE_RATE = 0.05
def prompt_non_empty(prompt_text: str) -> str:
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")
def prompt_int(prompt_text: str, min_val: int = 0, max_val: int | None = None) -> int:
    while True:
        raw = input(prompt_text).strip()
        try:
            num = int(raw)
            if num < min_val or (max_val is not None and num > max_val):
                limit_msg = f" and <= {max_val}" if max_val is not None else ""
                print(f"Please enter a whole number >= {min_val}{limit_msg}.")
                continue
            return num
        except ValueError:
            print("Invalid number. Please enter a valid integer.")
def prompt_yes_no(prompt_text: str) -> bool:
    while True:
        choice = input(prompt_text).strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'yes' or 'no' (y/n).")
def prompt_destination() -> str:
    destinations = list(BASE_FARES.keys())
    print("\nAvailable Destinations:")
    for idx, dest in enumerate(destinations, start=1):
        print(f"  {idx}. {dest}")
    while True:
        choice = input("Select destination (number or name): ").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(destinations):
                return destinations[idx - 1]
        for dest in destinations:
            if choice.lower() == dest.lower():
                return dest
        print("Invalid destination. Choose from the list above.")
def prompt_travel_class(destination: str) -> str:
    classes = list(BASE_FARES[destination].keys())
    print(f"\nTravel Classes for {destination}:")
    for idx, travel_cls in enumerate(classes, start=1):
        fare = BASE_FARES[destination][travel_cls]
        print(f"  {idx}. {travel_cls} (${fare:,.2f})")
    while True:
        choice = input("Select travel class (number or name): ").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(classes):
                return classes[idx - 1]
        for travel_cls in classes:
            if choice.lower() == travel_cls.lower() or (
                choice.lower() == "first" and travel_cls.lower() == "first class"
            ):
                return travel_cls
        print("Invalid travel class. Choose from the list above.")
def calculate_reservation(
    passenger_name: str,
    age: int,
    destination: str,
    travel_class: str,
    loyalty_member: bool,
    checked_bags: int,
    travel_insurance: bool,
) -> BookingSummary:
    original_price = BASE_FARES[destination][travel_class]
    discount_rate = 0.0
    if age < 12:
        discount_rate += 0.25
    elif age >= 65:
        discount_rate += 0.15

    if loyalty_member:
        discount_rate += 0.10
    discount_amount = round(original_price * discount_rate, 2)
    discounted_ticket_price = round(original_price - discount_amount, 2)
    chargeable_bags = max(0, checked_bags - 1)
    baggage_charges = round(chargeable_bags * BAG_FEE_PER_EXTRA, 2)
    insurance_charge = INSURANCE_FEE if travel_insurance else 0.00
    service_fee = round(discounted_ticket_price * SERVICE_FEE_RATE, 2)
    final_amount_payable = round(
        discounted_ticket_price + baggage_charges + insurance_charge + service_fee, 2
    )
    return BookingSummary(
        passenger_name=passenger_name,
        age=age,
        destination=destination,
        travel_class=travel_class,
        loyalty_member=loyalty_member,
        checked_bags=checked_bags,
        travel_insurance=travel_insurance,
        original_ticket_price=original_price,
        discount_amount=discount_amount,
        discounted_ticket_price=discounted_ticket_price,
        baggage_charges=baggage_charges,
        insurance_charge=insurance_charge,
        service_fee=service_fee,
        final_amount_payable=final_amount_payable,
    )
def print_confirmation(summary: BookingSummary) -> None:
    print("\n" + "=" * 50)
    print("           BOOKING CONFIRMATION")
    print("=" * 50)
    print(f"Passenger Name       : {summary.passenger_name}")
    print(f"Age                  : {summary.age}")
    print(f"Destination          : {summary.destination}")
    print(f"Travel Class         : {summary.travel_class}")
    print(f"Loyalty Member       : {'Yes' if summary.loyalty_member else 'No'}")
    print(f"Checked Bags         : {summary.checked_bags}")
    print(f"Travel Insurance     : {'Yes' if summary.travel_insurance else 'No'}")
    print("-" * 50)
    print(f"Original Ticket Price: ${summary.original_ticket_price:,.2f}")
    print(f"Discounts            : -${summary.discount_amount:,.2f}")
    print(f"Baggage Charges      : ${summary.baggage_charges:,.2f}")
    print(f"Travel Insurance     : ${summary.insurance_charge:,.2f}")
    print(f"Service Fee (5%)     : ${summary.service_fee:,.2f}")
    print("-" * 50)
    print(f"Final Amount Payable : ${summary.final_amount_payable:,.2f}")
    print("=" * 50 + "\n")
def run_reservation_system() -> None:
    total_reservations = 0
    total_revenue = 0.0
    print("Welcome to the Airline Reservation System.")
    while True:
        print("\n--- New Reservation ---")
        name = prompt_non_empty("Passenger full name: ")
        age = prompt_int("Passenger age: ", min_val=0, max_val=120)
        destination = prompt_destination()
        travel_class = prompt_travel_class(destination)
        loyalty_member = prompt_yes_no("Loyalty member? (yes/no): ")
        checked_bags = prompt_int("Number of checked bags: ", min_val=0, max_val=20)
        travel_insurance = prompt_yes_no("Add optional travel insurance for $75? (yes/no): ")
        summary = calculate_reservation(
            passenger_name=name,
            age=age,
            destination=destination,
            travel_class=travel_class,
            loyalty_member=loyalty_member,
            checked_bags=checked_bags,
            travel_insurance=travel_insurance,
        )
        print_confirmation(summary)
        total_reservations += 1
        total_revenue = round(total_revenue + summary.final_amount_payable, 2)
        if not prompt_yes_no("Process another reservation? (yes/no): "):
            break
    print("\n" + "*" * 50)
    print("              SESSION SUMMARY")
    print("*" * 50)
    print(f"Total Reservations   : {total_reservations}")
    print(f"Total Revenue        : ${total_revenue:,.2f}")
    print("*" * 50)
if __name__ == "__main__":
    run_reservation_system()