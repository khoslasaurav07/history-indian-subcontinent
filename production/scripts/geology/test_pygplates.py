import sys


try:
    import pygplates
except Exception as exc:
    print(f"ERROR: pyGPlates could not be imported: {exc}")
    raise SystemExit(1) from exc


try:
    version = getattr(pygplates, "__version__", "version attribute unavailable")
    point = pygplates.PointOnSphere(0.0, 0.0)
except Exception as exc:
    print(f"ERROR: pyGPlates imported but is not usable: {exc}")
    raise SystemExit(1) from exc


print(f"pyGPlates version: {version}")
print(f"Python version: {sys.version.split()[0]}")
print(f"pyGPlates basic API test passed: {point}")
