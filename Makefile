PREFIX ?= $(HOME)/.local
DESTDIR ?=

.PHONY: install uninstall

install:
	install -Dm755 visormd "$(DESTDIR)$(PREFIX)/bin/visormd"

uninstall:
	rm -f "$(DESTDIR)$(PREFIX)/bin/visormd"
