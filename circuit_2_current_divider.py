import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

from circuit_helpers import (
    get_float_input,
    parallel_resistance,
    print_header,
    save_and_show_figure,
)


def calculate_current_divider(i_total, r1, r2):
    i1 = i_total * (r2 / (r1 + r2))
    i2 = i_total * (r1 / (r1 + r2))
    v_node = i1 * r1
    return {"i1": i1, "i2": i2, "v_node": v_node}


def draw_current_divider(ax, i_total, r1, r2):
    ax.set_title("Circuit 2: Current Divider", fontsize=11, fontweight="bold")
    with schemdraw.Drawing(canvas=ax, show=False) as d:
        d.config(fontsize=10)
        d += elm.SourceI().up().label(f"I = {i_total*1000:.1f} mA")
        d += elm.Line().right().length(2)
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label(f"R1 = {r1:.0f} Ω")
        d += elm.Dot()
        d += elm.Line().left().length(2)
        d.pop()
        d += elm.Line().right().length(2)
        d += elm.Resistor().down().label(f"R2 = {r2:.0f} Ω")
        d += elm.Line().left().length(2)
    ax.axis("off")


def plot_current_divider(i_total, r1, r2, results):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    fig.suptitle("Circuit 2: Current Divider Rule", fontsize=14, fontweight="bold")

    draw_current_divider(axes[0], i_total, r1, r2)

    r2_sweep = np.linspace(max(10.0, r1 * 0.1), max(r1 * 5.0, r2 * 1.5), 100)
    i1_sweep_ma = (i_total * (r2_sweep / (r1 + r2_sweep))) * 1000.0
    i2_sweep_ma = (i_total * (r1 / (r1 + r2_sweep))) * 1000.0

    axes[1].plot(r2_sweep, i1_sweep_ma, label="I1 (through R1)", linewidth=2)
    axes[1].plot(r2_sweep, i2_sweep_ma, label="I2 (through R2)", linewidth=2)
    axes[1].scatter([r2, r2], [results["i1"] * 1000, results["i2"] * 1000], color="red", zorder=5)
    axes[1].set_title("Branch Currents vs. R2")
    axes[1].set_xlabel("Resistance R2 (Ω)")
    axes[1].set_ylabel("Current (mA)")
    axes[1].grid(True, linestyle="--", alpha=0.5)
    axes[1].legend(fontsize=8)

    i_sweep = np.linspace(0, i_total * 2.0, 100)
    r_eq = parallel_resistance(r1, r2)
    v_sweep = i_sweep * r_eq
    axes[2].plot(i_sweep * 1000.0, v_sweep, color="purple", linewidth=2, label="Parallel Voltage V")
    axes[2].scatter([i_total * 1000.0], [results["v_node"]], color="red", zorder=5)
    axes[2].set_title("Node Voltage vs. Total Current")
    axes[2].set_xlabel("Total Current I (mA)")
    axes[2].set_ylabel("Voltage V (V)")
    axes[2].grid(True, linestyle="--", alpha=0.5)
    axes[2].legend(fontsize=8)

    save_and_show_figure(fig, "circuit_2_current_divider.png")


def run_current_divider():
    print_header("Circuit 2: Current Divider Rule")
    i_ma = get_float_input("Total Input Current I (mA)", 30.0)
    i_total = i_ma / 1000.0
    r1 = get_float_input("Resistor R1 (Ohms)", 1000.0)
    r2 = get_float_input("Resistor R2 (Ohms)", 2000.0)

    res = calculate_current_divider(i_total, r1, r2)

    print("\nCalculations:")
    print(f"Branch Current I1 = I * R2 / (R1 + R2) = {res['i1']*1000:.3f} mA")
    print(f"Branch Current I2 = I * R1 / (R1 + R2) = {res['i2']*1000:.3f} mA")
    print(f"KCL Check (I1 + I2) = {(res['i1'] + res['i2'])*1000:.3f} mA")
    print(f"Parallel Voltage V = I1 * R1 = {res['v_node']:.3f} V")

    plot_current_divider(i_total, r1, r2, res)


if __name__ == "__main__":
    run_current_divider()
