import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

from circuit_helpers import print_header, save_and_show_figure


def calculate_saturated_transistor():
    v_cc = 12.0
    beta = 50.0
    v_be = 0.6
    v_out_off_min = 10.0
    i_out_off = 0.001
    i_sink = 0.010

    r_c = (v_cc - v_out_off_min) / i_out_off
    i_c_sat = (v_cc / r_c) + i_sink
    i_b_min = i_c_sat / beta
    r_b = ((v_cc - v_be) * beta) / i_c_sat

    return {
        "v_cc": v_cc,
        "beta": beta,
        "v_be": v_be,
        "r_c": r_c,
        "r_b": r_b,
        "i_c_sat": i_c_sat,
        "i_b_min": i_b_min,
        "i_sink": i_sink,
    }


def draw_saturated_transistor(ax, res):
    ax.set_title("Circuit 5: Saturated Transistor", fontsize=10, fontweight="bold")
    with schemdraw.Drawing(canvas=ax, show=False) as d:
        d.config(fontsize=9)
        q1 = elm.BjtNpn(circle=True).label("β=50", loc="right")
        d += q1
        d += elm.Resistor().left().at(q1.base).label(f"RB={res['r_b']/1000:.1f}kΩ")
        d += elm.Dot(open=True).label("VIN", loc="left")
        d += elm.Resistor().up().at(q1.collector).label(f"RC={res['r_c']/1000:.0f}kΩ")
        d += elm.Vdd().label("12 V")
        d += elm.Line().right().at(q1.collector).length(1.2)
        d += elm.Dot(open=True).label("VOUT", loc="right")
        d += elm.Ground().at(q1.emitter)
    ax.axis("off")


def plot_saturated_transistor(res):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    fig.suptitle("Circuit 5: Saturated Transistor Circuit", fontsize=14, fontweight="bold")

    draw_saturated_transistor(axes[0], res)

    v_in = np.linspace(0, 12.0, 200)
    i_b = np.maximum(0.0, (v_in - res["v_be"]) / res["r_b"])
    i_c_no_load_max = (res["v_cc"] - 0.2) / res["r_c"]
    i_c = np.minimum(res["beta"] * i_b, i_c_no_load_max)
    v_out = np.maximum(0.2, res["v_cc"] - i_c * res["r_c"])

    axes[1].plot(v_in, v_out, linewidth=2.5, label="VOUT (Collector Voltage)")
    axes[1].axhline(0.4, color="red", linestyle="--", label="Sat limit (0.4 V)")
    axes[1].axhline(10.0, color="green", linestyle=":", label="OFF min (10 V)")
    axes[1].set_title("Switching Transfer Curve (Vout vs. Vin)")
    axes[1].set_xlabel("Input Voltage Vin (V)")
    axes[1].set_ylabel("Output Voltage Vout (V)")
    axes[1].grid(True, linestyle="--", alpha=0.5)
    axes[1].legend(fontsize=8)

    axes[2].plot(v_in, i_c * 1000.0, linewidth=2, label="Collector Current Ic (mA)")
    axes[2].plot(v_in, i_b * 1000.0, "--", linewidth=2, label="Base Current Ib (mA)")
    axes[2].set_title("Transistor Currents vs. Vin")
    axes[2].set_xlabel("Input Voltage Vin (V)")
    axes[2].set_ylabel("Current (mA)")
    axes[2].grid(True, linestyle="--", alpha=0.5)
    axes[2].legend(fontsize=8)

    save_and_show_figure(fig, "circuit_5_saturated_transistor.png")


def run_saturated_transistor():
    print_header("Circuit 5: Saturated Transistor Circuit")
    res = calculate_saturated_transistor()

    print("Using values from PDF (VCC = 12 V, beta = 50, VBE = 0.6 V):")
    print(f"Collector Resistor: RC <= (12 - 10) / 1 mA = {res['r_c']/1000:.2f} kΩ")
    print(f"Collector Current:  IC = (12 / RC) + IL = {res['i_c_sat']*1000:.2f} mA")
    print(f"Min Base Current:   IB = IC / beta = {res['i_b_min']*1000:.3f} mA")
    print(f"Base Resistor:      RB <= (12 - 0.6)*50 / 16 mA = {res['r_b']/1000:.2f} kΩ")

    plot_saturated_transistor(res)


if __name__ == "__main__":
    run_saturated_transistor()
