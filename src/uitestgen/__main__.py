import sys

from .runner import ROOT

if __name__ == "__main__":
    # Make analysis.pilot_metrics available even when launched outside the repo.
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from .cli import main

    raise SystemExit(main())
