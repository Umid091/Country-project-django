import random
from .models import EmailCode

def generate_unique_code():
    while True:
        code = str(random.randint(100000, 999999))

        if not EmailCode.objects.filter(code=code, is_activated=False).exists():
            return code