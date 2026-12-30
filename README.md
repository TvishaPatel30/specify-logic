# SWYNEX VLSI Design Internship — Task 01: Specify Logic

## Objective
Specify a simulated digital controller using the supplied practice dataset. This repository contains the logic definition, complete truth table, RTL, testbench, and validation evidence.

## Supplied inputs
- `practice-data.csv`: original 16-row dataset.
- `data-dictionary.csv`: field descriptions.
- `validation-template.csv`: supplied validation template.

All logic fields are treated as one-bit binary values (0 or 1).

## Specified logic
The supplied dataset supports:

```
output_y = NOT(reset) AND enable AND input_a AND input_b
```

Reset has priority. The output is HIGH only when reset=0, enable=1, input_a=1, and input_b=1.

## Clock and reset assumptions
The dataset does not define clock or reset timing. The RTL therefore makes these explicit assumptions:
1. Inputs are sampled on the rising edge of `clk`.
2. Reset is active-high and synchronous.
3. Reset clears `output_y` to 0 and has priority.
4. When reset is LOW, the output register captures `enable & input_a & input_b`.
5. The output retains its value between rising edges.
6. Clock frequency, setup/hold constraints, and reset deassertion synchronization are not specified.

## Validation evidence
All 16 supplied dataset rows were checked against the specified Boolean expression: 0 mismatches. Three additional checks passed: a normal valid input, a missing-input rejection, and rejection of a non-binary reset value. See `validation-results.csv` and `validation_log.txt`. V02 and V03 are synthetic checks, not supplied dataset rows.

## RTL
- `digital_controller.v`: synchronous active-high reset implementation.
- `tb_digital_controller.v`: self-checking testbench covering normal operation, reset priority, disabled operation, and a low data input.

Run the testbench with Icarus Verilog, if installed:

```bash
iverilog -o controller_sim digital_controller.v tb_digital_controller.v
vvp controller_sim
```

The testbench is provided, but an HDL simulator was not available during preparation; no HDL simulation pass is claimed.

## Limitations
This is a fictional practice controller. The supplied data does not specify timing constraints, physical implementation, asynchronous reset behavior, or a clock frequency. The synchronous active-high reset and registered output are documented design assumptions.
