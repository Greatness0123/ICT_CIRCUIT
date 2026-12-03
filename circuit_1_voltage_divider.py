import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

from circuit_helpers import get_float_input, print_header, save_and_show_figure


def calculate_voltage_divider(v_in, r1, r2):
    r_total = r1 + r2
    current = v_in / r_total
    v_r1 = current * r1
    v_out = v_in * (r2 / r_total)
    return {
        "r_total": r_total,
        "current": current,
        "v_r1": v_r1,
        "v_out": v_out,
    }


def draw_voltage_divider(ax, v_in, r1, r2, v_out):
    ax.set_title("Circuit 1: Voltage Divider", fontsize=11, fontweight="bold")
    with schemdraw.Drawing(canvas=ax, show=False) as d:
        d.config(fontsize=10)
        d += elm.SourceV().up().label(f"V = {v_in:.1f} V")
        d += elm.Resistor().right().label(f"R1 = {r1:.0f} Ω")
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label(f"R2 = {r2:.0f} Ω")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Dot(open=True).label(f"Vo = {v_out:.2f} V", loc="right")
    ax.axis("off")


def plot_voltage_divider(v_in, r1, r2, results):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    fig.suptitle("Circuit 1: Voltage Divider Rule", fontsize=14, fontweight="bold")

    draw_voltage_divider(axes[0], v_in, r1, r2, results["v_out"])

    v_sweep = np.linspace(0, max(24.0, v_in * 1.5), 100)
    v_out_sweep = v_sweep * (r2 / (r1 + r2))
    v_r1_sweep = v_sweep * (r1 / (r1 + r2))
    i_sweep_ma = (v_sweep / (r1 + r2)) * 1000.0

    axes[1].plot(v_sweep, v_out_sweep, label="Output Voltage (Vo across R2)", linewidth=2)
    axes[1].plot(v_sweep, v_r1_sweep, "--", label="Drop across R1 (VR1)", linewidth=2)
    axes[1].scatter([v_in], [results["v_out"]], color="red", zorder=5, label=f"Chosen V={v_in}V")
    axes[1].set_title("Voltage vs. Input Voltage")
    axes[1].set_xlabel("Input Voltage V (V)")
    axes[1].set_ylabel("Voltage (V)")
    axes[1].grid(True, linestyle="--", alpha=0.5)
    axes[1].legend(fontsize=8)

    axes[2].plot(v_sweep, i_sweep_ma, color="green", linewidth=2, label="Total Current I")
    axes[2].scatter([v_in], [results["current"] * 1000.0], color="red", zorder=5)
    axes[2].set_title("Current vs. Input Voltage")
    axes[2].set_xlabel("Input Voltage V (V)")
    axes[2].set_ylabel("Current I (mA)")
    axes[2].grid(True, linestyle="--", alpha=0.5)
    axes[2].legend(fontsize=8)

    save_and_show_figure(fig, "circuit_1_voltage_divider.png")


def run_voltage_divider():
    print_header("Circuit 1: Voltage Divider Rule")
    v_in = get_float_input("Input Voltage V (Volts)", 12.0, allow_zero=True)
    r1 = get_float_input("Resistor R1 (Ohms)", 1000.0)
    r2 = get_float_input("Resistor R2 (Ohms)", 2000.0)

    res = calculate_voltage_divider(v_in, r1, r2)

    print("\nCalculations:")
    print(f"Total Resistance: R_total = R1 + R2 = {r1:.2f} + {r2:.2f} = {res['r_total']:.2f} Ω")
    print(f"Circuit Current:  I = V / (R1 + R2) = {res['current']*1000:.3f} mA")
    print(f"Voltage on R1:    VR1 = I * R1 = {res['v_r1']:.3f} V")
    print(f"Output Voltage:   Vo = V * R2 / (R1 + R2) = {res['v_out']:.3f} V")

    plot_voltage_divider(v_in, r1, r2, res)


if __name__ == "__main__":
    run_voltage_divider()
