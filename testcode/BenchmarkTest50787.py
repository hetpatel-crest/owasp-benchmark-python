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

	@app.route('/benchmark/app-00/BenchmarkTest50787', methods=['GET'])
	def BenchmarkTest50787_get():
		return BenchmarkTest50787_post()

	@app.route('/benchmark/app-00/BenchmarkTest50787', methods=['POST'])
	def BenchmarkTest50787_post():
		RESPONSE = ""

		values = request.form.getlist("BenchmarkTest50787")
		param = ""
		if values:
			param = values[0]

		superstring = f'92785{param}abcd'
		bar = superstring[len('92785'):len(superstring)-5]


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourBenchmarkTest50787': bar}))
		

		return RESPONSE

