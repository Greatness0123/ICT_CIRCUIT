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


def calculate_thevenin(v_in, r1, r2, r3, r4):
    v_th = v_in * (r2 / (r1 + r2))
    r_th = parallel_resistance(r1, r2)
    r_series = r_th + r3 + r4
    i_load = v_th / r_series
    v_out = v_th * (r4 / r_series)
    return {
        "v_th": v_th,
        "r_th": r_th,
        "i_load": i_load,
        "v_out": v_out,
    }


def draw_thevenin(ax, v_in, r1, r2, r3, r4):
    ax.set_title("Circuit 3: Thevenin's Theorem", fontsize=11, fontweight="bold")
    with schemdraw.Drawing(canvas=ax, show=False) as d:
        d.config(fontsize=9)
        d += elm.SourceV().up().label(f"V={v_in:.1f}V")
        d += elm.Resistor().right().label(f"R1={r1:.0f}Ω")
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label(f"R2={r2:.0f}Ω")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Resistor().right().label(f"R3={r3:.0f}Ω")
        d += elm.Resistor().down().label(f"R4={r4:.0f}Ω")
        d += elm.Line().left()
    ax.axis("off")


def plot_thevenin(v_in, r1, r2, r3, r4, results):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    fig.suptitle("Circuit 3: Thevenin's Theorem", fontsize=14, fontweight="bold")

    draw_thevenin(axes[0], v_in, r1, r2, r3, r4)

    r4_sweep = np.linspace(50.0, max(5000.0, r4 * 2.0), 120)
    r_series_sweep = results["r_th"] + r3 + r4_sweep
    v_out_sweep = results["v_th"] * (r4_sweep / r_series_sweep)
    i_load_sweep_ma = (results["v_th"] / r_series_sweep) * 1000.0

    axes[1].plot(r4_sweep, v_out_sweep, linewidth=2, label="Vout across R4")
    axes[1].axhline(results["v_th"], color="gray", linestyle=":", label=f"Vth = {results['v_th']:.2f} V")
    axes[1].scatter([r4], [results["v_out"]], color="red", zorder=5)
    axes[1].set_title("Output Voltage vs. Load R4")
    axes[1].set_xlabel("Load Resistor R4 (Ω)")
    axes[1].set_ylabel("Output Voltage Vout (V)")
    axes[1].grid(True, linestyle="--", alpha=0.5)
    axes[1].legend(fontsize=8)

    axes[2].plot(r4_sweep, i_load_sweep_ma, color="green", linewidth=2, label="Load Current I2")
    axes[2].scatter([r4], [results["i_load"] * 1000.0], color="red", zorder=5)
    axes[2].set_title("Load Current vs. Load R4")
    axes[2].set_xlabel("Load Resistor R4 (Ω)")
    axes[2].set_ylabel("Load Current (mA)")
    axes[2].grid(True, linestyle="--", alpha=0.5)
    axes[2].legend(fontsize=8)

    save_and_show_figure(fig, "circuit_3_thevenin.png")


def run_thevenin():
    print_header("Circuit 3: Thevenin's Theorem")
    v_in = get_float_input("Source Voltage V (Volts)", 12.0, allow_zero=True)
    r1 = get_float_input("Resistor R1 (Ohms)", 1000.0)
    r2 = get_float_input("Resistor R2 (Ohms)", 2000.0)
    r3 = get_float_input("Series Resistor R3 (Ohms)", 1000.0)
    r4 = get_float_input("Load Resistor R4 (Ohms)", 3000.0)

    res = calculate_thevenin(v_in, r1, r2, r3, r4)

    print("\nCalculations:")
    print(f"Thevenin Voltage:    Vth = V * R2 / (R1 + R2) = {res['v_th']:.3f} V")
    print(f"Thevenin Resistance: Rth = (R1 * R2) / (R1 + R2) = {res['r_th']:.2f} Ω")
    print(f"Load Current:        I = Vth / (Rth + R3 + R4) = {res['i_load']*1000:.3f} mA")
    print(f"Output Voltage:      Vout = Vth * R4 / (Rth + R3 + R4) = {res['v_out']:.3f} V")

    plot_thevenin(v_in, r1, r2, r3, r4, res)


if __name__ == "__main__":
    run_thevenin()
