.PHONY: install run clean

VENV        = venv
PYTHON      = $(VENV)/bin/python3
ACTIVATE    = . $(VENV)/bin/activate

install:
	python3 -m venv $(VENV)
	$(ACTIVATE) && pip install --upgrade pip && pip install -r requirements.txt

run:
	$(ACTIVATE) && $(PYTHON) main.py

clean:
	rm -rf $(VENV) __pycache__
