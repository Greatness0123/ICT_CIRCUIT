# How Each File Works (Plain-English Guide for Presentation)

This project models the 6 basic electronic circuits from the `slaa067.pdf` document using **functions only** (no classes). Every circuit file follows the exact same simple pattern:

1. **Calculate** the voltages and currents with a math function.
2. **Draw** the circuit schematic using `schemdraw`.
3. **Plot** the voltage and current graphs using `matplotlib`, and save a `.png` image in `output/` for the PowerPoint slides.
4. **Run** everything together in a `run_...()` function.

---

## 1. `circuit_helpers.py`
Instead of repeating the same input and image-saving code in every single file, we put the shared helper functions here:
* `print_header(title)`: Prints a clean title before each circuit runs.
* `get_float_input(...)`: Asks the user for a number. If the user just presses **Enter**, it uses the default value. It also prevents invalid text, negative numbers (when not allowed), or dividing by zero.
* `parallel_resistance(r_a, r_b)`: Computes two resistors in parallel using `(R1 * R2) / (R1 + R2)`. We reuse this in Current Divider, Thevenin, Superposition, and the Amplifier.
* `save_and_show_figure(fig, filename)`: Saves the 3-panel figure (schematic + voltage graph + current graph) into `output/` as a `.png` for our slides, then pops it up on screen.

---

## 2. `circuit_1_voltage_divider.py`
Models **Figure 5** (Voltage Divider Rule):
* `calculate_voltage_divider(v_in, r1, r2)`: Adds `R1 + R2` to get total resistance, finds current `I = V / R_total`, finds the drop across `R1`, and finds output voltage `Vo = V * R2 / (R1 + R2)`.
* `draw_voltage_divider(...)`: Draws the voltage source `V`, series resistor `R1`, shunt resistor `R2`, and output terminal `Vo`.
* `plot_voltage_divider(...)`: Sweeps the input voltage from `0 V` up to `1.5x` the chosen voltage (or `24 V`) to show how `Vo` and `VR1` scale linearly, and how total current `I` increases with `V`.
* `run_voltage_divider()`: Prompts for `V`, `R1`, and `R2`, prints all 4 calculation steps, and displays the figure.

---

## 3. `circuit_2_current_divider.py`
Models **Figure 6** (Current Divider Rule):
* `calculate_current_divider(i_total, r1, r2)`: Uses the opposite-resistor rule (`I1 = I * R2 / (R1 + R2)` and `I2 = I * R1 / (R1 + R2)`) and computes the shared parallel voltage `V = I1 * R1`.
* `draw_current_divider(...)`: Draws a current source `I` feeding two parallel resistors `R1` and `R2`.
* `plot_current_divider(...)`:
  * Graph 1 varies `R2` to show how current shifts into `R1` as `R2` gets larger.
  * Graph 2 varies total current `I` to show how the parallel node voltage `V` rises linearly.
* `run_current_divider()`: Asks for total current (in mA), `R1`, and `R2`, prints the branch currents plus a KCL check (`I1 + I2`), and plots the graphs.

---

## 4. `circuit_3_thevenin.py`
Models **Figure 9** (Thevenin's Theorem):
* `calculate_thevenin(v_in, r1, r2, r3, r4)`:
  * Finds open-circuit voltage `Vth = V * R2 / (R1 + R2)`.
  * Finds Thevenin resistance `Rth = R1 || R2`.
  * Treats `Rth`, `R3`, and `R4` as a simple series loop to find load current `I` and output voltage `Vout` across `R4`.
* `draw_thevenin(...)`: Draws the full 4-resistor bridge/ladder circuit from Figure 9(a).
* `plot_thevenin(...)`: Sweeps the load resistor `R4` to show two classic behaviors: as `R4` increases, `Vout` rises toward `Vth` while load current `I` decreases.
* `run_thevenin()`: Prompts for `V, R1, R2, R3, R4`, prints all 4 steps, and displays the graphs.

---

## 5. `circuit_4_superposition.py`
Models **Figure 11** (Superposition Theorem):
* `calculate_superposition(v1, v2, r1, r2, r3)`:
  * Grounds `V2` first and finds `Vout1` (contribution from `V1`).
  * Grounds `V1` second and finds `Vout2` (contribution from `V2`).
  * Adds them (`Vo = Vout1 + Vout2`) and calculates the three resistor currents `I_R1`, `I_R2`, and `I_R3`.
* `draw_superposition(...)`: Draws `V1` through `R1`, `V2` through `R3`, and `R2` to ground at node `Vo`.
* `plot_superposition(...)`: Sweeps `V1` from negative to positive (keeping `V2` fixed) to show how `Vout1`, `Vout2`, and the total `Vo` add together, alongside the three branch currents.
* `run_superposition()`: Prompts for `V1, V2, R1, R2, R3` (allowing negative or zero voltages), prints the results, and plots the graphs.

---

## 6. `circuit_5_saturated_transistor.py`
Models **Figure 14** (Saturated Transistor Switch) using the exact values from page 8 of the PDF (`VCC = 12 V`, `beta = 50`, `VBE = 0.6 V`, `I_OUT(off) = 1 mA`, `I_SINK = 10 mA`):
* `calculate_saturated_transistor()`: Computes `RC = 2 kΩ`, `IC(sat) = 16 mA`, `IB(min) = 0.32 mA`, and `RB = 35.625 kΩ`.
* `draw_saturated_transistor(...)`: Draws the NPN transistor with `RB` at the base, `RC` to `12 V` at the collector, and grounded emitter.
* `plot_saturated_transistor(...)`: Sweeps `Vin` from `0 V` to `12 V` to show the digital switching curve (`Vout` dropping from `12 V` down to saturation `< 0.4 V`) and the base/collector currents.
* `run_saturated_transistor()`: Prints the design calculations and shows the switching graphs.

---

## 7. `circuit_6_transistor_amplifier.py`
Models **Figure 15** (Common-Emitter Transistor Amplifier) using the exact values from pages 9–10 of the PDF (`VCC = 12 V`, `IC = 10 mA`, `beta = 100`, `VC = 8 V`, `VE = 4 V`, `Gain = 4`, `4 Vpp` swing):
* `calculate_transistor_amplifier()`: Computes `RC = 400 Ω`, `RE = 400 Ω`, `IB = 0.1 mA`, `RE1 = 100 Ω`, `RE2 = 300 Ω`, and the required AC input amplitude (`±0.5 V` for `4 Vpp` output).
* `draw_transistor_amplifier(...)`: Draws the full voltage-divider biased NPN amplifier with `CIN = 10 µF` and bypass capacitor `CE = 1000 µF`.
* `plot_transistor_amplifier(...)`: Plots 2 milliseconds of a `1 kHz` sine wave showing the small `±0.5 V` input signal amplified and inverted to `8 V ± 2 V` at the collector, plus the collector current swinging around the `10 mA` Q-point.
* `run_transistor_amplifier()`: Prints all DC and AC calculations and shows the waveform graphs.

---

## 8. `main.py`
This is the starting point of the program:
* `show_menu()` prints options `1` to `7` (plus `0` to exit).
* `run_all_circuits()` calls all 6 `run_...()` functions in order.
* `main()` uses a dictionary (`actions`) to map the user's choice (`"1"`–`"7"`) to the right function in a `while True` loop.


## 9. `MY LAPTOP SCREEN HAS BEEN COMPROMISED` 
I am absolutely sorry 