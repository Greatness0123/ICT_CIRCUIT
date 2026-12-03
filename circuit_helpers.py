import os
import matplotlib.pyplot as plt


def print_header(title):
    print(f"\n--- {title} ---")


def get_float_input(prompt_text, default_value, allow_zero=False, allow_negative=False):
    while True:
        raw = input(f"{prompt_text} (press Enter for {default_value}): ").strip()
        if raw == "":
            return float(default_value)
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not allow_negative and value < 0:
            print("Value cannot be negative.")
            continue
        if not allow_zero and value == 0:
            print("Value cannot be zero.")
            continue
        return value


def parallel_resistance(r_a, r_b):
    return (r_a * r_b) / (r_a + r_b)


def save_and_show_figure(fig, filename):
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)
    save_path = os.path.join(output_dir, filename)

    fig.tight_layout()
    fig.savefig(save_path, dpi=200, bbox_inches="tight")
    print(f"\nSaved image to: {save_path}")
    plt.show()
