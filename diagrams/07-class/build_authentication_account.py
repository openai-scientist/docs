"""Compatibility entry point: updates the three Workspace pages; keeps Authentication intact."""
from build_class_diagrams import main

if __name__ == '__main__':
    import sys
    main(sys.argv[1:])
