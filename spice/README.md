# SPICE models

Open SPICE models that any OpenDAP board or HAT can simulate with, in ngspice syntax. Vendor models are never kept here: they are third-party copyright and are fetched through the [parts manifest](../parts/README.md) (`kind = "spice"`) into the simulation that needs them.

| File | Subcircuit | What it is |
| --- | --- | --- |
| [`dcs-buck-generic.lib`](dcs-buck-generic.lib) | `DCSBUCK vin sw vos fb gnd` | Behavioural model of a DCS-Control-class buck converter: constant on-time, ripple emulation from the switch node, a slow integrator for DC accuracy, valley comparator, minimum off-time, high-side peak and low-side valley current limits, optional power save |

## `dcs-buck-generic.lib`

It is not a vendor model: the internals of TI's DCS-Control are not published. The parameters and their meaning are listed in the file's header. The power-stage values (on-time law, on-resistances, current limits, reference, minimum off-time) come from the converter's datasheet. The three free constants (`KR`, `TR`, `GINT`) and the on-time extension (`ETH`) were set so that, with TPS62136 parameters, the model reproduces TI's own TPS62136 transient model ([SLVMC09](https://www.ti.com/lit/zip/SLVMC09)) in load step, ripple and loop gain. A simulation that relies on it keeps that comparison as one of its checks, with TI's model fetched beside it.

A simulation reads it from the libs release its component pins, never from a local copy.
