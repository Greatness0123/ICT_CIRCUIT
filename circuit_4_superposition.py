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


def calculate_superposition(v1, v2, r1, r2, r3):
    r2_par_r3 = parallel_resistance(r2, r3)
    r1_par_r2 = parallel_resistance(r1, r2)

    v_out1 = v1 * (r2_par_r3 / (r1 + r2_par_r3))
    v_out2 = v2 * (r1_par_r2 / (r3 + r1_par_r2))
    v_total = v_out1 + v_out2

    i_r1 = (v1 - v_total) / r1
    i_r3 = (v2 - v_total) / r3
    i_r2 = v_total / r2
    return {
        "v_out1": v_out1,
        "v_out2": v_out2,
        "v_total": v_total,
        "i_r1": i_r1,
        "i_r2": i_r2,
        "i_r3": i_r3,
    }


def draw_superposition(ax, v1, v2, r1, r2, r3):
    ax.set_title("Circuit 4: Superposition", fontsize=11, fontweight="bold")
    with schemdraw.Drawing(canvas=ax, show=False) as d:
        d.config(fontsize=9)
        d += elm.Ground()
        d += elm.SourceV().up().label(f"V1={v1:.1f}V")
        d += elm.Resistor().right().label(f"R1={r1:.0f}Ω")
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label(f"R3={r3:.0f}Ω")
        d += elm.SourceV().down().reverse().label(f"V2={v2:.1f}V")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.5)
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label(f"R2={r2:.0f}Ω")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Dot(open=True).label("Vo", loc="right")
    ax.axis("off")


def plot_superposition(v1, v2, r1, r2, r3, results):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    fig.suptitle("Circuit 4: Superposition Theorem", fontsize=14, fontweight="bold")

    draw_superposition(axes[0], v1, v2, r1, r2, r3)

    span = max(10.0, abs(v1) * 1.5)
    v1_sweep = np.linspace(-span, span, 100)
    r2_par_r3 = parallel_resistance(r2, r3)
    v_out1_sweep = v1_sweep * (r2_par_r3 / (r1 + r2_par_r3))
    v_out2_const = np.full_like(v1_sweep, results["v_out2"])
    v_total_sweep = v_out1_sweep + v_out2_const

    axes[1].plot(v1_sweep, v_out1_sweep, "--", label="Vout1 (V1 only)")
    axes[1].plot(v1_sweep, v_out2_const, ":", label="Vout2 (V2 only)")
    axes[1].plot(v1_sweep, v_total_sweep, linewidth=2.5, label="Total Vo = Vout1 + Vout2")
    axes[1].scatter([v1], [results["v_total"]], color="red", zorder=5)
    axes[1].set_title("Superposition Output Voltage vs. V1")
    axes[1].set_xlabel("Source Voltage V1 (V)")
    axes[1].set_ylabel("Voltage (V)")
    axes[1].grid(True, linestyle="--", alpha=0.5)
    axes[1].legend(fontsize=8)

    i_r1_ma = ((v1_sweep - v_total_sweep) / r1) * 1000.0
    i_r2_ma = (v_total_sweep / r2) * 1000.0
    i_r3_ma = ((v2 - v_total_sweep) / r3) * 1000.0

    axes[2].plot(v1_sweep, i_r1_ma, label="I_R1 (from V1)")
    axes[2].plot(v1_sweep, i_r3_ma, label="I_R3 (from V2)")
    axes[2].plot(v1_sweep, i_r2_ma, label="I_R2 (to GND)", linewidth=2)
    axes[2].set_title("Branch Currents vs. V1")
    axes[2].set_xlabel("Source Voltage V1 (V)")
    axes[2].set_ylabel("Current (mA)")
    axes[2].grid(True, linestyle="--", alpha=0.5)
    axes[2].legend(fontsize=8)

    save_and_show_figure(fig, "circuit_4_superposition.png")


def run_superposition():
    print_header("Circuit 4: Superposition Theorem")
    v1 = get_float_input("Voltage Source V1 (Volts)", 10.0, allow_zero=True, allow_negative=True)
    v2 = get_float_input("Voltage Source V2 (Volts)", 5.0, allow_zero=True, allow_negative=True)
    r1 = get_float_input("Resistor R1 (Ohms)", 1000.0)
    r2 = get_float_input("Resistor R2 (Ohms)", 2000.0)
    r3 = get_float_input("Resistor R3 (Ohms)", 1000.0)

    res = calculate_superposition(v1, v2, r1, r2, r3)

    print("\nCalculations:")
    print(f"With V2 grounded: Vout1 = {res['v_out1']:.3f} V")
    print(f"With V1 grounded: Vout2 = {res['v_out2']:.3f} V")
    print(f"Total Output:     Vo = Vout1 + Vout2 = {res['v_total']:.3f} V")
    print(f"Branch Currents:  I_R1 = {res['i_r1']*1000:.3f} mA, "
          f"I_R3 = {res['i_r3']*1000:.3f} mA, I_R2 = {res['i_r2']*1000:.3f} mA")

    plot_superposition(v1, v2, r1, r2, r3, res)


if __name__ == "__main__":
    run_superposition()
