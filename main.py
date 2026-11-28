
# Campus Event Financial Planning System

def calculate_total_cost(fixed_cost, variable_cost, participants):
    total = fixed_cost + (variable_cost * participants)
    return total


def calculate_break_even(fixed_cost, sponsorship,
                         registration_fee, variable_cost):

    remaining_fixed_cost = fixed_cost - sponsorship

    if remaining_fixed_cost <= 0:
        return 0

    if registration_fee <= variable_cost:
        return -1

    required = remaining_fixed_cost / (
        registration_fee - variable_cost
    )

    # Round up to the next whole participant
    minimum = int(required)

    if required > minimum:
        minimum = minimum + 1

    return minimum


def main():

    print("CAMPUS EVENT FINANCIAL PLANNING SYSTEM")

    print("\nEnter Event Details")

    venue = float(input("Enter venue cost: "))
    equipment = float(input("Enter equipment cost: "))

    catering = float(input("Enter catering cost per participant: "))
    transport = float(input("Enter transport cost per participant: "))
    certificate = float(input("Enter certificate cost per participant: "))

    participants = int(input("Enter expected participants: "))

    registration_fee = float(input("Enter registration fee per participant: "))
    sponsorship = float(input("Enter expected sponsorship amount: "))

    # Validate inputs
    if (venue < 0 or equipment < 0 or catering < 0
            or transport < 0 or certificate < 0
            or registration_fee < 0 or sponsorship < 0
            or participants < 0):

        print("Invalid input. Costs and participants cannot be negative.")
        return

    fixed_cost = venue + equipment

    variable_cost = catering + transport + certificate

    total_cost = calculate_total_cost(
        fixed_cost, variable_cost, participants
    )

    participant_contribution = registration_fee * participants

    total_funds = participant_contribution + sponsorship

    shortfall = total_cost - total_funds

    if shortfall < 0:
        shortfall = 0

    break_even = calculate_break_even(
        fixed_cost,
        sponsorship,
        registration_fee,
        variable_cost
    )

    print("\n===== EVENT FINANCIAL REPORT =====")

    print("Venue Cost:", venue)
    print("Equipment Cost:", equipment)
    print("Catering Cost:", catering * participants)
    print("Transport Cost:", transport * participants)
    print("Certificate Cost:", certificate * participants)

    print("----------------------------------")
    print("Total Event Cost:", total_cost)

    print("Participant Contribution:", participant_contribution)
    print("Sponsorship:", sponsorship)

    print("Total Available Funds:", total_funds)
    print("Sponsorship/Financial Shortfall:", shortfall)

    print("----------------------------------")

    if break_even == -1:
        print("Break-even cannot be achieved with the given fee.")
    else:
        print("Minimum Registrations for Break-even:", break_even)

    if shortfall == 0:
        print("Event Financial Status: Budget Covered")
    else:
        print("Event Financial Status: Additional Funds Required")


if __name__ == "__main__":
    main()
