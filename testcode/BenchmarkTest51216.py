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

	@app.route('/benchmark/app-00/BenchmarkTest51216', methods=['GET'])
	def BenchmarkTest51216_get():
		return BenchmarkTest51216_post()

	@app.route('/benchmark/app-00/BenchmarkTest51216', methods=['POST'])
	def BenchmarkTest51216_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "BenchmarkTest51216" in request.form.getlist(name):
				param = name
				break

		string54686 = 'help'
		string54686 += param
		string54686 += 'snapes on a plane'
		bar = string54686[4:-17]

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

