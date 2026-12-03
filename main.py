from circuit_1_voltage_divider import run_voltage_divider
from circuit_2_current_divider import run_current_divider
from circuit_3_thevenin import run_thevenin
from circuit_4_superposition import run_superposition
from circuit_5_saturated_transistor import run_saturated_transistor
from circuit_6_transistor_amplifier import run_transistor_amplifier


def show_menu():
    print("\nSLAA067 Basic Electronic Circuits")
    print("1. Voltage Divider Rule          (User Input)")
    print("2. Current Divider Rule          (User Input)")
    print("3. Thevenin's Theorem            (User Input)")
    print("4. Superposition                 (User Input)")
    print("5. Saturated Transistor Circuit  (PDF Values)")
    print("6. Transistor Amplifier          (PDF Values)")
    print("7. Run ALL 6 Circuits")
    print("0. Exit")


def run_all_circuits():
    run_voltage_divider()
    run_current_divider()
    run_thevenin()
    run_superposition()
    run_saturated_transistor()
    run_transistor_amplifier()


def main():
    actions = {
        "1": run_voltage_divider,
        "2": run_current_divider,
        "3": run_thevenin,
        "4": run_superposition,
        "5": run_saturated_transistor,
        "6": run_transistor_amplifier,
        "7": run_all_circuits,
    }

    while True:
        show_menu()
        choice = input("Select an option (0-7): ").strip()
        if choice == "0":
            print("\nGoodbye! Your saved slide images are in the output/ folder.")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice. Please enter a number from 0 to 7.")


if __name__ == "__main__":
    main()
