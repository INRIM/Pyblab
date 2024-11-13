# -*- coding: utf-8 -*-
"""
Created on Wed Feb 10 15:49:22 2021

@author: LabYb
"""

import pyvisa as visa


rm = visa.ResourceManager()

print(rm.list_resources())

aom = rm.open_resource('USB0::0x0699::0x0345::C010621::0::INSTR')

print(aom.query('*idn?'))

