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

	@app.route('/benchmark/app-01/BenchmarkTest50017', methods=['GET'])
	def BenchmarkTest50017_get():
		return BenchmarkTest50017_post()

	@app.route('/benchmark/app-01/BenchmarkTest50017', methods=['POST'])
	def BenchmarkTest50017_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("BenchmarkTest50017")
		
		if headers:
			param = headers[0]

		string24315 = 'help'
		string24315 += param
		string24315 += 'snapes on a plane'
		bar = string24315[4:-17]

		import random
		from helpers.utils import mysession

		num = 'BenchmarkTest50017'[13:]
		user = f'SafeIsaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().randint(0, 2**32))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

