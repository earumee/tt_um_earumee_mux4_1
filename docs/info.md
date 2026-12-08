<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

A 4-to-1 multiplexer (mux) has four data inputs, two select lines and a single output. The select lines decide which data input is passed to the output. In this design, I0, I1, I2 and I3 are the data inputs, S1 and S0 are the select lines, and Y is the output. Together, S1 and S0 form a 2-bit binary number that picks one input:

When S1 = 0 and S0 = 0, Y follows I0.
When S1 = 0 and S0 = 1, Y follows I1.
When S1 = 1 and S0 = 0, Y follows I2.
When S1 = 1 and S0 = 1, Y follows I3.

Only the selected input affects the output. The other three inputs are "don't care" values for that select combination. This behaviour is described by the Boolean expression:

Y = S1'·S0'·I0 + S1'·S0·I1 + S1·S0'·I2 + S1·S0·I3

## How to test

To test the design, set the select lines S1 and S0 to each of the four combinations (00, 01, 10 and 11). For each combination, set the data inputs I0 to I3 and check that the output Y matches the input chosen by the select lines. A good way to do this is to drive only the selected input high and keep the others low, so Y should be 1. Then drive the selected input low and the others high, so Y should be 0. This confirms that the output follows only the selected input and ignores the rest. Check your results against the 4-to-1 mux truth table below
<img width="724" height="202" alt="4_1_mux_truthtable" src="https://github.com/user-attachments/assets/bee57aef-e4b5-4b50-b1f9-88d05eefedd5" />

## External hardware

List external hardware used in your project (e.g. PMOD, LED display, etc), if any
NONE

## Pinout

### Inputs

| Pin     | Name  |
|---------|-------|
| ui[0]   | I0    |
| ui[1]   | I1    |
| ui[2]   | I2    |
| ui[3]   | I3    |
| ui[4]   | S1    |
| ui[5]   | S0    |
| ui[6]   |       |
| ui[7]   |       |

### Outputs

| Pin     | Name |
|---------|------|
| uo[0]   | Y    |
| uo[1]   |      |
| uo[2]   |      |
| uo[3]   |      |
| uo[4]   |      |
| uo[5]   |      |
| uo[6]   |      |
| uo[7]   |      |
