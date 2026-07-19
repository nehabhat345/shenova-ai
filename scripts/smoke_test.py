import os, sys

print('CWD:', os.getcwd())
print('DIRS:', os.listdir('.'))
print('PYTHONPATH:', sys.path[:5])

try:
    import shenova.config as c
    print('OK', c.settings.APP_NAME)
except Exception as e:
    print('IMPORT_ERROR', type(e).__name__, e)
