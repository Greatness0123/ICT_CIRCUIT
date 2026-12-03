import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

from circuit_helpers import parallel_resistance, print_header, save_and_show_figure


def calculate_transistor_amplifier():
    v_cc = 12.0
    i_c = 0.010
    beta = 100.0
    v_c = 8.0
    v_ce = 4.0
    v_e = 4.0
    v_b = 4.6
    r1 = 8000.0
    r2 = 11200.0
    gain = 4.0
    v_out_pp = 4.0

    r_c = (v_cc - v_c) / i_c
    r_e = v_e / i_c
    i_b = i_c / beta
    r_th_actual = parallel_resistance(r1, r2)
    v_th = v_cc * (r2 / (r1 + r2))
    r_e1 = r_c / gain
    r_e2 = r_e - r_e1
    v_in_amp = (v_out_pp / 2.0) / gain

    return {
        "v_cc": v_cc,
        "i_c": i_c,
        "beta": beta,
        "v_c": v_c,
        "v_ce": v_ce,
        "v_e": v_e,
        "v_b": v_b,
        "r1": r1,
        "r2": r2,
        "r_c": r_c,
        "r_e": r_e,
        "r_e1": r_e1,
        "r_e2": r_e2,
        "i_b": i_b,
        "r_th_actual": r_th_actual,
        "v_th": v_th,
        "gain": gain,
        "v_out_pp": v_out_pp,
        "v_in_amp": v_in_amp,
    }


def draw_transistor_amplifier(ax, res):
    ax.set_title("Circuit 6: Transistor Amplifier", fontsize=10, fontweight="bold")
    with schemdraw.Drawing(canvas=ax, show=False) as d:
        d.config(fontsize=8)
        q1 = elm.BjtNpn(circle=True)
        d += q1
        d += elm.Resistor().up().at(q1.collector).label(f"RC={res['r_c']:.0f}Ω")
        d += elm.Vdd().label("12V")
        d += elm.Line().right().at(q1.collector).length(1.0)
        d += elm.Dot(open=True).label("VOUT", loc="right")

        d += elm.Resistor().down().at(q1.emitter).label(f"RE1={res['r_e1']:.0f}Ω")
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label(f"RE2={res['r_e2']:.0f}Ω")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Capacitor().down().label("CE\n1000µF", loc="bottom")
        d += elm.Ground()

        d += elm.Dot().at(q1.base)
        d.push()
        d += elm.Resistor().up().label(f"R1={res['r1']/1000:.0f}kΩ")
        d += elm.Vdd().label("12V")
        d.pop()
        d.push()
        d += elm.Resistor().down().label(f"R2={res['r2']/1000:.1f}kΩ")
        d += elm.Ground()
        d.pop()
        d += elm.Capacitor().left().label("CIN=10µF")
        d += elm.Dot(open=True).label("VIN", loc="left")
    ax.axis("off")


def plot_transistor_amplifier(res):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    fig.suptitle("Circuit 6: Transistor Amplifier (Gain = 4, Swing = 4 Vpp)", fontsize=14, fontweight="bold")

    draw_transistor_amplifier(axes[0], res)

    t_ms = np.linspace(0, 2.0, 300)
    omega = 2 * np.pi * 1.0
    v_in_ac = res["v_in_amp"] * np.sin(omega * t_ms)
    v_out_total = res["v_c"] - (res["gain"] * v_in_ac)
    i_c_total_ma = ((res["v_cc"] - v_out_total) / res["r_c"]) * 1000.0

    axes[1].plot(t_ms, v_out_total, linewidth=2.5, label="Vout (Collector: 8V ± 2V)")
    axes[1].plot(t_ms, v_in_ac, "--", linewidth=2, label="Vin (AC Input: ±0.5V)")
    axes[1].axhline(res["v_c"], color="gray", linestyle=":", label="DC Bias VC = 8 V")
    axes[1].set_title("Input & Amplified Output Voltage")
    axes[1].set_xlabel("Time (ms)")
    axes[1].set_ylabel("Voltage (V)")
    axes[1].grid(True, linestyle="--", alpha=0.5)
    axes[1].legend(fontsize=8)

    axes[2].plot(t_ms, i_c_total_ma, color="green", linewidth=2.5, label="Collector Current Ic (mA)")
    axes[2].axhline(res["i_c"] * 1000.0, color="gray", linestyle=":", label="Q-Point IC = 10 mA")
    axes[2].set_title("Collector Current Swing")
    axes[2].set_xlabel("Time (ms)")
    axes[2].set_ylabel("Current Ic (mA)")
    axes[2].grid(True, linestyle="--", alpha=0.5)
    axes[2].legend(fontsize=8)

    save_and_show_figure(fig, "circuit_6_transistor_amplifier.png")


def run_transistor_amplifier():
    print_header("Circuit 6: Transistor Amplifier")
    res = calculate_transistor_amplifier()

    print("Using values from PDF (VCC = 12 V, IC = 10 mA, beta = 100, Gain = 4):")
    print(f"Collector Resistor:  RC = (12 - 8) / 10 mA = {res['r_c']:.1f} Ω")
    print(f"Total Emitter R:     RE = VE / IC = 4 / 10 mA = {res['r_e']:.1f} Ω")
    print(f"Base Current:        IB = IC / beta = {res['i_b']*1000:.2f} mA")
    print("Base Bias Resistors: R1 = 8 kΩ, R2 = 11.2 kΩ")
    print(f"Unbypassed RE1:      RE1 = RC / Gain = 400 / 4 = {res['r_e1']:.1f} Ω")
    print(f"Bypassed RE2:        RE2 = RE - RE1 = 400 - 100 = {res['r_e2']:.1f} Ω")
    print(f"AC Input for 4Vpp:   Vin = ±{res['v_in_amp']:.2f} V (1.0 Vpp)")

    plot_transistor_amplifier(res)


if __name__ == "__main__":
    run_transistor_amplifier()
