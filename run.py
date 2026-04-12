import sys
import os

# Adiciona a pasta 'src' ao path para que o Python encontre o pacote 'eduroutine'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from eduroutine.cli import main

if __name__ == "__main__":
    main()
