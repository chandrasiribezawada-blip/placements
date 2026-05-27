def detect_conflict(official, portal):

    conflicts = {}

    for key in official:

        if official[key] != portal.get(key):

            conflicts[key] = {
                "official": official[key],
                "portal": portal.get(key)
            }

    return conflicts