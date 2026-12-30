.DEFAULT_GOAL := doctor
.PHONY: doctor ports probe
PYTHON ?= python3
CPU := third_party/picorv32/picorv32.v

doctor:
	@sha256sum -c third_party/SHA256SUMS
	@grep -n '^module picorv32 #' $(CPU)
	@echo "Source check only. No RTL simulation."

ports: doctor
	@sed -n '62,122p;158,160p' $(CPU)

probe: doctor
	@$(PYTHON) scripts/probe.py
	@readelf -hA build/probe/probe.o
