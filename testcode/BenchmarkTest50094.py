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

	@app.route('/benchmark/app-00/BenchmarkTest50094', methods=['GET'])
	def BenchmarkTest50094_get():
		return BenchmarkTest50094_post()

	@app.route('/benchmark/app-00/BenchmarkTest50094', methods=['POST'])
	def BenchmarkTest50094_post():
		RESPONSE = ""

		param = request.form.get("BenchmarkTest50094")
		if not param:
			param = ""

		map67963 = {}
		map67963['keyA-67963'] = 'a-Value'
		map67963['keyB-67963'] = param
		map67963['keyC'] = 'another-Value'
		bar = map67963['keyB-67963']

		import random
		from helpers.utils import mysession

		num = 'BenchmarkTest50094'[13:]
		user = f'Randy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.getrandbits(32))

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

