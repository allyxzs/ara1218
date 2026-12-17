.PHONY: build test demo grafico serve assets check clean
build:
	PYTHONDONTWRITEBYTECODE=1 python3 -c "import ast,pathlib; [ast.parse(p.read_text(encoding='utf-8')) for p in pathlib.Path('src').rglob('*.py')]; print('build ok')"
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1218 demo
grafico:
	./bin/ara1218 grafico assets/grafico.svg
serve:
	./bin/ara1218 serve
assets:
	python3 tools/make_assets.py
check: build test
	./bin/ara1218 grafico /tmp/ara1218-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1218-grafico-check.svg
	./bin/ara1218 demo > /dev/null
	./bin/ara1218 plan exemplo/tarefas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
