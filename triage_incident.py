from NormalizedLog import NormalizedLog

def triage_incident(log: NormalizedLog):
    return "ESCALATE" if not log.error_code or log.error_code >= 500 else "LOG_ONLY"