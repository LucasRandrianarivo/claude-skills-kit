def pick_model(message):
    # cheap model for short messages, big one otherwise — decided per turn
    return "provider-small" if len(message) < 80 else "provider-large"
