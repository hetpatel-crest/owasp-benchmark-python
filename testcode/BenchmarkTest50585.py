'''
OWASP Benchmark for Python v0.1

This file is part of the Open Web Application Security Project (OWASP) Benchmark Project.
For details, please see https://owasp.org/www-project-benchmark.

The OWASP Benchmark is free software: you can redistribute it and/or modify it under the terms
of the GNU General Public License as published by the Free Software Foundation, version 3.

The OWASP Benchmark is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE. See the GNU General Public License for more details.

  Author: Theo Cartsonis
  Created: 2025
'''

from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/benchmark/app-00/BenchmarkTest50585', methods=['GET'])
	def BenchmarkTest50585_get():
		return BenchmarkTest50585_post()

	@app.route('/benchmark/app-00/BenchmarkTest50585', methods=['POST'])
	def BenchmarkTest50585_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "BenchmarkTest50585" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf4255 = configparser.ConfigParser()
		conf4255.add_section('section4255')
		conf4255.set('section4255', 'keyA-4255', 'a_Value')
		conf4255.set('section4255', 'keyB-4255', param)
		bar = conf4255.get('section4255', 'keyA-4255')

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'wb')
			RESPONSE += (
				f'Now ready to write to file: {escape_for_html(fileName)}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

