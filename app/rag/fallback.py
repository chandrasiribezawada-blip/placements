def check_fallback(documents):

    if len(documents) == 0:
        return True

    context = " ".join(documents)

    if len(context.strip()) < 20:
        return True

    return False