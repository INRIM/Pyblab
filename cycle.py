# -*- coding: utf-8 -*-

#    Pyblab
#    Copyright (C) 2021  Marco Pizzocaro <m.pizzocaro@inrim.it>
#
#    This file is part of Pyblab.
#
#    Pyblab is free software: you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as published by
#    the Free Software Foundation, either version 3 of the License, or
#    (at your option) any later version.
#
#    Pyblab is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU General Public License for more details.
#
#    You should have received a copy of the GNU General Public License
#    along with Pyblab.  If not, see <https://www.gnu.org/licenses/>.


from .scope import *

import time

import PySimpleGUI as sg


class Cycle(object):
	"""
	Basic Empty Cycle

	a cycle has 3 methods.

	1. pre()
	2. wait_for_data()
	3. post()
	
	wait_for_data does what it says on the tin and save the data in self._data
	self.n stores the number of acquisitions (between *all* cycles)

	pre and post are to be defined by subclass of Cycle to do special things.	
	
	"""
	def __init__(self, acq, synth=None, filo=None, name="", aux_synth=None, aux_freq=0.):

		self.acq = acq
		self.name = str(name)
		self.synth = synth
		self.file = filo		

		self.aux_synth = aux_synth
		self.aux_freq = aux_freq

		
		self.newdata_event = threading.Event()
		self.newdata = []
		
		self.scope = None
		self.control = None
		
		self.header = None
		self.n = -1
			
	def wait_for_data(self):
		self._data, acq_n = self.acq.get_data()
		self.n += 1
						
	def pre(self):
		pass

	def post(self):
		pass		
			
	def timetag(self):
		return time.time()

	
	def set_scope(self, **kwargs):
		self.scope = Multiscope(self, **kwargs)
		return self.scope
	

	def set_control(self, **kwargs):
		self.control = Control(self, self.scope, **kwargs)
		return self.control

	def close(self):
		if self.scope:
			self.scope.close()
		if self.control:
			self.control.close()
		

class Control(object):
	"""
	Basic Empty Control

	
	Layout shoud be a PySimpleGUI layot shoud be defined y subclasses to provide
	control to the exepriment.
	"""
	def __init__(self, cycle, scope, title=""):
		
		self.layout = []
		self.cycle = cycle
		self.scope = scope		
		
	
	def on_event(self, event, values):
		""" Process event, values from a PySimpleGUI windows read to do seomthing."""
		pass
	
	
	def close(self):
		pass




def input_num(name, key, initial_value='', unit=''):
	textunit = ''
	if unit:
		textunit = ' /' + unit
	
	return [
	 sg.Text(name +  textunit, size = (10, 1)),
	 sg.Input(initial_value, key=key, size=(13,1), justification='right') 
	 ]

def input_bool(name, key, initial_value=''):
	
	return [
	 sg.Text(name, size = (10, 1)),
	 sg.Slider(range=(0,1), key=key,  default_value=initial_value, orientation='h', size=(10,None), enable_events=True), 
	 ]
	
