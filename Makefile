PREFIX ?= $(HOME)/.local
DESTDIR ?=

.PHONY: install uninstall test

install:
	install -Dm755 visormd "$(DESTDIR)$(PREFIX)/bin/visormd"

uninstall:
	rm -f "$(DESTDIR)$(PREFIX)/bin/visormd"

test:
	python3 -m unittest discover -s tests -v
