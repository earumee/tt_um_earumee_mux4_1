# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    dut._log.info("Test project behavior")

    # Set the input values you want to test
    # Pin mapping
    # ui_in[0] = I0, ui_in[1] = I1, ui_in[2] = I2, ui_in[3] = I3
    # ui_in[4] = S0, ui_in[5] = S1
    # uo_out[0] = Y

    dut.ui_in[0].value = 1  # Input I0
    dut.ui_in[1].value = 0  # Input I1
    dut.ui_in[2].value = 0  # Input I2
    dut.ui_in[3].value = 0  # Input I3
    dut.ui_in[4].value = 0  # S0 (Select line 0)
    dut.ui_in[5].value = 0  # S1 (Select line 1)

    # Wait for one clock cycle to see the output values
    await ClockCycles(dut.clk, 25)

    # The following assersion is just an example of how to check the output values.
    # Change it to match the actual expected output of your module:
    assert dut.uo_out[0].value == 1  # Y should equal the selected input

    # Keep testing the module by changing the input values, waiting for
    # one or more clock cycles, and asserting the expected output values.

    # ---- S1 S0 = 00 -> Y follows I0 ----
    dut.ui_in[0].value = 1  # I0 = 1
    dut.ui_in[1].value = 0  # I1 = 0
    dut.ui_in[2].value = 0  # I2 = 0
    dut.ui_in[3].value = 0  # I3 = 0
    dut.ui_in[4].value = 0  # S0 = 0
    dut.ui_in[5].value = 0  # S1 = 0
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 1  # S = 00 -> Y = I0 = 1

    dut.ui_in[0].value = 0  # I0 = 0
    dut.ui_in[1].value = 1  # I1 = 1
    dut.ui_in[2].value = 1  # I2 = 1
    dut.ui_in[3].value = 1  # I3 = 1
    dut.ui_in[4].value = 0  # S0 = 0
    dut.ui_in[5].value = 0  # S1 = 0
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 0  # S = 00 -> Y = I0 = 0

    # ---- S1 S0 = 01 -> Y follows I1 ----
    dut.ui_in[0].value = 0  # I0 = 0
    dut.ui_in[1].value = 1  # I1 = 1
    dut.ui_in[2].value = 0  # I2 = 0
    dut.ui_in[3].value = 0  # I3 = 0
    dut.ui_in[4].value = 1  # S0 = 1
    dut.ui_in[5].value = 0  # S1 = 0
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 1  # S = 01 -> Y = I1 = 1

    dut.ui_in[0].value = 1  # I0 = 1
    dut.ui_in[1].value = 0  # I1 = 0
    dut.ui_in[2].value = 1  # I2 = 1
    dut.ui_in[3].value = 1  # I3 = 1
    dut.ui_in[4].value = 1  # S0 = 1
    dut.ui_in[5].value = 0  # S1 = 0
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 0  # S = 01 -> Y = I1 = 0

    # ---- S1 S0 = 10 -> Y follows I2 ----
    dut.ui_in[0].value = 0  # I0 = 0
    dut.ui_in[1].value = 0  # I1 = 0
    dut.ui_in[2].value = 1  # I2 = 1
    dut.ui_in[3].value = 0  # I3 = 0
    dut.ui_in[4].value = 0  # S0 = 0
    dut.ui_in[5].value = 1  # S1 = 1
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 1  # S = 10 -> Y = I2 = 1

    dut.ui_in[0].value = 1  # I0 = 1
    dut.ui_in[1].value = 1  # I1 = 1
    dut.ui_in[2].value = 0  # I2 = 0
    dut.ui_in[3].value = 1  # I3 = 1
    dut.ui_in[4].value = 0  # S0 = 0
    dut.ui_in[5].value = 1  # S1 = 1
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 0  # S = 10 -> Y = I2 = 0

    # ---- S1 S0 = 11 -> Y follows I3 ----
    dut.ui_in[0].value = 0  # I0 = 0
    dut.ui_in[1].value = 0  # I1 = 0
    dut.ui_in[2].value = 0  # I2 = 0
    dut.ui_in[3].value = 1  # I3 = 1
    dut.ui_in[4].value = 1  # S0 = 1
    dut.ui_in[5].value = 1  # S1 = 1
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 1  # S = 11 -> Y = I3 = 1

    dut.ui_in[0].value = 1  # I0 = 1
    dut.ui_in[1].value = 1  # I1 = 1
    dut.ui_in[2].value = 1  # I2 = 1
    dut.ui_in[3].value = 0  # I3 = 0
    dut.ui_in[4].value = 1  # S0 = 1
    dut.ui_in[5].value = 1  # S1 = 1
    await ClockCycles(dut.clk, 25)
    assert dut.uo_out[0].value == 0  # S = 11 -> Y = I3 = 0
