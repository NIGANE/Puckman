all:
	@clear
	@uv run python3 main.py
	@$(MAKE) clean
# 	clear

clean:
	@rm -rf src/__pycache* src/*/__pycache*

