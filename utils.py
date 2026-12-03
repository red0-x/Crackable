import math
import re
import secrets

MAX_LENGTH = 128


def _positive_int(raw, message):
    """Parse a form value as an int >= 1, or raise ValueError(message)."""
    try:
        value = int(raw)
    except (TypeError, ValueError):
        raise ValueError(message) from None
    if value < 1:
        raise ValueError(message)
    return value


class utility:

    def __init__(self) -> None:
        pass

    def cracktime(self, crackpassword, hps):
        entropy = 0
        crack_speed = _positive_int(hps, "The hash rate must be a whole number above zero.")

        policies = {
            'Uppercase characters': 0,
            'Lowercase characters': 0,
            'Special characters': 0,
            'Numbers': 0,
        }

        entropies = {
            'Uppercase characters': 26,
            'Lowercase characters': 26,
            'Special characters': 33,
            'Numbers': 10,
        }

        password = crackpassword or ""
        if not password.strip():
            raise ValueError("Enter a password to check.")
        pass_len = len(password)

        for char in password:
            if re.match("[0-9]", char):
                policies["Numbers"] += 1
            elif re.match("[a-z]", char):
                policies["Lowercase characters"] += 1
            elif re.match("[A-Z]", char):
                policies["Uppercase characters"] += 1
            else:
                policies["Special characters"] += 1

        for policy in policies:
            if policies[policy] > 0:
                entropy += entropies[policy]

        time_ = "seconds"
        # Log space: entropy ** pass_len is too big for a float on long passwords.
        try:
            cracked = 2.0 ** (pass_len * math.log2(entropy) - math.log2(crack_speed))
        except OverflowError:
            cracked = math.inf

        if cracked > 60:
            cracked /= 60
            time_ = "minutes"
        if cracked > 60:
            cracked /= 60
            time_ = "hours"
        if cracked > 24:
            cracked /= 24
            time_ = "days"
        if cracked > 365:
            cracked /= 365
            time_ = "years"
        if time_ == "years" and cracked > 100:
            cracked /= 100
            time_ = "centuries"
        if time_ == "centuries" and cracked > 1000:
            cracked /= 1000
            time_ = "millennia"

        crackfastt = time_ in ("seconds", "minutes", "hours", "days")
        shown = "∞" if math.isinf(cracked) else str(int(cracked))
        return f"{shown} {time_} {crackfastt}"

    @staticmethod
    def GeneratePassword(length, lchars, uchars, nums, symbols):
        """CSPRNG-backed (secrets): at least one character from every selected set."""
        sets = [chars for chars, on in (
            ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", uchars),
            ("abcdefghijklmnopqrstuvwxyz", lchars),
            ("1234567890", nums),
            ("!@$#?&", symbols),
        ) if on]
        if not sets:
            raise ValueError("Pick at least one character set.")
        length = _positive_int(length, f"Length must be a whole number from 1 to {MAX_LENGTH}.")
        if length > MAX_LENGTH:
            raise ValueError(f"Length must be a whole number from 1 to {MAX_LENGTH}.")
        if length < len(sets):
            raise ValueError(f"Length must be at least {len(sets)} to include every selected set.")

        pool = "".join(sets)
        chars = [secrets.choice(chars) for chars in sets]
        chars += [secrets.choice(pool) for _ in range(length - len(sets))]
        secrets.SystemRandom().shuffle(chars)
        return "".join(chars)
