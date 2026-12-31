# SPICE models

Open SPICE models in ngspice syntax, shared by every OpenDAP board and HAT.

## Working here

- Only open models whose every value has a source (a datasheet, or a calibration against a vendor model that the README names). Vendor models are never committed: they go in the parts manifest (`kind = "spice"`).
- No product content: a model says nothing about where a board uses it.
- A change to a model's behaviour is checked against the simulations that consume it before a release.
