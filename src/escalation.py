def escalation_decision(confidence, context, threshold):
    if confidence < threshold:
        return True, f"Classifier confidence ({confidence:.0%}) is below the configured threshold ({threshold:.0%})."
    if not context.strip():
        return True, "No relevant knowledge-base content was retrieved for this request."
    return False, ""
