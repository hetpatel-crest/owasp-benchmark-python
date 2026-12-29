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

	@app.route('/benchmark/app-00/BenchmarkTest51041', methods=['GET'])
	def BenchmarkTest51041_get():
		return BenchmarkTest51041_post()

	@app.route('/benchmark/app-00/BenchmarkTest51041', methods=['POST'])
	def BenchmarkTest51041_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("BenchmarkTest51041")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf43631 = configparser.ConfigParser()
		conf43631.add_section('section43631')
		conf43631.set('section43631', 'keyA-43631', 'a_Value')
		conf43631.set('section43631', 'keyB-43631', param)
		bar = conf43631.get('section43631', 'keyA-43631')

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

