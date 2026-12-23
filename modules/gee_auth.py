import ee
from config import AUTH_MODE, PROJECT_ID

_initialized = False

def  initialize_ee():
    global _initialized

    if _initialized:
        return ee

    try:
        ee.Initialize(project=PROJECT_ID)
        print('EE initialization successfull')

    except Exception:
        try:
            print('Starting EE authentification')
            ee.Authenticate(auth_mode=AUTH_MODE)
            ee.Initialize(project=PROJECT_ID)

        except Exception as e:
            print(f'Authentication error: {e}')
            raise

    _initialized = True
    return ee
