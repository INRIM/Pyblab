# Pyblab

This is the home of Pyblab.

Pyblab is a Python package to handle the optical lattice clocks developed at INRIM.

It is developed for use in the INRIM Yb optical lattice clock IT-Yb1, see for example:

[Goti et al., Metrologia, 60, 035002 (2023).](https://dx.doi.org/10.1088/1681-7575/accbc5)

It handles experimental control, analog/digital pattern generation, analog acquisition, synchronization, experimental cycle generation, and real-time data visualization.


## License

[GNU General Public License v3 or later](https://www.gnu.org/licenses/).

## Authors 
(c) 2021-2025 Marco Pizzocaro - Istituto Nazionale di Ricerca Metrologica (INRIM)

![logo](./inrim-logo-small.png)

## Tech note
Its based on [pyDAQmx](https://pythonhosted.org/PyDAQmx/).
For IT-Yb1, Pyblab program the NI board PCI-6229 of the experiment using the NI C library DAQmx.