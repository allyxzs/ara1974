.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1974 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1974 demo
grafico:
	./bin/ara1974 grafico assets/grafico.svg
serve:
	./bin/ara1974 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1974 grafico /tmp/ara1974-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1974-grafico-check.svg
	./bin/ara1974 demo > /dev/null
	./bin/ara1974 honey exemplo/honey.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
