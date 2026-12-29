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

	@app.route('/benchmark/app-00/BenchmarkTest50582', methods=['GET'])
	def BenchmarkTest50582_get():
		return BenchmarkTest50582_post()

	@app.route('/benchmark/app-00/BenchmarkTest50582', methods=['POST'])
	def BenchmarkTest50582_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "BenchmarkTest50582" in request.form.getlist(name):
				param = name
				break

		map77851 = {}
		map77851['keyA-77851'] = 'a-Value'
		map77851['keyB-77851'] = param
		map77851['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map77851['keyB-77851']
		bar = map77851['keyA-77851']

		import pathlib
		import helpers.utils

		testfiles = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = testfiles / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

